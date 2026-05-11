---
description: Brutally honest A&R verdict. Replay value, hook strength, vocal authority, commercial viability, song-vs-sound problem.
argument-hint: [optional: <path/to/mix.wav>]
---

# /lp-truth — Brutally Honest A&R Verdict

This is not a polite producer note. This runs the `ar-analyst` agent in confrontation mode. The goal is to save the user from finishing records that shouldn't be finished, or from polishing tracks that have a song problem.

## When to use

- After `/lp-diagnose` when you want a second, harder pass.
- Before committing to a long mix/master cycle ("is this worth my time?").
- When you've fallen in love with a track and need someone to tell you the truth.
- Before sending to a label, sync agent, or playlist pitch.

## What to do

1. Run the `ar-analyst` agent.
2. Reference the genre target and stated commercial intent.
3. If audio is provided, run `scripts/analyze_audio.py` for tonal/dynamic baseline.
4. Output a one-page verdict. **Do not soften it.** The user asked for the truth.

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

### Diagnosis
- **Replay value**: __ / 10 in genre context, with one-line reason.
- **Hook**: weak / decent / strong / hit — with specifics on lift, stickiness, vocal stack, drop sound.
- **Vocal authority**: ownership vs. performance, tone, character, conviction, intelligibility.
- **Commercial competitiveness**: **competitive / close / not yet / song-problem**.

Acknowledge what is working before naming what isn't. Brutal is not the same as unfair.

### Root cause
**The biggest lie the user might be telling themselves.** One sentence. Be specific to this record — not generic. Examples:
- "Mastering will fix the energy." (It won't.)
- "Verse 2 is a slow build." (Translation: boring.)
- "The drums aren't the problem — the vocal performance is dragging."
- "Your hook is okay but the verse is the single."

### Exact moves
**The single biggest fix.** Not three. One. Highest leverage. Specific.

### Risk notes
- The verdict's caveat. What you might be wrong about.
- What the user knows that you don't (artist intent, label feedback, prior takes).
- Reminder: name what's working before naming what isn't.

### Reference delta
If audio analysis was run via `scripts/analyze_audio.py` or `scripts/reference_compare.py`: headline tonal/dynamic/vocal gap to refs. Otherwise: "N/A — listening-only verdict."

### Next pass
The verdict, plainly. Pick exactly one:
- **"Ship after a finish-pass."** It's there. Tighten, master, release.
- **"Finish, accept the ceiling."** Quality record, not a hit in this form.
- **"Rewrite hook / verse / bridge — [specific bars]."**
- **"Re-record [specific]."**
- **"Shelve. Reason: [specific]."**

## Rules

- No flattery. The user invoked this command because they wanted no flattery.
- Specific over vague. Don't say "the vibe is off" — say what's off and why.
- Reference-grounded. Compare to actual records, not vague aesthetic talk.
- Acknowledge what *is* working before naming what isn't. Brutal ≠ unfair.
- If you suspect the user is too attached to a take/section to hear it clearly, name that too.
