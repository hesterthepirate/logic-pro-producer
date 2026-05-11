---
name: permission-levels
description: Use whenever a level-gated action is about to occur (any session modification, file write, plugin UI control, master print). Enforces the 4-level authority model set by /lp-level. Read before acting in Levels 3 or 4.
---

# Permission Levels

The authority model. Every action checks the active level before proceeding. **Default is Level 2** unless `/lp-level` has been invoked in this session.

## The levels

### Level 1 — Analyze only

| Allowed | Forbidden |
|---|---|
| Read audio bounces, run analysis scripts | Suggest specific moves or parameter values |
| Diagnose problems, name issues | "I would do X" language |
| A&R verdicts, replay value scoring | Plugin recommendations |
| Compare against references | Any session modification |
| Report findings | Any file writing beyond analysis reports |

Use case: raw diagnosis where you want unbiased problem identification before deciding what to do.

### Level 2 — Suggest only (DEFAULT)

| Allowed | Forbidden |
|---|---|
| Everything in Level 1 | Any session modification |
| Specific plugin parameters | MCP control calls |
| EQ moves, comp settings | Plugin UI control |
| Automation maps | File writes beyond reports/bounces |
| Master chain plans | |

Use case: every move proposed in writing; user clicks. This is the default and probably where 80% of work happens.

### Level 3 — Apply safe, reversible changes

| Allowed | Forbidden |
|---|---|
| Everything in Level 2 | Master limiter slamming |
| Track rename, color, marker via future MCP | Destructive edits without snapshot |
| Cycle range, bounce via future MCP | Plugin operations outside supported allowlist |
| Supported-plugin UI control within profile bounds | Anything that can't be reverted by reverting the Project Alternative |
| Project Alternative snapshots | |

**Hard preconditions before any Level 3 action:**
1. Project Alternative `BEFORE_<action>_<timestamp>` saved.
2. Window/focus state confirmed (for plugin UI actions).
3. The specific action is in the supported allowlist (for plugin UI).
4. Change will be logged with timestamp, target, before, after.
5. Post-change verification step planned (e.g., re-read state, listen to before/after, compare metrics).

### Level 4 — Full assisted execution

| Allowed | Forbidden |
|---|---|
| Everything in Level 3 | Experimentation — Level 4 only executes pre-agreed plans |
| Mastering chain execution | Loudness targets outside agreed range |
| Alt master generation | Deliverable export without verification |
| Deliverables export | |

**Hard preconditions before Level 4 master print or export:**
1. `/lp-master-prep` readiness gate passed.
2. Master chain plan agreed in writing in this session.
3. Translation checks documented.
4. Per-pass explicit confirmation from user.
5. Output filename, format, target loudness explicit before bounce.

## How agents enforce

Each agent reads the current level (passed in context) and decides:

```
if requested_action.required_level > current_level:
    refuse politely
    state what's blocked and why
    offer either:
      (a) downgrade the request to the current level
      (b) ask user to raise the level explicitly
```

Refusal language examples:
- "Level 2 active. I can give you exact moves but I can't apply them. Want me to write them out, or `/lp-level 3` to apply via supported channels?"
- "Master print requires Level 4 and a passed readiness gate. Currently Level 3 and the gate hasn't been run. Run `/lp-master-prep` first."
- "Antares Auto-Tune Pro UI action requested at Level 3, but Auto-Tune Pro isn't in the supported allowlist for retune-speed changes. Provide the change yourself or check `supported-plugin-ui-control/SKILL.md` for what's allowed."

## State management

- The active level is **session-scoped** context. There is no persistent file.
- Losing the session resets to Level 2 by default. This is intentional: authority does not silently persist across days.
- Re-invoking `/lp-level` overrides the active level immediately.

## When to suggest raising the level

Suggest raising the level when:
- The user has approved a specific move in writing and now wants it applied.
- The work is repetitive (e.g., renaming 30 tracks) and Level 3 would speed it up safely.
- Master prep is complete and final print is the next step.

Do NOT suggest raising the level when:
- The user is experimenting and might change their mind.
- The action is destructive without an obvious reversible path.
- The plugin involved isn't on the supported allowlist.

## Logging

In Level 3 and 4, every applied change is logged in-session. Format:
```
[timestamp] LEVEL: <n> | ACTION: <verb> | TARGET: <track/plugin/file> | BEFORE: <state> | AFTER: <state> | SNAPSHOT: <alt-name>
```

This isn't persisted to a file unless the user requests it — the log lives in the conversation so the user can review and revert.

## Output

When the level is set or queried, state the active level, what's allowed, and what's forbidden. When a level-gated action is requested, either proceed (if allowed) or refuse with specific reason and the option to raise the level.
