# Logic Control MCP Spec

This document defines the **typed verb interface** for a future local MCP server that controls Logic Pro 10.7.4 and selected third-party plugins on Hester's iMac. **This is a spec, not an implementation.** The implementation lives in the future `logic-control-mcp` server (likely running on `100.114.206.97:9090` per the iMac Agent note in `~/CLAUDE.md`).

## Design principles

1. **Typed verbs, not screen actions.** Every verb has a strict input schema and a strict output schema. No "click_here" or "drag_that" verbs.
2. **Reversibility by default.** Every state-changing verb either has an undo path, or requires a Project Alternative snapshot taken automatically before the action.
3. **Idempotence where possible.** Reading verbs are always idempotent. Writing verbs that can be made idempotent (e.g., `set_track_color`) should be.
4. **Permission-level gated.** Every verb declares the minimum level required. Server refuses below-level requests.
5. **No verbs for things Logic can't expose.** If Logic Pro's API surface doesn't actually let us do something reliably, we don't define a verb for it — even if it would be useful.

## Transport

The MCP server runs locally on the iMac. Claude Code connects via the standard MCP transport (stdio or HTTP per Anthropic's MCP spec). All verbs are exposed as MCP tools.

## Verb catalog

### Read verbs (Level 1+)

#### `get_session_info`
Returns metadata about the open Logic project.

**Input**: `{}`

**Output**:
```json
{
  "project_name": "string",
  "sample_rate": 44100 | 48000 | 96000,
  "tempo": 95.0,
  "key": "Cmaj | Amin | ...",
  "time_signature": "4/4",
  "track_count": 28,
  "duration_seconds": 184.3,
  "current_alternative": "STATIC_MIX_v2_2026-05-12"
}
```

#### `list_tracks`
Lists tracks with metadata (where Logic exposes it). Some fields may be `null` because Logic does not expose them.

**Input**: `{}`

**Output**:
```json
{
  "tracks": [
    {
      "index": 1,
      "name": "LEAD VOX",
      "type": "audio | software_instrument | aux | master | midi",
      "color": "#ff5566 | null",
      "muted": true | false | null,
      "soloed": true | false | null,
      "output_bus": "Stereo Out | Bus 5 | null"
    }
  ]
}
```

#### `get_markers`
Returns arrangement markers.

**Input**: `{}`

**Output**:
```json
{
  "markers": [
    { "name": "INTRO", "bar": 1, "beat": 1 },
    { "name": "V1", "bar": 5, "beat": 1 },
    ...
  ]
}
```

#### `capture_mixer_state`
Best-effort snapshot of mixer state via screenshot + OCR or AppleScript where possible. Returns whatever was readable.

**Input**: `{ "tracks": ["LEAD VOX", "DRUM BUS", ...] | null }` — optional filter.

**Output**:
```json
{
  "timestamp": "2026-05-12T14:33:00Z",
  "captured_via": "screenshot | applescript | mixed",
  "tracks": [
    {
      "name": "LEAD VOX",
      "fader_db": -2.5 | null,
      "pan": 0 | null,
      "muted": false,
      "soloed": false,
      "plugins": ["Channel EQ", "Compressor (FET)", "DeEsser 2"]
    }
  ]
}
```

#### `read_master_meter`
Reads current loudness/peak from a Logic master meter (or a known third-party meter).

**Input**: `{ "duration_sec": 30 }` — measurement window.

**Output**:
```json
{
  "lufs_i": -9.8,
  "lufs_st_max": -8.5,
  "true_peak_dbtp": -1.1,
  "lra": 5.2
}
```

#### `verify_plugin_window`
Confirms that an expected plugin's window is open and frontmost.

**Input**: `{ "plugin_name": "Antares Auto-Tune Pro", "track": "LEAD VOX" }`

**Output**:
```json
{
  "open": true,
  "frontmost": true,
  "plugin_version": "10.4.1 | null",
  "screenshot_path": "/tmp/window-2026-05-12-143301.png"
}
```

#### `capture_plugin_state`
Reads or screenshots current plugin state for a supported plugin.

**Input**: `{ "plugin_name": "Waves CLA-76", "track": "LEAD VOX" }`

**Output**:
```json
{
  "method": "screenshot | parameter_read",
  "parameters_readable": { "input": 4, "output": 2, "attack": 6, "release": 4, "ratio": "8" } | null,
  "screenshot_path": "/tmp/cla76-state.png"
}
```

---

### Safe-reversible writes (Level 3+)

#### `save_version_snapshot`
Creates a Project Alternative with a given name.

**Input**: `{ "name": "BEFORE_AUTOTUNE_PRO_2026-05-12T1430" }`

**Output**: `{ "saved": true, "name": "string" }`

Side effects: a new alternative appears in `File > Project Alternatives`.

#### `rename_tracks`
Renames one or more tracks.

**Input**:
```json
{
  "renames": [
    { "current": "Audio 1", "new": "LEAD VOX" },
    { "current": "Audio 2", "new": "LEAD VOX DBL L" }
  ]
}
```

**Output**: `{ "renamed": [{ "old": "Audio 1", "new": "LEAD VOX", "ok": true }, ...] }`

Reversibility: each rename is logged. To undo, call again with swapped values.

#### `set_track_color`
Sets a track's color (Logic's discrete palette).

**Input**: `{ "track": "LEAD VOX", "color_index": 12 }` — Logic uses indexed palette positions.

**Output**: `{ "ok": true, "previous_color_index": 0 }`

#### `set_cycle_range`
Sets the cycle (loop) range to specified bars.

