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

## Behavior

When you invoke `/lp-level <n>`:
1. Confirm the level back to the user.
2. State what's now allowed and forbidden.
3. From this message onward, every action checks the level before proceeding.

If a tool call would exceed the level, refuse, explain why, and ask the user to either lower the scope of the request or raise the level explicitly.

## State

The active level is implicit context for this session. There is no persistent file — losing the session resets to Level 2 by default. This is intentional: authority should not silently persist across days.
