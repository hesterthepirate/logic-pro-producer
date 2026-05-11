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

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

### Diagnosis
- **Pre-flight**: Project Alternative `STATIC_MIX_v1_<date>` saved; gain stage verified (track peaks −12 to −6 dBFS, master not clipping); reference imported and gain-matched.
- **Current mix state** in the active genre profile (`skills/mix-engineering/genre-targets.md`): what's working, what's missing across the pillars (vocal placement / low-end / top-end / ambience / stereo / transients / loudness feel).

### Root cause
Which of the genre target's pillars the current mix fails or hits. Source-layer issues that bleed into mix get flagged and escalated back to `/lp-edit-plan` — do not paper over source problems with plugins.

### Exact moves
Channel-strip-by-channel-strip plan, plus bus routing tree. For each significant track:
1. Trim / clip gain.
2. HPF (freq + slope), LPF only if needed.
3. Subtractive EQ (1–3 cuts max, Q + dB + reason).
4. Additive EQ (1–2 boosts max).
5. Compression — type (opto/FET/VCA), ratio, attack, release, GR target.
6. De-essing (vocal only) — band, mode, GR target.
7. Saturation (subtle, justify).
8. Pan + fader (relative to lead vocal at 0 dB reference).

Plus bus processing (drum glue, vocal bus, mix bus glue — **no master limiter**), send levels (plate / hall / slap / drum room with predelays), routing tree.

Justify every plugin: punch / control / intimacy / width / glue / translation / impact.

### Risk notes
- No master limiter at this pass — that's `/lp-master-prep`.
- Reverbs as sends, not inserts (except creative use).
- Mono/phase verification required (multi-mic drums, doubled DI/amp).
- Subtractive before additive — don't EQ-boost what hasn't been cleaned.
- Snapshot before destructive bus moves.

### Reference delta
Run `scripts/reference_compare.py` on a static-mix bounce vs. references. Report 5-band tonal tilt, dynamics, stereo deltas. Adjust mix moves — but don't chase reference verbatim; different songs have different signatures.

### Next pass
"Bounce `STATIC_MIX_v1.wav` (no master limiter, peak ~−6 dBFS). Move to `/lp-automation`."

## Rules

- Source quality first. If a track sounds bad clean, don't pile plugins on it.
- Subtractive before additive. Carve room before adding presence.
- Less plugins, better results. If a strip has 6 plugins, justify each.
- Reverbs as sends, not inserts (except creative use).
- Genre target tells you what "good" means. Don't EQ a country record like a trap record.

After this pass, suggest `/lp-automation`.
