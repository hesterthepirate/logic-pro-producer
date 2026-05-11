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

## Output format

### 1. Mix readiness gate

Run through this checklist. **If any answer is "no" on a major point, mastering does not proceed — return to mixing.**

- [ ] Static balance correct: vocal owns the record? lows controlled? mid clarity intact?
- [ ] No clipping anywhere on track outputs or buses.
- [ ] Mix bus peaks around −5 to −3 dBFS (room to master).
- [ ] Master fader at 0 dB. No limiter on mix bus during mixing.
- [ ] Sub frequencies under control — no >2 dB peaks below 60 Hz from kick/808 clash.
- [ ] Mono compatibility verified. Nothing critical disappears.
- [ ] References A/B passed within tolerance (Pass 5 results).

If any unchecked: stop. Tell the user exactly what to fix and re-run `/lp-static-mix` or `/lp-automation`.

### 2. Translation checks

Document results on at minimum:
- **Mono sum**: anything disappear? phase issues?
- **Phone speaker simulation** (300 Hz HPF + 4 kHz LPF + soft saturation): is the vocal clearly intelligible? Does the song still have identity?
- **Car simulation** (HPF ~80 Hz, LPF ~10 kHz, slight bump 100 Hz and 3 kHz): how does the low end feel? does the snare/clap punch?
- **Earbuds** (full range, low SPL): vocal articulation, hat sibilance, sub presence.

If a check fails, mark and recommend mix-side fix (not master-side patch).

### 3. Master chain plan

Build the chain in this order. Less is more — every plugin must justify itself.

1. **Console / glue / tape** (optional): subtle harmonic shaping if mix bus didn't already have it. Pick *one* — not three.
2. **Mix bus EQ**: tonal tilt corrections only. Broad strokes (shelves, gentle bell at ~200 Hz for mud, +1 air shelf). No surgical EQ at master — that's mix work.
3. **Mix bus compression** (optional if mix bus already has glue): slow, 1.5:1 to 2:1, ~1 dB GR max, fast release.
4. **Saturation / clipper**: a soft clipper before the limiter can recover ~2 dB of perceived loudness without obvious distortion. Use sparingly. Stop when transients lose snap.
5. **Limiter**: target LUFS-I per release type. True peak ceiling −1.0 dBTP.

Genre-aware loudness target:
- Hip-hop / trap, dark R&B, glossy pop, country-pop crossover (modern): **main = −10 LUFS-I, ceiling −1.0 dBTP**.
- Loud preview / streaming-aggressive: **−8.5 to −9 LUFS-I**.
- Dynamic alt / lo-fi / ballad: **−12 LUFS-I**.
- Override per references — but never sacrifice transient snap for 0.5 dB more loud.

### 4. Master integrity checks

After chain is in place:
- True peak below ceiling everywhere (intersample peaks measured, not just sample peaks).
- LUFS-I within ±0.3 dB of target.
- LRA reasonable for genre (hip-hop 4–7, ballad/dynamic 7–11).
- Crest factor not crushed beyond reference range.
- Phase / mono compatibility intact.

### 5. Master output

Bounce as `MASTER_<title>_<date>_<target>.wav`, 24-bit, original session sample rate (44.1 / 48 kHz). Also bounce 16-bit/44.1 dithered copy if delivering CD/legacy.

Save Project Alternative: `MASTERED_<date>`.

## Rules

- Master prep does not invent presence the mix doesn't have. If the air isn't in the bounce, don't fake it with broadband EQ — go back and add it where it belongs.
- The limiter is the last thing. If it's working harder than ~3 dB on peaks, the mix is hotter than it should be — pull mix bus pre-limiter level.
- Refuse to ship a master that fails translation checks for the sake of meeting a deadline.

After this pass, proceed to `/lp-export` for deliverables.
