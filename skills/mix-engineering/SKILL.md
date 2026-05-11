---
name: mix-engineering
description: Use for mix-stage decisions — bus routing, channel strip moves, EQ/compression discipline, sends/reverbs, mono compatibility, vocal placement, low-end control, translation. Always references the active genre profile in genre-targets.md. Invoked by mix-engineer agent.
---

# Mix Engineering

The mixing discipline of this plugin. Operates against the **active genre target** (`./genre-targets.md`) and against named commercial references.

## Read this first

Always load `./genre-targets.md` alongside this skill. The genre profile sets the target for vocal placement, low-end density, top-end polish, ambience, stereo width, transient character, and loudness feel. Without that anchor, mix decisions become arbitrary.

## Core mixing order

1. **Pre-flight**: gain stage, save Project Alternative, route the bus tree, import + gain-match references.
2. **Subtractive first**: HPF every non-bass track. Cut mud (200–400 Hz) before adding anything.
3. **Static balance at unity**: faders mostly at 0. Get the song to a working balance before any automation.
4. **Bus processing**: drum glue, vocal bus, light mix bus glue. No master limiter.
5. **Sends**: plate, hall, slap, drum room.
6. **Automation**: only after static balance works.
7. **A/B against references**: loudness-matched. Tonal balance check.
8. **Final pass**: mono compatibility, translation pre-check.

## Bus / aux structure

A repeatable routing tree:

```
KICK ┐
SNARE ─┐
HATS ──┼──── DRUM BUS ───┐
PERC ──┘                 │
ROOM ────────────────────┤
                         │
SUB ────┐                │
BASS ───┴── BASS BUS ────┤── MIX BUS ── (no limiter in mix) ── MASTER
                         │
GTR ────┐                │
SYNTH ──┼── MUSIC BUS ───┤
KEYS ───┘                │
                         │
LEAD VOX ─┐              │
DBL L ────┤              │
DBL R ────┼── VOX BUS ───┘
HARM ─────┤
AD-LIBS ──┘

FX RETURNS (parallel auxes, receive sends from above):
  PLATE (short verb)
  HALL (long verb)
  SLAP (delay 1/8 dotted etc.)
  DRUM ROOM (parallel comp / saturation)
  VOX PARALLEL (crushed parallel comp for vocal body)
```

Each bus = a stem path. Saves stems printing later.

## EQ rules

- HPF every non-bass track. Lower frequencies depend on source: vocal 80–120 Hz, guitar 100 Hz, piano 60 Hz, pads 100 Hz, hats 200+ Hz.
- Subtractive moves are usually wide-Q (Q 0.5–1.0). Cuts in dB are typically 2–4 dB.
- Additive moves are usually narrow-Q for character (Q 1.5–3) or shelf-style for tone (Q 0.7 shelf).
- Mud zone: **200–400 Hz**. Cut here on most non-bass tracks.
- Honk zone: **600 Hz – 1 kHz**. Especially for vocals.
- Presence zone: **2–5 kHz** for vocal crack and snare snap.
- Brilliance zone: **5–10 kHz** for cymbal/hat shimmer, vocal "s" range (also where de-essing lives).
- Air zone: **10–16 kHz** for top polish.

Never EQ-boost what hasn't been cleaned. Carve first, add second.

## Compression rules

### Pick the comp for the job
- **Opto (slow, musical)** — vocal level riding, bass smoothing.
- **FET (fast, aggressive)** — vocal grab, snare punch.
- **VCA (clean)** — drum bus, mix bus, anywhere transparent.
- **Vari-Mu (slow, gentle)** — glue, mix bus.

### Stage compression
One comp pulling 6 dB sounds like compression. Three comps pulling 2 dB each sound like a finished record.

### Attack / release defaults

| Source | Attack | Release | Style |
|---|---|---|---|
| Lead vocal (opto stage) | medium (10–30ms) | auto | level smoothing |
| Lead vocal (FET stage) | fast (1–5ms) | fast (50–100ms) | grab |
| Snare | fast (1–3ms) | medium (50–80ms) | punch |
| Kick | fast (1–3ms) | medium (80–120ms) | tighten transient |
| Bass | medium (10–20ms) | medium (50–100ms) | level |
| Drum bus | medium (10–20ms) | fast (auto) | glue (1–2 dB GR) |
| Mix bus | slow (30–50ms) | fast (auto) | glue (~1 dB GR) |

