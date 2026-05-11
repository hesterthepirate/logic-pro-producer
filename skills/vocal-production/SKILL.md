---
name: vocal-production
description: Use for all vocal work — comping, timing, tuning, breath/click cleanup, vocal chains, doubles/harmonies/ad-libs handling. Covers genre-aware vocal placement strategy. Invoked by editor and mix-engineer agents.
---

# Vocal Production

The vocal is the record. Almost always. This skill covers the full vocal workflow from raw tracking through final placement in the mix.

## Edit-stage vocal work

### Comping

1. Take Folder open. Listen to each take phrase-by-phrase.
2. Score each phrase for: pitch, timing, tone, conviction. Conviction wins ties.
3. Drag-select winners across takes. Logic auto-routes the comp.
4. Crossfade junctions (8–20 ms equal-power default). Listen for clicks; lengthen fade if hearing one.
5. **Energy match**: do not cut from a screamed-out take into a whispered take mid-syllable. The performance must read as continuous.
6. Save Project Alternative `EDITED_<date>` after comping.

### Timing cleanup

Flex Time, Monophonic mode. Spot-fix, don't grid-correct a whole performance.

Targets:
- Words that obviously rush or drag past ±60 ms.
- Consonants landing on or with the beat (especially "k", "t", "p", "s" plosives).
- Phrase entries — if the artist leans into the upbeat, preserve it; if accidentally late, nudge.

Don't quantize a vocal to a grid. Vocals breathe. The micro-timing is the performance.

### Tuning

Flex Pitch for transparent in-DAW correction. Restraint default:
- Snap fine pitch toward zero (centers each note on its scale degree).
- Leave gain, vibrato, formant intact.
- Manually evaluate every note. Slides, scoops, blue notes — leave them.

For aggressive Auto-Tune effect (T-Pain, modern trap melodic style), use Antares Auto-Tune Pro or Waves Tune Real-Time. Set retune speed fast (0–10ms typical), key/scale correct. See `supported-plugin-ui-control/SKILL.md` for safe operation profiles.

### Breath / click / mouth-noise discipline

Three categories:
1. **Keep musical** — full level. Phrase-defining breaths, "in-the-room" feel.
2. **Attenuate** — −6 to −12 dB clip gain dip. Breath audible but not distracting.
3. **Delete** — between phrases, no musical purpose. Strip silence with fades.

Pops / plosives:
- Mild: HPF 80 Hz on the plosive word only via clip-gain automation.
- Severe: de-plosive plugin (Logic stock or third-party).
- Disqualifying: re-take.

