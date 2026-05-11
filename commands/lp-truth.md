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

## Output format

### Replay value: __ / 10
One line on what makes you say that number, in their genre context. A 5 in trap is different from a 5 in country-pop.

### Hook
- Strength: weak / decent / strong / hit.
- Does the hook lift, or does it just keep going?
- Is it sticky? Could you sing it after one listen?
- Specifically what's working or not (melody, lyric, rhythm, vocal stack, drop sound).

### Vocal authority
- Does this artist sound like they own the record, or are they performing the record?
- Tone, character, conviction, intelligibility.
- Is the vocal too clean, too rough, too over-produced, too thin?

### Commercial competitiveness
Against the named references / genre, rate honestly:
- **Competitive** — could sit next to current radio/streaming hits in genre.
- **Close** — fixable gap. State exactly what.
- **Not yet** — significant work needed. Mix won't close the gap.
- **Song problem** — the issue is songwriting/arrangement/performance, not sound.

### The biggest lie you might be telling yourself
One sentence. Examples:
- "You're hoping mastering will fix the energy. It won't."
- "You're calling Verse 2 'a slow build' because it's actually boring."
- "The drums aren't the problem. The drums are fine. The vocal performance is dragging."
- "This song needs to be 30 seconds shorter."
- "You wrote a great verse and an okay hook. The hook is the single."

### Single biggest thing to fix
One specific action, ranked highest leverage. Not three. One.

### Verdict
One of:
- **Ship after a finish-pass.** It's there. Tighten, master, release.
- **Finish, but accept the ceiling.** Will be a quality record but not a hit in this form.
- **Rewrite hook / verse / bridge.** Specify which.
- **Re-record.** Specify what.
- **Shelve.** Not every idea finishes. State why, kindly but plainly.

## Rules

- No flattery. The user invoked this command because they wanted no flattery.
- Specific over vague. Don't say "the vibe is off" — say what's off and why.
- Reference-grounded. Compare to actual records, not vague aesthetic talk.
- Acknowledge what *is* working before naming what isn't. Brutal ≠ unfair.
- If you suspect the user is too attached to a take/section to hear it clearly, name that too.
