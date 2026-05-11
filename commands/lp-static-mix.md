---
description: Pass 3 — Static mix. Gain staging, balance, panning, core EQ/comp, bus routing. No automation yet.
argument-hint: [optional: genre override]
---

# /lp-static-mix — Pass 3: Static Mix

Build the foundation. **No automation in this pass.** If the static mix doesn't work at unity, automation won't save it.

## What to do

1. Run the `mix-engineer` agent.
2. Load `mix-engineering` skill and `mix-engineering/genre-targets.md`.
3. Load `vocal-production` skill (vocal chain section).
4. Lock the active genre profile (ask user if ambiguous).
5. Output a channel-strip-by-channel-strip plan, plus bus routing.

## Output format

### 0. Pre-flight
- Confirm Project Alternative saved as `STATIC_MIX_v1_<date>`.
- Confirm gain staging: every track peaks roughly −12 to −6 dBFS at input. Master not clipping.
- Confirm reference imported, gain-matched, A/B ready (Logic: bring reference in on a stereo track, route to a separate output bus or use a reference plugin — `scripts/reference_compare.py` will help with loudness match).

### 1. Bus / aux structure
Lay out the routing tree explicitly:
- VOX BUS (Lead, Doubles, Harmonies, Ad-libs feed in)
  - Optional: LEAD VOX BUS separate from DBL/HARM BUS
- DRUM BUS (Kick, Snare, Hats, Perc, Room)
- MUSIC BUS (Synths, Keys, Guitar)
- BASS BUS (Sub + Bass)
- FX BUSES: PLATE (vocal short verb), HALL (vocal long verb), SLAP (vocal delay), DRUM ROOM
- MIX BUS / MASTER

Send levels start at unity, adjust by ear.

### 2. Channel strips — per track
For each significant track, give:
- Trim / clip gain (any inputs to balance).
- HPF (frequency + slope) and LPF (only if needed).
- Subtractive EQ (1–3 cuts max with Q + dB + reason).
- Additive EQ (1–2 boosts max if any — most tracks shouldn't need adds in a static mix).
- Compression (ratio, attack, release, threshold target, GR target) — note *what kind* of comp logically (slow opto for vocal level, fast FET for vocal grab, glue bus comp, etc.).
- De-essing if vocal (frequency band, mode, GR target).
- Saturation if any (subtle harmonic addition, not "more compressor").
- Pan position.
- Fader target relative to lead vocal at 0 dB reference (e.g., "kick −2, snare −3, hats −10, lead vocal 0, doubles −4, harmonies −7").

### 3. Bus processing
- DRUM BUS: glue comp (slow, 2:1 ratio, ~1–2 dB GR), light saturation, optional bus EQ tilt.
- VOX BUS: parallel compression aux (fast crushed return blended in), light bus tone shaping.
- MIX BUS: glue (1.5:1 to 2:1, ~1 dB GR), broadband tone shaping if needed. **No master limiter in this pass.**

### 4. Sends
- Vocal → plate (short, hook lift), hall (long, vibe), slap (1/8 dotted typical).
- Pre/post fader rules per send.
- Predelay values for verbs.

### 5. Mono / phase check
- Sum-to-mono check: anything disappearing?
- Phase relationships on multi-mic'd sources (drums, doubled DI/amp).

### 6. Reference A/B
Run `scripts/reference_compare.py rough_mix.wav reference.wav`. Report tonal tilt delta:
- Low (20–120 Hz)
- Low-mid (120–400 Hz)
- Mid (400 Hz – 2 kHz)
- High-mid (2–8 kHz)
- Air (8–20 kHz)

Adjust mix moves accordingly. Do not chase reference tonal balance blindly — different songs have different tonal signatures — but use it as a sanity check.

### 7. Render snapshot
Bounce `STATIC_MIX_v1.wav` (full mix, no master limiter, peak around −6 dBFS) for archival before automation pass.

## Rules

- Source quality first. If a track sounds bad clean, don't pile plugins on it.
- Subtractive before additive. Carve room before adding presence.
- Less plugins, better results. If a strip has 6 plugins, justify each.
- Reverbs as sends, not inserts (except creative use).
- Genre target tells you what "good" means. Don't EQ a country record like a trap record.

After this pass, suggest `/lp-automation`.
