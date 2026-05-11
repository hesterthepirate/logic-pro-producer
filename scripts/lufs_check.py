#!/usr/bin/env python3
"""
lufs_check.py — Quick loudness and true-peak check for one or more audio files.

Tells you whether a file meets a stated loudness/peak target, with delta info.

Usage:
  python3 lufs_check.py <file.wav> [<file2.wav> ...] [--target -10] [--ceiling -1.0]

Default target: -10 LUFS-I, ceiling -1.0 dBTP (this plugin's default main streaming master target).

Dependencies:
  pip install numpy scipy pyloudnorm soundfile
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

try:
    import soundfile as sf
    import pyloudnorm as pyln
    from scipy.signal import resample_poly
except ImportError as e:
    print(f"Missing dependency: {e}. Run: pip install numpy scipy pyloudnorm soundfile",
          file=sys.stderr)
    sys.exit(1)


def db(x: float) -> float:
    return 20.0 * np.log10(max(x, 1e-12))


def measure(path: Path) -> dict:
    data, sr = sf.read(str(path), always_2d=True)
    data = data.astype(np.float64)

    meter = pyln.Meter(sr)
    lufs_i = meter.integrated_loudness(data)

    if data.shape[1] > 1:
        peaks = [np.max(np.abs(resample_poly(data[:, ch], 4, 1))) for ch in range(data.shape[1])]
        true_peak = max(peaks)
    else:
        true_peak = np.max(np.abs(resample_poly(data[:, 0], 4, 1)))
    true_peak_db = db(float(true_peak))

    return {
        "file": str(path),
        "sample_rate": sr,
        "channels": data.shape[1],
        "duration_sec": round(len(data) / sr, 2),
        "lufs_i": round(lufs_i, 2),
        "true_peak_dbtp": round(true_peak_db, 2),
    }


def verdict(measurement: dict, target_lufs: float, ceiling_dbtp: float, tolerance: float = 0.3) -> str:
    lufs_delta = measurement["lufs_i"] - target_lufs
    over_ceiling = measurement["true_peak_dbtp"] > ceiling_dbtp + 0.05
    lines = []

    if abs(lufs_delta) <= tolerance:
        lines.append(f"  LUFS-I OK ({measurement['lufs_i']} vs target {target_lufs}, delta {lufs_delta:+.2f})")
    elif lufs_delta > 0:
        lines.append(f"  LUFS-I LOUD  ({measurement['lufs_i']} vs target {target_lufs}, +{lufs_delta:.2f} dB over)")
    else:
        lines.append(f"  LUFS-I QUIET ({measurement['lufs_i']} vs target {target_lufs}, {lufs_delta:.2f} dB under)")

    if over_ceiling:
        lines.append(f"  TRUE PEAK OVER ceiling ({measurement['true_peak_dbtp']} dBTP > {ceiling_dbtp} dBTP)  ← FAIL")
    else:
        lines.append(f"  True peak OK ({measurement['true_peak_dbtp']} dBTP ≤ {ceiling_dbtp} dBTP)")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="LUFS + true-peak check vs target.")
    parser.add_argument("files", nargs="+", type=Path, help="One or more audio files.")
    parser.add_argument("--target", type=float, default=-10.0, help="Target LUFS-I (default -10).")
    parser.add_argument("--ceiling", type=float, default=-1.0, help="True-peak ceiling dBTP (default -1.0).")
    parser.add_argument("--tolerance", type=float, default=0.3, help="LUFS tolerance in dB (default 0.3).")
    args = parser.parse_args()

    overall_ok = True
    for f in args.files:
        if not f.exists():
            print(f"\nFile not found: {f}", file=sys.stderr)
            overall_ok = False
            continue
        m = measure(f)
        print(f"\n{m['file']}")
        print(f"  {m['duration_sec']}s @ {m['sample_rate']}Hz, {m['channels']}ch")
        v = verdict(m, args.target, args.ceiling, args.tolerance)
        print(v)
        if "FAIL" in v or "OVER" in v.upper():
            overall_ok = False

    print()
    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
