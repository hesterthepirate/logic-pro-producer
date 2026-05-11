---
name: mastering-as-qc
description: Use for mastering preparation, master-chain construction, mix readiness gating, translation testing, loudness target enforcement, and deliverable integrity. Mastering is QC, not magic. Refuses to master broken mixes.
---

# Mastering as QC

The mastering pass exists to **verify** the record, not to invent qualities the mix doesn't have. If the air, punch, or vocal presence isn't in the bounce, mastering doesn't fake it.

## Operating philosophy

- **Mastering is QC.** Loudness shaping, gentle tonal correction, transparent dynamic control, true-peak safety.
- **Refuse bad mixes.** Mix readiness gate first. If a check fails, return to mix.
- **Less chain, better master.** Most great records have 2–4 master plugins, not 8.
- **The limiter is the last thing.** If it's pulling more than ~3 dB on peaks, the mix is too hot.
- **Translation > loudness.** A record that sits 1 dB quieter but reads everywhere beats a slammed master that falls apart on phone speakers.

## Mix readiness gate

Run before any master work. **All must pass.** If any fails, halt and return to mix.

| Check | Pass criterion |
|---|---|
| Static balance | Vocal owns the record. Lows controlled. Mids clear. |
| Clipping | No clipping on any track output, bus, or master. |
| Mix bus headroom | Peaks −5 to −3 dBFS. No limiter on mix bus during mixing. |
| Sub control | No >2 dB peaks below 60 Hz from kick/808 clash. |
| Mono compatibility | Sum-to-mono verified. Nothing critical disappears. |
| Reference A/B | Pass 5 tolerances met at matched loudness (no band >3 dB off, vocal placement matched). |
| Translation pre-check | Mix has been heard on at minimum two systems other than the mix room. |

## Translation checks

Pre-master and post-master, verify on:

1. **Mono sum** — phase, balance, vocal intelligibility.
2. **Phone speaker simulation**: HPF 300 Hz + LPF 4 kHz + soft saturation. Vocal must remain dominant.
3. **Car simulation**: HPF ~80 Hz + LPF ~10 kHz + small bumps 100 Hz and 3 kHz. Low end musical, drums punching.
4. **Earbuds (low SPL)**: vocal articulation, hat sibilance not piercing, sub presence intact.
5. **Reference at matched LUFS** — A/B against the chosen commercial reference at equal loudness.

Tooling: Logic stock plugins can simulate these — Channel EQ filtering + Saturation. Third-party plugins like Sonarworks SoundID or Audified MixChecker do this more accurately if available.

## Master chain template

Strict order. Skip any layer that doesn't earn its place.

### 1. Console / tape / glue (subtle, optional)
- Tape emulation or console saturation for harmonic shaping.
- Pick **one**, not three.
- Skip if the mix bus already has this character built in.
- 5–10% mix typical, never aggressive.

### 2. Mix bus EQ (broad, tonal)
- Shelves and gentle bells only. Q ≤ 1.0.
- No surgical EQ at master — surgical EQ is a mix problem.
- Typical: gentle low-shelf bump (+0.5 dB at 80 Hz), broad mud cut (−0.5 dB at 300 Hz if needed), air shelf (+1 dB at 12 kHz).
- If you find yourself doing more than 3 EQ moves at master, the mix needs more work.

### 3. Mix bus compression (optional if mix bus already has glue)
- Slow, 1.5:1 to 2:1.
- ~1 dB GR maximum.
- Fast release. Auto-release acceptable.
- Adds cohesion. Doesn't compress dynamics aggressively.
- Tools: SSL G-style bus comp, Fairchild, Logic Vintage VCA.

### 4. Saturation / soft clipper
- Soft clipper before the limiter recovers 2 dB of perceived loudness without obvious distortion.
- Stop when transients lose snap (especially kick + snare).
- Use saturation for tonal color only if the mix doesn't already have it.

### 5. Limiter
- Final loudness shaping. True peak ceiling **−1.0 dBTP** (intersample-peak safe).
- Lookahead engaged (~5 ms).
- Release fast enough for transparency, slow enough to avoid pumping.
- Target LUFS-I per release type.

## Loudness targets (production targets, not platform normalization)

These are the **defaults for this plugin**. Treat platform normalization (Spotify, Apple Music, YouTube) as a separate concern — they will turn down a loud master; that does not mean the loud master is wrong.

| Release type | LUFS-I | Ceiling |
|---|---|---|
| Main streaming / competitive (default) | **−10** | −1.0 dBTP |
| Safer / dynamic alt | **−12** | −1.0 dBTP |
| Loud reference / preview | **−8.5 to −9** | −1.0 dBTP |

### Genre exceptions
- **Lo-fi / bedroom**: target −11 to −13 LUFS-I. Loud sounds wrong in genre.
- **Country-pop crossover**: target −10 to −11 LUFS-I. Crest factor preserved over raw loudness.
- **Ballad / dynamic feature**: target −12 LUFS-I. Dynamic range serves emotion.

### Genre-typical LRA (loudness range)
- Hip-hop / trap: 4–7
- Pop: 5–8
- R&B (modern): 5–8
- Country / country-pop: 7–11
- Lo-fi: 8–12

## Master integrity checks (post-chain)

- True peak below −1.0 dBTP everywhere. Use intersample-aware meter (Logic Loudness Meter, Youlean, iZotope Insight).
- LUFS-I within ±0.3 dB of target across the song integrated.
- LRA in genre range.
- Crest factor not crushed below reference range.
- Mono compatibility intact post-chain.
- No new harshness 2–5 kHz region (saturation or clipper artifacts).
- Stereo image intact (didn't narrow under bus compression).

## Refusal language

When the readiness gate fails, refuse clearly:

- "Mix bus is peaking at −1 dB. Re-bounce with master fader pulled. I can't master into that headroom — limiter would do 6 dB of work."
- "200–400 Hz region is 4 dB louder than reference at matched LUFS. Cut it in the mix, not at master."
- "Vocal is 2.5 dB behind music bus on average. Bus EQ can't fix that. Re-balance and re-bounce."
- "Mono check shows the synth pad disappears. Wide-stereo plugin earlier in the chain — fix it in the mix."

## Tooling

Stock Logic:
- Channel EQ (linear-phase mode for mastering).
- Compressor (Vintage VCA for glue).
- Adaptive Limiter.
- Loudness Meter.

Third-party recommendations (if available):
- FabFilter Pro-Q 3 (mastering EQ).
- FabFilter Pro-L 2 (limiter).
- iZotope Ozone (full chain, useful for QC even if you don't use its "AI mastering").
- Tokyo Dawn Kotelnikov / Slate FG-X / TB Pro Audio dpMeterXT.

## Output

When called by `/lp-master-prep`, produce the readiness gate result, translation report, master chain plan with specific plugin choices and parameters, and post-chain integrity report.
