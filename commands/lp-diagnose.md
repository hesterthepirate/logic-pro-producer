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

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

### Diagnosis
Section-by-section arrangement call (intro / V1 / pre / hook / V2 / bridge / hook / outro). For each: **working / weak / dead / drags / good-but-too-long**. Cite bar counts.

Plus four sub-judgments:
- **Energy curve** — climb / plateau / sag, peak placement.
- **Hook** — replay value 1–10 in genre context, lift from verse, stickiness, stack support.
- **Vocal authority** — ownership, conviction, intelligibility.
- **Doubles / harmonies / ad-libs** — supporting or fighting.

### Root cause
Name the layer where the issues live: **songwriting / arrangement / performance / recording / sonics**. Be specific. "Hook chord 3 is the same as verse chord 3, so the hook doesn't lift" — not "the vibe is off."

### Exact moves
Priority list of **song-level issues to address before mixing**, ranked by leverage. **No EQ/plugin moves at this pass** — that's `/lp-static-mix` or later. Examples:
1. Rewrite hook chord 3 (currently same as verse, no lift).
2. Cut 4 bars from outro (drags 16 → 12).
3. Re-record V2 — current take rushes bars 9–12.

### Risk notes
What derails the next pass if these are not addressed. Reversibility vs. structural distinction (some fixes are mix-stage reversible; rewriting a hook isn't).

### Reference delta
If commercial references were provided with the bounce: where this sits — **competitive / close / not yet / song-problem**. Single biggest gap. If no references in scope: "N/A — apply at /lp-reference."

### Next pass
One sentence. Examples:
- "Move to `/lp-edit-plan`."
- "Stop. Songwriting issue: [specific]. Address before continuing."
- "Re-record [specific]."
- "Rewrite hook bars [X–Y]."

## Rules

- Source first. If the recording is bad, say so. Do not pretend mixing will fix it.
- Specific over vague. "Verse 2 loses momentum" is useless. "Verse 2 bars 5–8 stall because the melody doesn't develop and the drums don't change" is useful.
- Reference-grounded. Compare to the named references, not your imagination.
- Brutally honest, not cruel. The goal is records that compete.

After this pass, suggest `/lp-edit-plan` if the verdict is "move on," or stop and discuss song-level fixes if not.