Mouth clicks, lip smacks:
- Spectral repair (iZotope RX or Logic's stock if subtle).
- Manual clip-edit if isolated.

Sibilance:
- Note locations and frequency band. De-essing handled at mix stage. Don't try to fix sibilance with EQ at edit stage — let dynamics handle it.

## Vocal chain — genre-aware

The vocal chain is the single most important set of decisions in a modern record. Always genre-driven.

### General chain order

```
[ Clip gain / cleanup ]  →  HPF  →  Subtractive EQ  →  Slow opto comp (level rider)  →  Fast FET comp (grab)  →  De-esser  →  Additive EQ / character  →  Saturation  →  [ Fader / sends ]
```

Variations by genre below.

### Modern hip-hop / trap lead vocal

- HPF 80–100 Hz.
- Subtractive: cut ~250–350 Hz, 2–3 dB, wide-Q (mud removal).
- Slow opto, 2–3 dB GR, attack med, release auto.
- Fast FET (Vintage FET), 1–2 dB GR, fast attack, release fast.
- De-ess 6–8 kHz, 3–4 dB GR on peaks, split mode.
- Additive: +1.5 dB shelf at 10 kHz (air); optional +1 dB narrow at 3–4 kHz (presence).
- Saturation: subtle tape or tube, ~10% mix.
- Sends: short plate (medium predelay 25 ms, short tail 1.0–1.5s), slap delay (1/8 dotted, 25% feedback), occasional long throw on phrase tails.

Vocal sits **forward**. Dry. Doubles tight on hook, sometimes muted on verse.

### Drake-style R&B lead vocal

- HPF 100 Hz.
- Subtractive: cut ~300 Hz, 2 dB, wide-Q.
- Slow opto, 3–4 dB GR — heavy level smoothing for that "in-your-ear" intimacy.
- Light FET, 1 dB GR — controlled, never aggressive.
- De-ess 7–9 kHz, gentle 2 dB GR.
- Additive: gentle 8–10 kHz shelf +1 dB; warmth bump at 200 Hz +0.5 dB if vocal needs body.
- Saturation: tape, slightly more (15–20% mix) for warmth.
- Sends: medium plate with longer predelay (40–60ms), longer tail (2.0s), low send level. Short slap occasionally. Hall on hook only.

Vocal is **intimate**, slightly behind the front edge of the music, with warmth. Doubles narrow and low.

### Dark R&B lead vocal

- HPF 80 Hz.
- Subtractive: cut 400–500 Hz, 2–3 dB (clears space for atmosphere).
- Slow opto, 4–5 dB GR (smooth, almost flat dynamics).
- FET, 1–2 dB GR.
- De-ess 6–8 kHz, 3 dB GR.
- Additive: roll off above 12 kHz (no air, deliberate). Slight 4 kHz cut on harshness.
- Saturation: tape, deeper, 25–30% mix. Sometimes intentional distortion in places.
- Sends: long hall with high predelay, low damping. Long delays (1/4 or 1/2). Throws on phrase tails very common.

Vocal sits **deeper in the mix**, wrapped in atmosphere. Dry vocal would feel wrong in genre.

### Glossy pop lead vocal

- HPF 100–120 Hz.
- Subtractive: cut 250 Hz 2 dB; cut 700 Hz 1–2 dB if honky.
- Slow opto, 3 dB GR.
- Fast FET, 2–3 dB GR.
- De-ess 6–8 kHz, 3–4 dB GR.
- Additive: +2 dB shelf at 12 kHz (air, bright finish). +1 dB at 4 kHz (presence). Gentle "smile" curve.
- Saturation: light tape, 10% mix.
- Sends: short plate generously; medium hall on hook; slap delay on phrase tails; vocal throw on key words.

Vocal is **bright, forward, polished**. Heavy automation. Stacks thick in hook, dry in verse.

### Lo-fi / bedroom lead vocal

- HPF 80 Hz.
- Often less compression than other genres — keep dynamics for character.
- Slow opto, 2 dB GR.
- Skip the FET stage. The opto carries it.
- De-ess minimal (1–2 dB GR if at all).
- Additive: LPF or shelf cut above 10 kHz, −2 to −3 dB (rolled-off air for warmth). Slight 200 Hz +1 dB for body.
- Saturation: tape or vinyl emulation, deeper (25–40%). Embrace the character.
- Sends: short room reverb (not plate, not hall), sometimes spring. Minimal.

Vocal is **honest, intimate, slightly imperfect**. Don't polish out the texture.

### Country fling / country-pop crossover lead vocal

- HPF 80 Hz.
- Subtractive: cut 300 Hz, 1.5–2 dB. Cut 1.2 kHz if nasal.
- Slow opto, 3 dB GR — story-first means level consistency matters; every word must land.
- Light FET, 1 dB GR, transparent — preserve performance character.
- De-ess 5–7 kHz, 2–3 dB GR. Country female vocals can have sharper sibilance.
- Additive: +1 dB shelf at 10 kHz; +0.5 to +1 dB at 3 kHz for intelligibility.
- Saturation: warm tube or tape, 15%. Preserve breath and texture.
- Sends: medium plate, longer predelay for spaciousness without losing intimacy. Light hall on hook only.

Vocal is **front, intelligible, intimate**. Less correction than pop. Every lyric must read. Character preserved.

## Doubles / harmonies / ad-libs

### Doubles
- Tighten timing to lead within ±10 ms (genre-dependent — pop tight, country looser).
- Pitch-correct to lead's intonation if visible drift.
- Pan: hard left/right is standard, less wide for intimate genres.
- Level: −4 to −6 dB below lead on average. Automate up on hook entry.
- Process: same chain as lead but lighter — less compression, less EQ.

### Harmonies
- Tune more strictly than doubles. Harmonies that are slightly off pull focus.
- Pan: spread across stereo field. Multiple parts? Stack them L/R/center, varying widths.
- Level: −6 to −10 dB below lead.
- Process: brighter than lead (give them air to sit above the music without muddying the lead).

### Ad-libs
- Often wider, sometimes effects-heavy.
- Heavy delay throws, reversed verb, pitched delay.
- Pan placements often unique (3/4 left, 1/2 right, etc.).
- Level: vary widely. Sometimes loud, sometimes whispered. Automation-heavy.

## Output

When invoked by `editor`, deliver the edit-stage worksheet (comping, timing, tuning, cleanup). When invoked by `mix-engineer`, deliver the genre-appropriate vocal chain and placement strategy. Always anchor moves to the active genre profile.
