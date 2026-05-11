---
description: Pass 4 — Automation, rides, throws, lift. Bring the record to life.
argument-hint: [optional: focus, e.g. "vocal rides" or "hook lift"]
---

# /lp-automation — Pass 4: Automation & Excitement

Static mix is the floor. Automation is the difference between competent and competitive. **Automate over flattening compression.** If a vocal phrase disappears for a bar, ride it, don't crush the whole track.

## What to do

1. Run the `mix-engineer` agent in automation mode.
2. Cross-reference the `chief-producer` arrangement notes from `/lp-diagnose` — automation must serve emotional arc.
3. Output an automation map.

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

### Diagnosis
Where the static mix sits flat. Sections / phrases that need rides, lifts, throws, breakdowns, or mute moves. Cite bar/beat. Confirm the static mix actually works at unity before automating — if not, return to `/lp-static-mix`.

### Root cause
**Automation problem vs. static-mix problem.** If automation alone won't fix what's wrong (e.g., the hook is structurally weak, the song doesn't build), escalate back to `/lp-static-mix` or `/lp-diagnose`. Automation is for what disappears in spots, not what's broken everywhere.

### Exact moves
Automation map. For each move: **target (fader / send / EQ band / mute / width), bar/beat range, direction (+/− dB or open/close), motivation (lift / dip / throw / mute / open / narrow / widen)**.

Categories:
- **Vocal level rides** — phrase-by-phrase. Track-automation on fader, not clip gain.
- **Hook lift moves** — pick 2–4 per hook (vocal +1–2 dB, HPF open 20–40 Hz, send to hall +2–3 dB, doubles in, drum bus +1 dB, widen synths, riser/reverse cymbal on transition).
- **Drop / breakdown** — filter or mute music bus, vocal forward, audible ambience, deliberate return moment.
- **Vocal throws / FX moments** — specific words with delay throws (1/4, 1/8 dotted); restraint.
- **Stereo / depth automation** — pad width opens on hook, vocal predelay shortens on emotional peak.
- **Mute automation** — doubles in/out, hats out in breakdown, negative space.

### Risk notes
- Automate **fader**, not compressor threshold (avoid the flattening substitution).
- Never automate the master fader for ducks — do it on the music bus.
- Restraint on throws and FX — seasoning, not the dish.
- If you're using automation to compensate for a broken static mix, go back to Pass 3.
- Snapshot to `MIX_AUTO_v1_<date>` Project Alternative before committing.

### Reference delta
Compare hook-lift and breakdown moments to references at matched loudness — does the hook lift in your record match the hook lift in the reference? Note specific gaps (vocal not lifting enough, no breakdown contrast, etc.).

### Next pass
"Bounce `MIX_AUTO_v1.wav` (no master limiter, peak ~−5 dBFS). Move to `/lp-reference` for a loudness-matched A/B."
