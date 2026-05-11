#!/usr/bin/env python3
"""
reference_compare.py — Loudness-matched A/B comparison between a mix and 1–3 reference tracks.

Outputs:
  - LUFS-I, true peak, LRA for each
  - Loudness-matched 5-band tonal tilt delta (mix − reference average, in dB)
  - Crest factor delta
  - Stereo M/S ratio delta per band
  - Top issues ranked by leverage

Usage:
  python3 reference_compare.py <mix.wav> <ref1.wav> [<ref2.wav> <ref3.wav>] [--json]

Dependencies:
  pip install numpy scipy librosa pyloudnorm soundfile
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

try:
    import soundfile as sf
    import pyloudnorm as pyln
    from scipy.signal import butter, sosfiltfilt, resample_poly
except ImportError as e:
    print(f"Missing dependency: {e}. Run: pip install numpy scipy librosa pyloudnorm soundfile",
          file=sys.stderr)
    sys.exit(1)


BANDS = [
    ("sub", 20, 60),
    ("low", 60, 120),
    ("low_mid", 120, 400),
    ("mid", 400, 2000),
    ("high_mid", 2000, 8000),
    ("high", 8000, 20000),
]


def db(x: float) -> float:
    return 20.0 * np.log10(max(x, 1e-12))


def load(path: Path) -> tuple[np.ndarray, int]:
    data, sr = sf.read(str(path), always_2d=True)
    return data.astype(np.float64), sr


def bandpass(data: np.ndarray, low: float, high: float, sr: int) -> np.ndarray:
    nyq = sr / 2.0
    low_norm = max(low / nyq, 1e-6)
    high_norm = min(high / nyq, 0.999999)
    if low_norm >= high_norm:
        return np.zeros_like(data)
    sos = butter(4, [low_norm, high_norm], btype="band", output="sos")
    return np.column_stack([sosfiltfilt(sos, data[:, ch]) for ch in range(data.shape[1])])


def rms(x: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.square(x))))


def loudness(data: np.ndarray, sr: int) -> float:
    return pyln.Meter(sr).integrated_loudness(data)


def true_peak(data: np.ndarray) -> float:
    peaks = [np.max(np.abs(resample_poly(data[:, ch], 4, 1))) for ch in range(data.shape[1])]
    return db(float(max(peaks)))


def crest(data: np.ndarray) -> float:
    mono = data.mean(axis=1)
    p = float(np.max(np.abs(mono)))
    r = rms(mono)
    return db(p) - db(r)


def tilt(data: np.ndarray, sr: int) -> dict:
    return {name: round(db(rms(bandpass(data, lo, hi, sr))), 2) for name, lo, hi in BANDS}


def ms_ratio(data: np.ndarray, sr: int) -> dict:
    if data.shape[1] < 2:
        return {name: 1.0 for name, *_ in BANDS}
    L, R = data[:, 0], data[:, 1]
    M = 0.5 * (L + R)
    S = 0.5 * (L - R)
    out = {}
    for name, lo, hi in BANDS:
        m_rms = rms(bandpass(M.reshape(-1, 1), lo, hi, sr)[:, 0])
        s_rms = rms(bandpass(S.reshape(-1, 1), lo, hi, sr)[:, 0])
        total = m_rms + s_rms
        out[name] = round(m_rms / total, 3) if total > 1e-12 else 1.0
    return out


def gain_match(data: np.ndarray, sr: int, target_lufs: float) -> np.ndarray:
    current = loudness(data, sr)
    if not np.isfinite(current):
        return data
    delta_db = target_lufs - current
    return data * (10 ** (delta_db / 20))


def measure_file(path: Path) -> dict:
    data, sr = load(path)
    return {
        "file": str(path),
        "sr": sr,
        "data": data,
        "duration": round(len(data) / sr, 2),
        "lufs_i": round(loudness(data, sr), 2),
        "true_peak_dbtp": round(true_peak(data), 2),
        "crest_db": round(crest(data), 2),
        "tilt_db": tilt(data, sr),
        "ms_ratio": ms_ratio(data, sr),
    }


def rank_issues(mix_t: dict, ref_avg_t: dict, mix_ms: dict, ref_avg_ms: dict, crest_delta: float) -> list[str]:
    issues = []
    for name, *_ in BANDS:
        delta = mix_t[name] - ref_avg_t[name]
        if abs(delta) >= 3.0:
            direction = "too loud" if delta > 0 else "too quiet"
            issues.append((abs(delta), f"{name} band {direction} ({delta:+.1f} dB vs ref avg) — leverage: high"))
        elif abs(delta) >= 1.5:
            direction = "loud" if delta > 0 else "quiet"
            issues.append((abs(delta), f"{name} band {direction} ({delta:+.1f} dB vs ref avg) — leverage: medium"))
    if abs(crest_delta) >= 2.0:
        if crest_delta < 0:
            issues.append((abs(crest_delta), f"mix is more compressed than refs (crest delta {crest_delta:+.1f} dB) — may sound smaller despite loudness"))
        else:
            issues.append((abs(crest_delta), f"mix has more transient than refs (crest delta {crest_delta:+.1f} dB) — may sound less controlled"))
    for name, *_ in BANDS:
        delta = mix_ms[name] - ref_avg_ms[name]
        if abs(delta) >= 0.1:
            if delta > 0:
                issues.append((abs(delta) * 10, f"{name} band narrower than refs (M/S {delta:+.2f}) — consider widening (if appropriate per genre)"))
            else:
                issues.append((abs(delta) * 10, f"{name} band wider than refs (M/S {delta:+.2f}) — consider narrowing (esp. low/sub bands)"))
    issues.sort(key=lambda x: -x[0])
    return [t for _, t in issues[:6]]


def main() -> int:
    parser = argparse.ArgumentParser(description="Loudness-matched mix vs reference comparison.")
    parser.add_argument("mix", type=Path)
    parser.add_argument("references", nargs="+", type=Path, help="1-3 reference audio files.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not args.mix.exists():
        print(f"Mix not found: {args.mix}", file=sys.stderr)
        return 2
    refs = []
    for r in args.references:
        if not r.exists():
            print(f"Reference not found: {r}", file=sys.stderr)
            return 2
        refs.append(r)
    refs = refs[:3]

    mix_m = measure_file(args.mix)
    ref_ms = [measure_file(r) for r in refs]

    target_lufs = float(np.mean([r["lufs_i"] for r in ref_ms]))
    mix_matched = gain_match(mix_m["data"], mix_m["sr"], target_lufs)
    mix_matched_tilt = tilt(mix_matched, mix_m["sr"])
    mix_matched_ms = ms_ratio(mix_matched, mix_m["sr"])
    mix_matched_crest = crest(mix_matched)

    ref_avg_tilt = {name: round(float(np.mean([r["tilt_db"][name] for r in ref_ms])), 2) for name, *_ in BANDS}
    ref_avg_ms = {name: round(float(np.mean([r["ms_ratio"][name] for r in ref_ms])), 3) for name, *_ in BANDS}
    ref_avg_crest = float(np.mean([r["crest_db"] for r in ref_ms]))
    crest_delta = mix_matched_crest - ref_avg_crest

    delta_tilt = {name: round(mix_matched_tilt[name] - ref_avg_tilt[name], 2) for name, *_ in BANDS}
    delta_ms = {name: round(mix_matched_ms[name] - ref_avg_ms[name], 3) for name, *_ in BANDS}
    issues = rank_issues(mix_matched_tilt, ref_avg_tilt, mix_matched_ms, ref_avg_ms, crest_delta)

    result = {
        "mix": {k: v for k, v in mix_m.items() if k != "data"},
        "references": [{k: v for k, v in r.items() if k != "data"} for r in ref_ms],
        "reference_average": {
            "lufs_i": round(target_lufs, 2),
            "tilt_db": ref_avg_tilt,
            "ms_ratio": ref_avg_ms,
            "crest_db": round(ref_avg_crest, 2),
        },
        "loudness_matched_mix": {
            "lufs_i": round(target_lufs, 2),
            "tilt_db": mix_matched_tilt,
            "ms_ratio": mix_matched_ms,
            "crest_db": round(mix_matched_crest, 2),
        },
        "delta_mix_minus_ref": {
            "tilt_db": delta_tilt,
            "ms_ratio": delta_ms,
            "crest_db": round(crest_delta, 2),
        },
        "top_issues": issues,
    }

    if args.json:
        print(json.dumps(result, indent=2, default=str))
        return 0

    print(f"\n=== Reference comparison ===")
    print(f"Mix: {args.mix.name}  LUFS-I {mix_m['lufs_i']}  dBTP {mix_m['true_peak_dbtp']}")
    print(f"References ({len(ref_ms)}):")
    for r in ref_ms:
        print(f"  {Path(r['file']).name}  LUFS-I {r['lufs_i']}  dBTP {r['true_peak_dbtp']}")
    print(f"\nLoudness-matched to {round(target_lufs, 2)} LUFS-I for fair comparison.")
    print(f"\nTonal tilt delta (mix − ref avg), positive = mix louder in band:")
    for name, *_ in BANDS:
        print(f"  {name:>9}: {delta_tilt[name]:+.2f} dB")
    print(f"\nCrest factor delta: {crest_delta:+.2f} dB (negative = mix more compressed)")
    print(f"\nStereo M/S delta (positive = mix narrower than refs):")
    for name, *_ in BANDS:
        print(f"  {name:>9}: {delta_ms[name]:+.3f}")
    print(f"\nTop issues:")
    for i, issue in enumerate(issues, 1):
        print(f"  {i}. {issue}")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