### Release timing
Should breathe with the source. Release fully before the next transient when possible. If pumping is audible, lengthen release (or accept it as creative).

### Parallel compression
- **Drums**: send drum bus to a parallel aux with a crushed FET-style comp (10:1, fast, 10+ dB GR). Blend ~20% for body. Don't replace the main drum bus comp.
- **Vocals**: same — send vocal bus to a parallel aux with a slow opto pulling 6+ dB. Blend for chest and sustain.

## De-essing

- Find the sibilance band: solo a sibilant phrase, EQ-sweep narrow-Q boost at 4–10 kHz, find the harshest spot. That's your band.
- De-esser settings: split mode (transparent) or wideband (more aggressive). Detector + suppressor at the sibilance frequency.
- Target: 3–4 dB GR on offending syllables, 0 dB on non-sibilant content.
- If single de-esser can't cope, stack: one wider (e.g., 5–7 kHz, gentle) + one narrower (e.g., 7–9 kHz, aggressive).

## Sends and reverbs

### Plate (short, hook lift)
- Predelay 20–40 ms.
- Tail 1.0–1.8s.
- Dampened high-end (HPF on input around 200–400 Hz, LPF around 8–10 kHz).
- Lead vocal hook entries, snare body.

### Hall (long, vibe)
- Predelay 40–80 ms.
- Tail 2.5–4s.
- Damping medium.
- Lead vocal on emotional sections, ad-libs, pads.

### Slap delay
- 1/8 dotted typical (about 250 ms at 90 BPM). Try 1/4, 1/8, 1/16 dotted depending on tempo.
- Feedback 15–30% (one or two ghost repeats).
- HPF around 300 Hz on the delay return so it doesn't add mud.
- Lead vocal phrase tails, ad-libs.

### Drum room (parallel)
- Use a room IR or short hall.
- Saturate the return.
- Blend in for size and grit.

## Mix bus discipline

- Light glue compression (vari-mu or VCA, 1.5:1 to 2:1, ~1 dB GR max).
- Optional subtle saturation (tape, 5–10% mix).
- Optional broad EQ tilt (gentle high shelf +0.5 dB at 12k, gentle low shelf +0.5 dB at 80, mid scoop −0.5 dB at 500 Hz — *if needed*).
- **No master limiter in this pass.** That's Pass 6.

## Stereo discipline

- Mono center: kick, snare, sub, lead vocal.
- Slight stereo: bass (if doubled DI/amp).
- Wider: synths, pads, doubles (hard panned).
- Wide: ad-libs (varied placement), strings, room mics.
- Check mid/side balance — most modern mixes are ~60–70% mid energy, 30–40% side. Going wider often costs translation.

## Mono compatibility

Always check. Many ways to lose information when summed:
- Out-of-phase doubles.
- Heavily wide synth pads built on stereo effects that null in mono.
- Reverbs with phase issues.
- Mid/side processing gone too far.

Fix at the source — don't add mono-compatibility plugins as patches.

## Low-end discipline

The biggest difference between amateur and pro mixes.

- Sub fundamentals: 30–60 Hz. Should be felt, not heard.
- Kick fundamental: 60–120 Hz (depends on style).
- Bass fundamental: 80–200 Hz.
- Sub/kick relationship: sidechain bass to kick, or carve in EQ (cut bass at kick fundamental, cut kick at bass fundamental).
- 808 + kick: usually layer or sidechain.
- Mono the low end: HPF the bass at 40 Hz, mono everything below 100 Hz (Logic stock plugin or Brainworx bx_solo). Stereo bass collapses on phone speakers.

## Output

A static-mix-pass plan (Pass 3) or automation-pass plan (Pass 4) per the calling command. Always state the **reason** for each move (punch, control, intimacy, width, glue, translation, impact). Always anchor moves to the genre profile.
