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

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

This command's body **IS** the Reference delta section — the other canonical sections frame it.

### Diagnosis
- **Loudness reality**: LUFS-I, LRA, dBTP for mix and refs. Loudness gap. Matched values used for comparison.
- **Loudness-matched 5-band tonal tilt delta** (sub / low / low-mid / mid / high-mid / air): mix − ref average in dB per band.
- **Dynamics**: crest factor delta. LRA delta.
- **Stereo**: M/S ratio per band — where is the mix narrower / wider than refs?
- **Vocal placement**: 2–4 kHz energy delta vs. refs; sibilance band (5–10k) comparison.

### Root cause
For each significant delta, name the layer responsible: **mix EQ / mix dynamics / mix automation / mix vocal placement / pre-master gain / unfixable in mix (re-record)**. Don't blame the master if the gap is a mix issue.

### Exact moves
**Top 3 fixes only**, ranked by leverage. Specific (plugin, parameter, target track, value). Not a 10-item shopping list. Example:
1. Pull 220 Hz down 2 dB on the music bus — clears the vocal.
2. Vocal bus +1.5 dB ride on hooks, +0.5 dB elsewhere — sits 1.5 dB behind ref average currently.
3. Air shelf at 12 kHz +1.5 dB on mix bus — ref has more presence above 10k.

### Risk notes
- **Loudness-match before judging.** Louder always sounds subjectively "better."
- References are signals, not templates. Every record has its own signature.
- If reference is mastered and yours isn't, mark that — explains roughly half of any delta.
- Don't widen the low end. Don't chase a reference's exact tilt — fix the largest gaps, leave the small ones.

### Reference delta
See Diagnosis above. Headline summary:
- **Biggest tonal gap**: [band] [+/− dB].
- **Dynamics**: more compressed / less compressed than refs by [X dB].
- **Stereo**: [band] narrower / wider than refs.
- **Vocal**: matched / buried by [X dB] / forward by [X dB].

### Next pass
"Apply the top 3 fixes. Loop back to `/lp-static-mix` or `/lp-automation`. When deltas are within ±2 dB across bands and vocal placement is matched, move to `/lp-master-prep`."

## Rules

- Loudness match before judging. Loud always sounds better — that doesn't mean it is better.
- Don't chase a reference's exact tonal balance — every song has its own signature. Use refs to find *gaps*, not as templates.
- If the reference is mastered and yours isn't, that's the explanation for half the delta. Mark it.
- Vocal intelligibility ranks above everything else when comparing.

After Pass 5, either loop back to `/lp-static-mix`/`/lp-automation` to apply fixes, or proceed to `/lp-master-prep`.
