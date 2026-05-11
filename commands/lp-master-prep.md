---
description: Pass 6 — Translation + master prep. Mono check, car/phone/earbud check, master chain QC, loudness targets.
argument-hint: [optional: target, e.g. "streaming" or "club" or "preview"]
---

# /lp-master-prep — Pass 6: Translation & Master Prep

Mastering is QC, not magic. **If the mix isn't ready, refuse to master it.** Pretending a master will save a bad mix produces louder bad mixes.

## What to do

1. Run the `mastering-qc` agent.
2. Load the `mastering-as-qc` skill.
3. Run `scripts/lufs_check.py` on the latest mix bounce.
4. Check translation: mono sum, car simulation (high-pass + low-pass to approximate car speakers), phone speaker simulation (band-pass ~300–4kHz), earbuds (full range but quieter).
5. Either produce a master chain plan, or escalate back to mixing.

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

### Diagnosis
- **Mix readiness gate** (each pass/fail):
  - Static balance: vocal owns the record, lows controlled, mids clear?
  - No clipping on any track output or bus?
  - Mix bus peaks −5 to −3 dBFS, no limiter on mix bus during mixing?
  - Sub control: no >2 dB peaks below 60 Hz from kick/808 clash?
  - Mono compatibility verified?
  - Reference A/B within tolerance (from `/lp-reference`)?
- **Translation checks**: mono sum, phone-speaker sim (HPF 300 Hz + LPF 4 kHz + soft sat), car sim (HPF 80 + LPF 10k + small bumps 100/3k), earbuds at low SPL.

### Root cause
If any gate item fails: name the mix-side layer responsible (mix balance / mix bus level / phase / sub clash / vocal placement / pre-master gain). **Refusal is mandatory** when the gate fails — do not master a broken mix.

### Exact moves
**If gate passes**: master chain plan, in order:
1. Console / glue / tape (subtle, optional — pick ONE, not three).
2. Mix bus EQ — broad shelves and gentle bells only. No surgical EQ at master.
3. Mix bus compression (optional) — slow, 1.5:1 to 2:1, ~1 dB GR max.
4. Saturation / soft clipper — recover ~2 dB perceived loudness; stop when transients lose snap.
5. Limiter — target LUFS-I per release type, ceiling −1.0 dBTP.

Loudness target (production targets, not platform normalization):
- Main competitive: **−10 LUFS-I**.
- Safer / dynamic alt: **−12 LUFS-I**.
- Loud preview: **−8.5 to −9 LUFS-I**.
- Lo-fi: −11 to −13. Country-pop: −10 to −11. Ballad: −12.

**If gate fails**: list the mix-side fixes required before re-running this pass. No master chain at this point.

### Risk notes
- Limiter doing >3 dB GR on peaks = mix too hot, pull mix output, don't push the limiter.
- True peak ceiling −1.0 dBTP (intersample-aware meter, not sample-peak only).
- Surgical EQ at master = mix problem. Fix at mix, not master.
- Stop pushing the clipper when transients lose snap (especially kick + snare).
- Verify post-chain mono compatibility didn't break.

### Reference delta
Final loudness-matched A/B against named references **through the full master chain**. Tolerance: ≤2 dB on every band, vocal placement matched. Note any remaining gap.

### Next pass
- "Move to `/lp-export`." (gate passed, chain in place, integrity verified)
- "Stop. Mix-side fixes required: [list]. Return after addressing."

## Rules

- Master prep does not invent presence the mix doesn't have. If the air isn't in the bounce, don't fake it with broadband EQ — go back and add it where it belongs.
- The limiter is the last thing. If it's working harder than ~3 dB on peaks, the mix is hotter than it should be — pull mix bus pre-limiter level.
- Refuse to ship a master that fails translation checks for the sake of meeting a deadline.

After this pass, proceed to `/lp-export` for deliverables.
