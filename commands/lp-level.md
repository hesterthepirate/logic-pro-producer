---
description: Set the producer's authority level (1=analyze, 2=suggest, 3=safe-reversible, 4=full execution).
argument-hint: <1|2|3|4>
---

# /lp-level — Set Authority Level

Sets the operating authority for the rest of the session. Every agent and command respects this.

## Levels

### Level 1 — Analyze only
Claude listens, scans the session, identifies issues, names problems. **Does not propose specific moves.** Use when you want raw diagnosis without bias.

Allowed: diagnosis reports, A/B observations, A&R verdicts, problem identification.
Forbidden: "I would do X" suggestions, plugin recommendations, parameter values.

### Level 2 — Suggest only (DEFAULT)
Claude analyzes and **proposes exact moves** but executes nothing. You decide and click.

Allowed: everything in Level 1 plus specific plugin parameters, EQ moves, automation rides, master chain.
Forbidden: any action that touches the session (no MCP calls, no UI control, no file modifications beyond reports/bounces).

### Level 3 — Apply safe, reversible changes
Claude can execute changes through the **supported channels** (future MCP verbs + supported plugin UI control profiles). Every change requires:
- Project Alternative snapshot saved before the change.
- Change logged with timestamp, target, before/after.
- Window/focus validation before any plugin UI interaction.
- Post-change verification.

Allowed: track rename, color, marker creation, cycle range, bounce, supported plugin parameter changes within profile bounds.
Forbidden: master limiter slamming, destructive edits without snapshot, plugin operations outside the supported allowlist, anything that can't be undone by reverting the Project Alternative.

### Level 4 — Full assisted execution
Level 3 plus mastering, alt master generation, deliverables export. Requires:
- All prior levels' safeguards.
- Explicit per-pass confirmation from user before running the chain.
- Master chain limited to the validated chain from `/lp-master-prep`.
- No experimentation in this mode — Level 4 only executes a plan that's already been agreed on.

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

This is an operational command rather than a diagnostic one — some sections are short or marked N/A.

### Diagnosis
The new active level (post-change). What's now allowed and what's now forbidden, drawn from the level's spec above.

### Root cause
The change is user-initiated. Restate the user's stated intent for the session log ("user requested Level 3 to apply track renames and color coding via supported channels"). If no reason stated, mark "user-set; no rationale captured."

### Exact moves
The specific actions Claude will now perform without further escalation at this level, plus the specific actions that still require explicit confirmation (Level 4 master print, any out-of-allowlist plugin action, etc.).

### Risk notes
- Level 3+ requires Project Alternative snapshot, change logs, and window/focus validation before any UI control action.
- Level 4 only executes pre-agreed plans — no experimentation in this mode.
- The level defaults to **2** on session restart — authority does not silently persist across days.
- Raising the level does not retroactively authorize past actions in the session.

### Reference delta
**N/A.** Not applicable to this command.

### Next pass
"Continue with [next most-likely command for the user's current pass position]." Or: "Awaiting next instruction."

## State

The active level is implicit context for this session. There is no persistent file — losing the session resets to Level 2 by default. This is intentional: authority should not silently persist across days.
