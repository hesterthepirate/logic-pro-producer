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

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

### Diagnosis
Source-state audit across the relevant domains:
- **Lead vocal** — comp coverage, timing issues, pitch issues, breaths, clicks/mouth noise, pops/plosives, sibilance hotspots (frequency + bar/beat).
- **Doubles, harmonies, ad-libs** — tightness vs. lead, pitch drift, texture decisions (dirt to keep vs. clean).
- **Drums (if multitrack)** — phase between kick in/out & snare top/bot, bleed, transient cleanup, sample-replacement candidates.
- **Bass / 808** — key tuning, sub vs. kick conflicts, DI/amp blend.
- **Session state** — track names, colors, stacks, markers, project alternatives.

### Root cause
Categorize each issue as **fixable in editing** vs. **requires re-recording**. Source-quality flags get an explicit re-track recommendation here.

### Exact moves
The editor's worksheet — numbered, executable in Logic. Bar/beat or timecode per move. Group by domain (lead vocal → backing vocals → drums → bass → session organization). For session organization: rename map, color map, stack structure, markers, target Project Alternative name (`EDITED_<date>`).

### Risk notes
- Save Project Alternative before destructive moves.
- Pitch-correction restraint — preserve character. Don't snap slides, scoops, intentional bends.
- Energy match at comp junctions — don't cut from a shouted take into a whispered take mid-syllable.
- Musical breaths stay. Only attenuate or delete what doesn't serve.

### Reference delta
Generally **N/A** at this pass — edit decisions are source-quality driven, not reference-driven. Exception: if a stylistic reference dictates a specific feel (e.g., tight grid vs. loose pocket), note it here.

### Next pass
One sentence:
- "Move to `/lp-static-mix`."
- "Stop. Re-record [specific] before continuing."

## Rules

- Edit beats plugins. Always.
- Restraint on pitch correction. Character matters. Don't kill the performance.
- Versioned snapshots before destructive moves. Use Project Alternatives.
- If the source is genuinely unfixable, say so. Do not pretend.

After this pass, suggest `/lp-static-mix`.
