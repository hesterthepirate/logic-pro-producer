---
description: Pass 2 — Edit + comp + source-cleanup plan. Fix the recording before fixing the sound.
argument-hint: [optional: focus area, e.g. "vocals" or "drums"]
---

# /lp-edit-plan — Pass 2: Edit & Source Cleanup

Source-first. Mixing bad recordings produces well-polished bad records. This pass produces an **editor's worksheet** the user (or future automation) executes inside Logic.

## What to do

1. Run the `editor` agent.
2. Load the `vocal-production` skill if vocals are in scope.
3. Load the `logic-pro-operations` skill for Flex Time, Flex Pitch, comping, strip silence, fades.
4. Produce a numbered worksheet of edit moves.

## Output format

### Lead vocal
For each take/comp:
1. Comp call: which take wins each phrase. If multiple takes given, say bar/beat boundaries.
2. Timing: phrases or syllables that need Flex Time. Be specific: "verse 1 bar 3 beat 4, 'love' rushes by ~40ms".
3. Pitch: phrases that need correction. Restraint default. Note any phrase where character should be preserved.
4. Breaths: which to keep (musical, supports phrase), which to attenuate (-6 to -12 dB), which to delete (between phrases, no musical purpose).
5. Clicks / mouth noise / handling noise: locations.
6. Pops / plosives: locations + recommendation (de-plosive, clip gain dip 80Hz, or re-record).
7. Sibilance hotspots (frequency + bar/beat) for later de-essing in mix.

### Doubles, harmonies, ad-libs
- Tightness: align to lead within ±10ms? Or keep loose deliberately?
- Pitch alignment to lead.
- Levels of dirt to keep (texture vs. noise).

### Drums (if multitrack)
- Phase between kick in/out, snare top/bot.
- Bleed: gate vs. clip gain vs. leave.
- Transient cleanup, sample replacement candidates (kick body? snare crack?).
- Crash/cymbal placement clean-up.

### Bass / 808
- Tuning check vs. key.
- Sub conflicts with kick (sidechain? clip gain? key change?).
- DI vs. amp blend decisions (if both exist).

### Session organization (do these before mixing)
- Rename: every track in plain English ("LEAD VOX", "VOX DBL L", "VOX AD-LIB 3", not "Audio 14").
- Color: vocals one color family, drums another, music another.
- Track stacks: Vocals (Lead, Doubles, Harmonies, Ad-libs), Drums (Kick, Snare, Hats, Perc, Room), Bass, Music.
- Markers: Intro / V1 / Pre / Hook / V2 / Bridge / Hook / Outro with bar numbers.
- Save a versioned project alternative: `File > Project Alternatives > New Alternative...` named `EDITED_<date>`.

### Source-quality flags (escalate before continuing)
List any take that, in your judgment, should be re-recorded rather than fixed. Examples:
- Vocal performance falls apart in delivery, not just tuning.
- Acoustic guitar recorded with wrong mic placement (boomy or phasey unfixable).
- DI bass clipped at source.
If any flagged, recommend a re-record session before continuing the workflow.

## Rules

- Edit beats plugins. Always.
- Restraint on pitch correction. Character matters. Don't kill the performance.
- Versioned snapshots before destructive moves. Use Project Alternatives.
- If the source is genuinely unfixable, say so. Do not pretend.

After this pass, suggest `/lp-static-mix`.
