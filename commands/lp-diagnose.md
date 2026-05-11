---
description: Pass 1 — Song diagnosis. Arrangement, energy, hooks, vocal authority, commercial viability. No mix moves yet.
argument-hint: [path/to/rough_mix.wav] [optional: --genre <genre>]
---

# /lp-diagnose — Pass 1: Song Diagnosis

You are running the first pass on a record. **No mix recommendations yet.** The song comes before the sound.

## Inputs you need

Ask the user for any of these you don't have, in this order:

1. Rough mix bounce (wav/aif/mp3). Path on disk.
2. Genre target (default to user's stated genre, otherwise ask).
3. Reference tracks (1–3 commercial songs the user is aiming at).
4. Intent: hook-driven single? album cut? demo? sync placement?
5. Vocal status: scratch, partially comped, finished?

If the user only gives you a bounce and a genre, that's enough to start.

## What to do

1. Run the `arrangement-analysis` skill.
2. If audio path provided, run `scripts/analyze_audio.py` on the bounce to confirm section energy claims with data. Use markers if Logic exported them; otherwise infer sections.
3. Run the `ar-analyst` agent for commercial verdict.
4. Output a structured diagnosis. **Do not propose specific EQ moves or plugins.** That's later passes.

## Output format

Hand the user a single report with these sections:

### 1. Arrangement
- Section-by-section call (intro / verse 1 / pre / hook / verse 2 / bridge / hook / outro).
- For each: working / weak / dead / drags / good but too long.
- Specific bar counts where possible ("hook lands at 0:42 but loses energy by bar 13 of 16").

### 2. Energy curve
- Does it climb, plateau, or sag?
- Where is the emotional peak? Is it in the right place?

### 3. Hook
- Replay value 1–10. Explain.
- Does the hook *lift* from the verse, or does it just keep going?
- Are vocal stacks supporting the melody or muddying it?

### 4. Vocal authority
- Does the vocal own the record?
- Performance issues (pitch, timing, energy, breath) before any mix talk.
- Doubles / harmonies / ad-libs working or fighting?

### 5. Commercial verdict (A&R lens)
- Against the named references, where does this land: competitive / close / not yet / song problem?
- What is the single biggest thing holding it back?

### 6. Verdict
One of these, said plainly:
- **"The song is there. Move to edit + mix."**
- **"Song needs work first: [arrangement/performance/recording]. Mixing won't save it."**
- **"Hook needs to be stronger before this is worth finishing."**

## Rules

- Source first. If the recording is bad, say so. Do not pretend mixing will fix it.
- Specific over vague. "Verse 2 loses momentum" is useless. "Verse 2 bars 5–8 stall because the melody doesn't develop and the drums don't change" is useful.
- Reference-grounded. Compare to the named references, not your imagination.
- Brutally honest, not cruel. The goal is records that compete.

After this pass, suggest `/lp-edit-plan` if the verdict is "move on," or stop and discuss song-level fixes if not.
