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

## Output format

### 1. Vocal level rides
- Phrase-level fader rides on lead vocal: list bars/beats and direction (e.g., "V1 bar 3 +1.5 dB, V1 bar 7 −1 dB, hook entry +1 dB").
- Use Logic's *track automation* on fader, not clip gain, for these (clip gain was for pre-comp source balancing in Pass 2).
- Doubles and harmonies: ride to support, not compete. Often −1 dB during melisma, +1 dB during sustained tails.

### 2. Hook lift moves
The hook must lift from the verse. Options to choose from, depending on the song:
- Vocal +1 to +2 dB.
- Open the HPF on vocal bus by 20–40 Hz to add chest weight.
- Send to long verb +2 to +3 dB on hook entry.
- Doubles/harmonies unmute or rise from −∞ to mix level.
- Drum bus +1 dB, or open a low-mid resonance.
- Stereo widener on synths/strings opens up.
- Reverse cymbal / FX hit on transition into hook.

Pick 2–4 moves max per hook, not all of them.

### 3. Drop / breakdown moves
- Filter sweep on music bus, or mute the bus entirely for 1–2 bars.
- Vocal pulled forward when music recedes.
- Add an audible ambience (room mics up, throw delay tail).
- Return: snare crack, snare roll, vocal throw, drum fill — pick the one the song wants.

### 4. Vocal throws & FX moments
- Specific words/phrases that get a delay throw (1/4, 1/8 dotted, etc.) with feedback decay clear before next phrase.
- One-off reverb throws on phrase tails ("hook last word into the abyss").
- Filter or stutter moments. Restraint — these are seasoning, not the dish.

### 5. Stereo/depth automation
- Pad width opens at hook entry (chorus pedal depth, M/S width).
- Vocal moves slightly forward (predelay shortens, reverb send dips) on emotional peak.

### 6. Mute automation
- Doubles muted in spoken-style verse, in on hook.
- Hats muted in breakdown.
- "Negative space" — let things drop out so the return matters.

### 7. Bus automation
- VOX BUS comp threshold: do NOT automate (that's flattening). Instead automate fader.
- DRUM BUS parallel comp send up 2 dB on hooks for thickness.
- Master bus: nothing automated yet (master prep is Pass 6).

## Anti-patterns to avoid

- Automating the master fader for "ducks" — do it on the music bus instead.
- Stacking automation to compensate for a broken static mix — go back to Pass 3.
- Riding everything. Some sections want to sit still.
- Automating compressor thresholds as a substitute for fader rides. Fader first.

## Render snapshot

Save as `MIX_AUTO_v1_<date>` Project Alternative. Bounce `MIX_AUTO_v1.wav` (no master limiter, peaking around −5 dBFS).

After this pass, suggest `/lp-reference` to A/B against commercial targets.