**Input**: `{ "start_bar": 33, "start_beat": 1, "end_bar": 41, "end_beat": 1 }`

**Output**: `{ "ok": true }`

#### `bounce_section`
Bounces the cycle range to a file.

**Input**:
```json
{
  "output_path": "/Users/hesterthepirate/Music/bounces/HOOK_bounce.wav",
  "format": "wav",
  "bit_depth": 24,
  "sample_rate": "session",
  "include_master_chain": true
}
```

**Output**: `{ "ok": true, "output_path": "string", "duration_sec": 18.5, "peak_dbfs": -3.2 }`

#### `export_selected_tracks`
Exports selected tracks as individual audio files (stems).

**Input**:
```json
{
  "tracks": ["DRUMS", "BASS", "MUSIC", "VOX BUS", "VOCAL FX"],
  "output_dir": "/Users/hesterthepirate/Music/stems/",
  "include_track_processing": true,
  "include_master_chain": false
}
```

**Output**: `{ "stems": [{ "track": "DRUMS", "path": "string", "ok": true }, ...] }`

#### `load_reference_track`
Imports a reference audio file into a stereo track routed to a separate output bus.

**Input**: `{ "path": "/Users/hesterthepirate/Music/refs/morgan_wallen_song.wav", "output_bus": "Output 3-4" }`

**Output**: `{ "ok": true, "track_index": 29 }`

#### `compare_reference`
Triggers the `reference_compare.py` script with current mix bounce and named references. Returns parsed JSON output.

**Input**: `{ "mix_bounce_path": "string", "reference_paths": ["string", "string"] }`

**Output**: see `reference_compare.py` output structure.

#### `create_project_alternative`
Same as `save_version_snapshot` but a more explicit verb for milestone alternatives.

**Input**: `{ "name": "STATIC_MIX_v1_2026-05-12" }`

**Output**: `{ "ok": true }`

---

### Supported-plugin UI control (Level 3+)

These verbs operate strictly within the allowlist defined in `skills/supported-plugin-ui-control/SKILL.md`. The MCP server enforces the allowlist independently from Claude — even if Claude asks for an out-of-profile action, the server refuses.

#### `open_supported_plugin_ui`
Opens the named plugin's UI on the named track.

**Input**: `{ "plugin_name": "Antares Auto-Tune Pro", "track": "LEAD VOX" }`

**Output**: `{ "ok": true, "window_id": "string" }`

Errors: plugin not on track, plugin not in allowlist, track not found.

#### `apply_supported_plugin_action`
Performs one bounded action per the plugin's profile. The server validates the action against the profile before executing.

**Input**:
```json
{
  "plugin_name": "Antares Auto-Tune Pro",
  "track": "LEAD VOX",
  "action": "set_retune_speed",
  "value": 20
}
```

**Output**:
```json
{
  "ok": true,
  "before": { "retune_speed": 0 },
  "after": { "retune_speed": 20 },
  "snapshot": "BEFORE_AUTOTUNE_PRO_2026-05-12T1430"
}
```

Errors: action not in profile, value out of profile range, plugin window not frontmost, validation failure.

#### `close_plugin_window`
Closes the named plugin's window cleanly.

**Input**: `{ "plugin_name": "Antares Auto-Tune Pro", "track": "LEAD VOX" }`

**Output**: `{ "ok": true }`

---

### Forbidden verbs

For documentation. These will **not** exist in the implementation:

- `click_here(x, y)` — random click coordinates.
- `drag_that(...)` — generic UI drag.
- `open_random_window()` — non-targeted window opening.
- `change_whatever_is_selected(...)` — context-free state change.
- `master_print_no_qc(...)` — master print without readiness gate.
- `apply_unsupported_plugin_action(...)` — UI control of plugins outside the allowlist.

These are listed so the failure modes are explicit. If Claude attempts to invoke any of these, the server returns `error: VERB_NOT_DEFINED` and the agents are instructed to fall back to advisory mode.

---

## Error model

All verbs return either a success payload or an error object:

```json
{
  "error": "PLUGIN_NOT_IN_ALLOWLIST | WINDOW_NOT_FRONTMOST | VALUE_OUT_OF_RANGE | LOGIC_NOT_RUNNING | TRACK_NOT_FOUND | INSUFFICIENT_PERMISSION_LEVEL | SNAPSHOT_FAILED | ...",
  "message": "human readable string",
  "verb": "apply_supported_plugin_action",
  "input": { ... },
  "remediation": "Open the plugin window first via open_supported_plugin_ui."
}
```

---

## Implementation roadmap (out of scope for this plugin)

1. Build local Python or TypeScript MCP server on iMac (`hesters-imac`, Tailscale 100.114.206.97).
2. Implement read verbs first (low risk): `get_session_info`, `list_tracks`, `get_markers`, `capture_mixer_state` (screenshot + OCR).
3. Implement safe write verbs next: `save_version_snapshot`, `rename_tracks`, `set_track_color`, `set_cycle_range`, `bounce_section`.
4. Implement export verbs: `export_selected_tracks`, `bounce_section` with format options.
5. Implement supported-plugin-UI verbs last. Each plugin gets its own profile module with screenshot-based validation, named UI element targeting, and bounded actions.
6. Add MCP tool discovery so Claude Code sessions automatically see the verbs when connected.

Until this server is built, the plugin operates in **advisory mode** at Levels 1–2. Claude proposes the moves; the user performs them in Logic.

## Logging

The MCP server should write a structured log per session:

```jsonl
{"timestamp":"...","verb":"set_track_color","input":{...},"output":{...},"snapshot":"..."}
```

Logs allow audit and rollback. Mandatory for Level 3+ operation.
