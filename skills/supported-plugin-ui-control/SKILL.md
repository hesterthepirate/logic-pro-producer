---
name: supported-plugin-ui-control
description: Use only for the explicit allowlist of supported Waves and Antares plugins where direct parameter APIs are unavailable but human-style UI operation is acceptable. Defines safe operations per plugin, validation steps, failure modes. Not generic plugin control.
---

# Supported Plugin UI Control

A tightly scoped execution layer for selected third-party plugins where Logic does not expose programmatic parameter control. **This is not universal plugin control.** Every supported plugin has an explicit profile of allowed actions, validation gates, and failure modes.

## This skill is quarantined

This skill exists separately from `logic-pro-operations` on purpose. Plugin UI control logic must never bleed into general Logic operations. The honest framing this plugin always uses:

> "I can advise on any plugin chain or signal-flow choice. I can **only directly interact** with these whitelisted plugin UIs, and only under controlled conditions."

If a request involves a plugin not in the allowlist, the plugin remains **advisory only**. No UI interaction. No screenshot-guessing. No "the slider is probably about here." Refuse the action, recommend the parameter changes in writing, and leave execution to the user.

## Why this exists

Some processors are routinely used in modern records (Waves Tune Real-Time, Antares Auto-Tune Pro, Waves Vocal Rider, CLA-76, R-Vox, SSL EV2) but cannot be controlled via Logic's automation or any AppleScript surface. For records that depend on these tools, the only path to assisted execution is **driving the plugin's visible UI like a careful human operator** — but only for known controls, under strict safeguards.

## Hard rules

1. **Allowlist only.** Only plugins in the supported list below can be UI-controlled. Anything else is advisory only.
2. **Window state validation.** Before any UI action, confirm the expected plugin window is the focused window. If not, refuse and report.
3. **Per-plugin profiles.** Every supported plugin has a profile defining which controls are valid targets and what value ranges are permitted. Out-of-profile actions are refused.
4. **Snapshot before action.** Save a Project Alternative before any UI control action (Level 3+ preconditions, see `permission-levels/SKILL.md`).
5. **State capture before and after.** Where possible, screenshot or read the plugin's current state, perform the action, then verify the post-action state.
6. **No random mouse logic.** Movement targets named UI elements only. No "scan the screen for a slider" behavior.
7. **One control at a time.** No batch UI sequences that can't be individually verified.
8. **Reversibility path.** Every action must have an undo route: either Logic's undo, a Project Alternative revert, or a known opposite UI action.

## Plugin allowlist (initial shortlist)

For each plugin, the profile defines:
- **Worth controlling**: parameters where UI control adds value.
- **Safe operations**: bounded actions with low risk of harm.
- **Advisory only**: parameters Claude can recommend but should not touch via UI.
- **State validation**: how to confirm the plugin is in the expected state before action.
- **Failure modes**: known ways the action can go wrong, and detection.

---

### 1. Waves Tune Real-Time

**Use case**: real-time pitch correction with tonal flexibility. Often used as a lighter alternative to Auto-Tune.

**Worth controlling**:
- Key / Scale selector.
- Correction Speed (slider, 0–500 ms).
- Note Transition (slider, 0–500 ms).
- Bypass.

**Safe operations**:
- Set key/scale by name (drop-down selection).
- Set Correction Speed within range 5–50 ms (typical performance use) or 0 ms (Auto-Tune-style hard tune).
- Set Note Transition within 5–50 ms.
- Bypass toggle.

**Advisory only**:
- Formant shift (can artifact heavily — leave for user).
- Note Vibrato amount.
- Range / Detect sensitivity.

**State validation**:
- Plugin window title matches "Waves Tune Real-Time" (or per-version naming).
- Plugin is on a vocal track (track type = audio, name conventions match `LEAD VOX*`).
- Project Alternative `BEFORE_TUNE_RT_<timestamp>` saved.

**Failure modes**:
- Plugin GUI not open: refuse, ask user to open.
- Plugin version mismatch (UI elements moved between versions): refuse, escalate.
- Track selection changed during action: re-validate before continuing.
- Plugin in a state where parameter is greyed out: skip and report.

---

### 2. Waves Vocal Rider

**Use case**: automated vocal level riding. Reduces manual fader-ride work.

**Worth controlling**:
- Target slider (target output level).
- Range slider (how much it can move).
- Sensitivity.
- Bypass.

**Safe operations**:
- Set Target within −10 to 0 dB range.
- Set Range within 6–12 dB.
- Set Sensitivity within sensible bounds.
- Bypass toggle.

**Advisory only**:
- Music input routing (configuration, not adjustment).
- Side-chain attack/release fine-tuning.

**State validation**:
- Vocal Rider GUI open.
- Plugin on a vocal track or vocal bus.
- Music sidechain input routing verified (or accept current).

**Failure modes**:
- Music sidechain not connected: warn user, refuse adjustment.
- Output Target set destructively (e.g., +6 dB → could clip downstream): clamp to safe range.

---

### 3. Waves R-Vox

**Use case**: simple, fast, transparent vocal compressor. Single-knob simplicity.

**Worth controlling**:
- Compression amount (single primary slider).
- Output / Make-up.
- Bypass.

**Safe operations**:
- Adjust compression amount within 0–50% range (mild to aggressive).
- Set output to match input perceived level.
- Bypass toggle.

