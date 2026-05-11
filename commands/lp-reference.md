---
description: Pass 5 — Reference comparison. Loudness-matched A/B against 2–3 commercial targets.
argument-hint: <path/to/mix.wav> <path/to/ref1.wav> [<ref2.wav> <ref3.wav>]
---

# /lp-reference — Pass 5: Reference Comparison

References beat guesswork. This pass loudness-matches your mix to commercial targets, then tells you exactly where it falls short — by frequency band, dynamics, stereo, and perceived punch.

## What to do

1. Confirm the user has the current mix bounce path and 1–3 reference song paths.
2. Run `scripts/reference_compare.py <mix> <ref1> [<ref2> <ref3>]`. The script does:
   - Loudness measurement (LUFS-I, LRA, true peak).
   - Loudness match: gain mix to match reference integrated LUFS for fair comparison.
   - Spectral tilt comparison across 5 bands.
   - Crest factor / dynamic comparison.
   - Stereo width per band.
3. Run the `mix-engineer` agent to interpret results.
4. Output diagnosis + a short list of concrete mix moves to apply before Pass 6.

## Output format

### Loudness reality check
- Current mix: LUFS-I, LRA, dBTP.
- References: same metrics.
- Loudness gap. Mix-matched values used for comparison.

### Tonal balance delta (loudness-matched)
For each band, state: mix vs. ref delta in dB, and verdict.
- Sub (20–60 Hz): __ dB. (too much / too little / good).
- Low (60–120 Hz): __ dB.
- Low-mid (120–400 Hz): __ dB. ← mud zone.
- Mid (400 Hz – 2 kHz): __ dB. ← presence/honk zone.
- High-mid (2–8 kHz): __ dB. ← bite/snare/vocal crack.
- Air (8–20 kHz): __ dB. ← top polish, hat cymbals.

### Dynamics
- Crest factor mix vs. ref. If much lower (more compressed), say so. If much higher, say so.
- Transient impact: kick + snare body vs. ref. Are your transients buried by glue comp?

### Stereo image
- Mid/side balance.
- Where is the mix narrower than ref? Where wider?
- Mono compatibility check.

### Vocal placement (subjective + spectral cue)
- Mix vocal 2k–4k region energy vs. ref. Buried, forward, or matched?
- Vocal sibilance band (5–10k) — harsher or smoother than ref?

### Top 3 fixes
The most leveraged moves only, ranked:
1. (e.g., "Pull 220 Hz down 2 dB on the music bus — clears the vocal.")
2. (e.g., "Vocal bus +1.5 dB ride during hooks, +0.5 dB everywhere — vocal sits 1.5 dB behind ref average.")
3. (e.g., "Air shelf at 12 kHz +1.5 dB on mix bus — ref has more presence above 10k.")

Avoid 10-item shopping lists. Pick the 3 highest-leverage moves.

## Rules

- Loudness match before judging. Loud always sounds better — that doesn't mean it is better.
- Don't chase a reference's exact tonal balance — every song has its own signature. Use refs to find *gaps*, not as templates.
- If the reference is mastered and yours isn't, that's the explanation for half the delta. Mark it.
- Vocal intelligibility ranks above everything else when comparing.

After Pass 5, either loop back to `/lp-static-mix`/`/lp-automation` to apply fixes, or proceed to `/lp-master-prep`.
