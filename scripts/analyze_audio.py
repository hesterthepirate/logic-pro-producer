#!/usr/bin/env python3
"""
analyze_audio.py — Tonal balance, dynamics, and stereo analysis for a single audio file.

Outputs a JSON report with:
  - LUFS-I (integrated loudness)
  - True peak (dBTP)
  - LRA (loudness range)
  - 5-band tonal tilt (sub / low / low-mid / mid / high-mid / high)
  - Crest factor
  - Per-band M/S ratio (stereo width by band)

Usage:
  python3 analyze_audio.py <path/to/audio.wav> [--json]

Dependencies:
  pip install numpy scipy librosa pyloudnorm soundfile
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np

try:
    import soundfile as sf
    import pyloudnorm as pyln
    from scipy.signal import butter, sosfiltfilt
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


@dataclass
class AnalysisReport:
    file: str
    sample_rate: int
    duration_sec: float
    channels: int
    lufs_i: float
    lufs_st_max: float
    true_peak_dbtp: float
    lra: float
    crest_factor_db: float
    tonal_tilt_db: dict
    stereo_mid_side_ratio: dict


def load_audio(path: Path) -> tuple[np.ndarray, int]:
    data, sr = sf.read(str(path), always_2d=True)
    return data.astype(np.float64), sr


def bandpass_filter(data: np.ndarray, low: float, high: float, sr: int) -> np.ndarray:
    nyq = sr / 2.0
    low_norm = max(low / nyq, 1e-6)
    high_norm = min(high / nyq, 0.999999)
    if low_norm >= high_norm:
        return np.zeros_like(data)
    sos = butter(4, [low_norm, high_norm], btype="band", output="sos")
    if data.ndim == 1:
        return sosfiltfilt(sos, data)
    return np.column_stack([sosfiltfilt(sos, data[:, ch]) for ch in range(data.shape[1])])


def rms(data: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.square(data))))


def db(x: float) -> float:
    return 20.0 * np.log10(max(x, 1e-12))


def loudness_measurements(data: np.ndarray, sr: int) -> tuple[float, float, float]:
    meter = pyln.Meter(sr)
    mono = data.mean(axis=1) if data.ndim > 1 else data
    if mono.ndim == 1:
        for_lufs = mono.reshape(-1, 1) if data.ndim > 1 else mono
    else:
        for_lufs = data
    lufs_i = meter.integrated_loudness(data if data.ndim > 1 else data.reshape(-1, 1))
    block_lufs = []
    win = int(sr * 3.0)
    for start in range(0, max(0, len(data) - win), int(sr * 0.1)):
        block = data[start : start + win]
        if data.ndim > 1:
            block_lufs.append(meter.integrated_loudness(block))
        else:
            block_lufs.append(meter.integrated_loudness(block.reshape(-1, 1)))
    if block_lufs:
        block_lufs_clean = [l for l in block_lufs if np.isfinite(l)]
        st_max = max(block_lufs_clean) if block_lufs_clean else float("nan")
        finite = sorted(block_lufs_clean)
        if len(finite) > 1:
            lra = finite[int(0.95 * (len(finite) - 1))] - finite[int(0.10 * (len(finite) - 1))]
        else:
            lra = 0.0
    else:
        st_max = float("nan")
        lra = 0.0
    return lufs_i, st_max, lra


def true_peak_dbtp(data: np.ndarray, sr: int, oversample: int = 4) -> float:
    """Approximate true peak via 4x oversampling per ITU BS.1770-style approach."""
    from scipy.signal import resample_poly
    if data.ndim > 1:
        peaks = [np.max(np.abs(resample_poly(data[:, ch], oversample, 1))) for ch in range(data.shape[1])]
        peak = max(peaks)
    else:
        peak = np.max(np.abs(resample_poly(data, oversample, 1)))
    return db(float(peak))


def crest_factor_db(data: np.ndarray) -> float:
    mono = data.mean(axis=1) if data.ndim > 1 else data
    peak = float(np.max(np.abs(mono)))
    r = rms(mono)
    if r < 1e-12:
        return 0.0
    return db(peak) - db(r)


def tonal_tilt(data: np.ndarray, sr: int) -> dict:
    """Return per-band RMS in dBFS."""
    out = {}
    for name, low, high in BANDS:
        filtered = bandpass_filter(data, low, high, sr)
        r = rms(filtered)
        out[name] = round(db(r), 2)
    return out


def mid_side_ratio_per_band(data: np.ndarray, sr: int) -> dict:
    """For stereo files, compute M/S energy ratio per band. For mono, returns 1.0 across."""
    if data.ndim < 2 or data.shape[1] < 2:
        return {name: 1.0 for name, *_ in BANDS}
    L = data[:, 0]
    R = data[:, 1]
    M = 0.5 * (L + R)
    S = 0.5 * (L - R)
    out = {}
    for name, low, high in BANDS:
        mb = bandpass_filter(M, low, high, sr)
        sb = bandpass_filter(S, low, high, sr)
        m_rms = rms(mb)
        s_rms = rms(sb)
        total = m_rms + s_rms
        if total < 1e-12:
            out[name] = 1.0
        else:
            out[name] = round(m_rms / total, 3)
    return out


def analyze(path: Path) -> AnalysisReport:
    data, sr = load_audio(path)
    duration = len(data) / sr
    channels = data.shape[1] if data.ndim > 1 else 1
    lufs_i, st_max, lra = loudness_measurements(data, sr)
    return AnalysisReport(
        file=str(path),
        sample_rate=sr,
        duration_sec=round(duration, 2),
        channels=channels,
        lufs_i=round(lufs_i, 2),
        lufs_st_max=round(st_max, 2) if np.isfinite(st_max) else float("nan"),
        true_peak_dbtp=round(true_peak_dbtp(data, sr), 2),
        lra=round(lra, 2),
        crest_factor_db=round(crest_factor_db(data), 2),
        tonal_tilt_db=tonal_tilt(data, sr),
        stereo_mid_side_ratio=mid_side_ratio_per_band(data, sr),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze audio file: LUFS, true peak, LRA, tonal tilt, stereo image.")
    parser.add_argument("file", type=Path, help="Path to audio file (wav/aif/flac/mp3 via soundfile).")
    parser.add_argument("--json", action="store_true", help="Output JSON only (no human-readable summary).")
    args = parser.parse_args()

    if not args.file.exists():
        print(f"File not found: {args.file}", file=sys.stderr)
        return 2

    report = analyze(args.file)
    out = asdict(report)

    if args.json:
        print(json.dumps(out, indent=2, default=str))
        return 0

    print(f"\n=== {report.file} ===")
    print(f"  duration: {report.duration_sec}s @ {report.sample_rate}Hz, {report.channels}ch")
    print(f"  LUFS-I:           {report.lufs_i}")
    print(f"  LUFS short-term max: {report.lufs_st_max}")
    print(f"  True Peak (dBTP): {report.true_peak_dbtp}")
    print(f"  LRA:              {report.lra}")
    print(f"  Crest Factor:     {report.crest_factor_db} dB")
    print(f"  Tonal tilt (RMS dBFS per band):")
    for k, v in report.tonal_tilt_db.items():
        print(f"    {k:>9}: {v} dB")
    print(f"  Stereo M/S ratio (1.0 = pure mid, 0.0 = pure side):")
    for k, v in report.stereo_mid_side_ratio.items():
        print(f"    {k:>9}: {v}")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