**Advisory only**:
- N/A — R-Vox is intentionally simple.

**State validation**:
- R-Vox window open.
- On a vocal track.

**Failure modes**:
- Driven too hard: produces audible pumping. Verify GR meter post-change.

---

### 4. Waves CLA-76

**Use case**: 1176-style FET compression. Aggressive vocal grab, snare punch.

**Worth controlling**:
- Input (drives compression amount).
- Output.
- Attack (1–7).
- Release (1–7).
- Ratio (4, 8, 12, 20, ALL).
- Bypass.

**Safe operations**:
- Adjust Input within bounds that don't crush more than 6 dB GR.
- Adjust Output to match.
- Set Attack 5–7 (medium-fast) typical for vocals; faster for snares.
- Set Release 5–7 typical.
- Ratio: 4 or 8 for vocals, never ALL on vocals (destructive).

**Advisory only**:
- ALL-buttons mode (Brit mode) — let the user choose if they want it; don't apply via UI.
- Analog model variants (Blackface vs Bluestripe) — let user pick.

**State validation**:
- CLA-76 window open.
- On expected source track.
- GR meter reading available.

**Failure modes**:
- GR meter clipping (more than 6 dB consistently): pull Input, re-verify.
- "ALL" mode accidentally engaged: detect via UI state, refuse to leave it on without explicit user confirmation.

---

### 5. Waves SSL EV2 (or SSL-style channel strip)

**Use case**: classic SSL channel strip for tone shaping, dynamics, EQ.

**Worth controlling**:
- HPF frequency.
- 4-band EQ frequencies and gains (HF, HMF, LMF, LF).
- Compressor threshold, ratio, attack, release.
- Gate threshold (advisory — gating mistakes are destructive).
- Bypass section toggles.

**Safe operations**:
- HPF set within 30–250 Hz.
- EQ gains within ±6 dB (typical surgical/musical range).
- Compressor threshold to produce 2–5 dB GR (verify GR meter post-change).
- Ratio 2:1 to 4:1 (transparent ranges).

**Advisory only**:
- Gate (threshold mistakes can kill performance; let user set).
- Extreme EQ moves (>6 dB cut or boost).
- Bus compressor section if used as a master tool.

**State validation**:
- SSL EV2 window open.
- Correct channel strip section visible (some versions have collapsible sections).

**Failure modes**:
- Drive section pushed too hard: detect and back off.
- Stereo linking accidentally toggled: re-verify post-change.

---

### 6. Antares Auto-Tune Pro

**Use case**: industry-standard pitch correction. The T-Pain / hard-tune effect and transparent correction both live here.

**Worth controlling**:
- Key / Scale.
- Retune Speed (0 for hard-tune, 20–40ms for transparent).
- Humanize.
- Flex-Tune amount.
- Bypass.

**Safe operations**:
- Set Key/Scale by name.
- Set Retune Speed within 0–60 ms.
- Set Humanize within 0–50%.
- Set Flex-Tune within 0–50%.
- Bypass toggle.

**Advisory only**:
- Throat modeling, formant correction (artifacts heavily, leave for user).
- Vibrato (Auto-Vibrato — different aesthetic call per track).
- Graphical edit mode (graph-based per-note correction) — this is too complex and creative to be a UI-controlled action. Always advisory.

**State validation**:
- Auto-Tune Pro window open in Auto Mode (not Graph Mode — UI control of Graph Mode is forbidden).
- On a vocal track.

**Failure modes**:
- User has the plugin in Graph Mode: refuse, escalate.
- Retune Speed at 0 unexpectedly (creates hard-tune sound): confirm with user if not requested.
- Throat mod / formant accidentally engaged from a previous session preset: detect, optionally bypass.

---

## Operational protocol for any supported plugin UI action

Sequence for every UI-controlled action (Level 3+):

1. **Pre-check**: confirm level ≥ 3, confirm plugin is in allowlist.
2. **Snapshot**: save Project Alternative `BEFORE_<plugin>_<action>_<timestamp>`.
3. **Locate plugin window**: confirm it's open and frontmost.
4. **Validate state**: read or screenshot current state, confirm it matches expected starting state.
5. **Bounded action**: perform the single specified action within the parameter's safe range per profile.
6. **Verify**: read or screenshot post-action state, confirm it matches expected outcome.
7. **Log**: record the action per Level 3+ logging protocol.
8. **Listen**: if audio playback is requested, suggest the user listens to the result before continuing.

If any step fails: stop, do not proceed, report the failure.

## Implementation note

The plugin scaffolds for this UI control are part of the future MCP control plane (`mcp/logic_control_spec.md`). The relevant MCP verbs are:

- `open_supported_plugin_ui` — opens the plugin window for the named track.
- `verify_plugin_window` — confirms the window is open and matches expected version.
- `capture_plugin_state` — reads parameters where readable, or screenshots when not.
- `apply_supported_plugin_action` — performs one bounded action.
- `close_plugin_window` — closes the plugin UI.

Until the MCP control plane is built, this skill is **specification-only**. In current sessions, Claude advises on which plugin to use and how, and the user operates the plugin manually.

## Output

When invoked, identify whether the requested plugin and action are in the allowlist and within profile. If yes, walk through the operational protocol. If no, refuse and explain why — either escalate to user (manual) or suggest an alternative plugin in the allowlist.
