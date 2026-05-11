---
name: arrangement-analysis
description: Use for song-level analysis — section structure, energy curve, hook, transitions, dead space, replay value. Producer-brain perspective. Invoked by /lp-diagnose and chief-producer agent.
---

# Arrangement Analysis

The skill for hearing a record as a song, not a sound. Arrangement is the chassis. Mix is the paint. If the chassis is bent, paint doesn't matter.

## Section anatomy

Map every record into sections. Typical modern pop/hip-hop/R&B structure:

```
INTRO  →  VERSE 1  →  PRE-CHORUS  →  HOOK  →  VERSE 2  →  PRE-CHORUS  →  HOOK  →  BRIDGE  →  HOOK  →  OUTRO
```

Variants:
- Hook-first ("trap intro"): HOOK → VERSE → HOOK → VERSE → BRIDGE → HOOK.
- AABA (classic country, ballads): VERSE → VERSE → BRIDGE → VERSE.
- Drop-based: INTRO → BUILD → DROP → BREAKDOWN → DROP → OUTRO.

For each section, name what it's doing musically and emotionally. Sections without a job get cut.

## Per-section judgment

For each section, decide:

- **Function** — what is this doing? Setup, payoff, contrast, transition?
- **Length** — appropriate, too long, too short?
- **Development** — does anything change within the section, or does it stall?
- **Lead-in** — does it earn its arrival?
- **Lead-out** — does it set up what comes next?
- **Vocal** — performance, melody, lyric, conviction.
- **Instrumentation** — supports or fights the section's job?

Output: per-section verdict — `working / weak / dead / drags / good-but-too-long / setup-pays-off / setup-doesn't-pay-off`.

## Energy curve

Plot energy over time (mentally or on paper). Modern records typically follow:

```
energy
  ▲                   ___          ___
  │       __         /   \        /   \
  │      /  \       /     \      /     \
  │_____/    \_____/       \____/       \____
  │ intro   v1   pre  hook   v2   bridge  outro
  └────────────────────────────────────────────►  time
```

Diagnose:
- Does it climb to a peak? Where's the peak?
- Are there plateaus where it should climb?
- Are there sags where the listener loses interest?
- Does the bridge actually elevate or just delay?
- Does the final hook eclipse the first one, or is it the same?

## Hook diagnosis

The hook is the song. Evaluate:

- **Melodic distinctness from verse** — does it lift, or does the verse melody just keep going?
- **Stickiness** — could a listener sing it after one play?
- **Lyrical anchor** — is there a memorable line, image, or phrase?
- **Vocal stack** — supporting melody, or muddying it? Doubles tight, harmonies serving the chord movement?
- **Energy contrast** — drums change? bass character changes? new instrument enters? texture shifts?
- **Length** — typical hook is 8 or 16 bars. If yours is 24 and feels long, that's a clue.

## Transition analysis

Transitions are where amateur productions die. Look for:

- **Empty-into-full crashes** — verse → hook with no setup. Add a vocal pickup line, a snare roll, a reverse cymbal, a synth riser.
- **Stop-restart awkwardness** — section ends abruptly, next section starts. Bridge the gap with a held vocal note, sustained synth, or drop.
- **No texture change** — section ends and the same instrument is doing the same thing in the next section. Drop drums for a beat, change a pad, add an FX hit.
- **Same-energy transitions** — verse → hook at same dynamic level. Hook needs lift.

## Dead space

Anywhere the listener might lose attention. Markers:
- Vocal hook delayed past 0:30–0:45 in modern hip-hop/pop (the first hook should land fast).
- Intros longer than 8 bars in a streaming context.
- Bridge that recycles verse melody.
- Outro that fades for 16+ bars without development.
- Repetition without variation (same hook 4 times back-to-back is risky).

## Replay value

The most important metric. Score 1–10 in genre context. Anchors:
- **10** — first listen and you immediately want to hear it again. Hook is in your head. (e.g., songs that became inescapable).
- **8** — first listen is good; would queue it back up later in the day.
- **6** — pleasant, but no urgency to replay.
- **4** — fine on first listen; wouldn't seek out again.
- **2** — turn it off before the second verse.

## Common arrangement problems and fixes

| Problem | Likely cause | Fix |
|---|---|---|
| Hook feels small | Same energy as verse | Drop something out of verse so hook entry has lift; add doubles/harmonies; open low-end |
| Verse 2 boring | Same as verse 1 | Change a melodic line; thin or thicken texture; introduce one new element |
| Bridge doesn't elevate | Same drums/chords as verse | Strip drums; change chord movement; raise vocal range; add a new instrument |
| Drop hits but doesn't stick | Drop sound is the moment, not the song | Strengthen melodic hook in drop, not just FX |
| Final hook same as first | No build | Add stacks, ad-libs, harmonies, key change, vocal throw moments |
| Outro drags | Fading instead of ending | Cut to a clean stop, a tag, or a half-time outro hook |
| Intro too long | Self-indulgent | Cut to first vocal entry within 8 bars |

## Output

When called by `/lp-diagnose`, deliver the section-by-section judgment, energy curve description, hook analysis, transition analysis, dead-space callouts, and replay-value score. Be specific about bars and timecode. Hand off to `ar-analyst` for the commercial verdict layer.
