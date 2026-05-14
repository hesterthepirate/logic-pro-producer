# logic-pro-producer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-d97757)](https://docs.claude.com/en/docs/claude-code)
[![Platform: macOS](https://img.shields.io/badge/platform-macOS-lightgrey)](https://www.apple.com/macos)
[![Logic Pro](https://img.shields.io/badge/Logic_Pro-10.7.4-black?logo=apple)](https://www.apple.com/logic-pro/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Status: Active](https://img.shields.io/badge/status-active-success)](#)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#)

A Claude Code plugin that turns Claude into a disciplined producer, mix engineer, mastering QC, and brutally honest A&R for records made in Logic Pro 10.7.4.

This is not a button-pressing automation tool. It is a **judgment layer**. The value is in hearing the problem, diagnosing it, comparing against real references, recommending exact moves, and telling the truth when the song or the recording is the issue.

## What this is

- **v1 (now):** knowledge + audio analysis + reference comparison + exact mix/master/production recommendations. You execute the moves in Logic.
- **Scaffold (next):** strict typed MCP interface for a future local iMac agent that performs safe, reversible Logic operations.
- **Supported-plugin layer (planned):** controlled UI interaction for a small shortlist of Waves and Antares plugins, with window/focus validation, state capture, and reversible workflow. Not generic plugin control.

## What this is not

- Not universal DAW automation. Logic's scripting surface is too small for that to be reliable.
- Not blind computer-use clicking. Destructive mix/master moves never run on a screenshot guess.
- Not an "AI mixing preset" generator. It will refuse to master a bad mix and refuse to mix a bad arrangement.

## Architecture — three products in one repo

The repo is **deliberately split into three layers**. They must not blur.

1. **Judgment layer (markdown is the product).** Skills, agents, commands. This is what the plugin actually is.
2. **Analysis layer (Python is support infrastructure).** `scripts/` runs offline on bounces. It's evidence for the judgment layer, not a substitute.
3. **Control layer (a spec boundary, not a capability).** `mcp/logic_control_spec.md` defines typed verbs for a future local MCP server. **It is not implemented.** The plugin will not pretend to "run Logic" until that server exists.

| Layer | Status | What it does |
|---|---|---|
| Judgment & knowledge (skills, agents, commands) | shipping | Producer/editor/mix/master/A&R personas, genre targets, source-first philosophy |
| Audio analysis (scripts) | shipping | LUFS, true peak, tonal tilt, dynamic range, reference comparison |
| MCP control plane (`mcp/logic_control_spec.md`) | spec only | Typed verbs for future local Logic control |
| Supported plugin UI control (`skills/supported-plugin-ui-control/`) | spec only, **quarantined** | Allowlist-only profiles for specific Waves/Antares plugins. Not generic plugin control. |
| Logic AppleScript inspection | minor helper | Reads only what Logic actually exposes |

### Supported-plugin UI control is quarantined

This is explicit and non-negotiable: the supported-plugin UI control layer is **its own quarantined product** with its own allowlist, validation logic, and failure modes. Read it in `skills/supported-plugin-ui-control/SKILL.md`. The plugin can advise on any plugin chain, but it can **only directly interact with these whitelisted plugin UIs under controlled conditions**:

- Waves Tune Real-Time
- Waves Vocal Rider
- Waves R-Vox
- Waves CLA-76
- Waves SSL EV2
- Antares Auto-Tune Pro

Anything outside this list is advisory only. The MCP server (when built) enforces the allowlist independently of Claude — even if Claude asks for an out-of-profile action, the server refuses.

## Standard output structure

Every `/lp-*` command produces a response using these six section headings, in order, named exactly as shown. This is operational consistency — without it, output quality drifts across commands.

| Section | What goes here |
|---|---|
| **Diagnosis** | What was observed. Specific, evidence-grounded. Bar/beat or timecode where possible. |
| **Root cause** | Which layer the issue lives in — **songwriting / arrangement / performance / recording / mix / master**. Not "the vibe is off." |
| **Exact moves** | The specific actions to take. Plugin, parameter, value, target track, location. Ranked by leverage. |
| **Risk notes** | What could go wrong. What to listen for. Reversibility path. What NOT to do. |
| **Reference delta** | Where the work currently sits against named commercial references. Tonal/dynamic/stereo deltas at matched loudness. "N/A" if references are not in scope for this pass. |
| **Next pass** | One sentence. The next `/lp-*` command, a halt with reason, or a hand-off to the user. |

Some commands map more naturally to this structure than others (`/lp-reference` essentially IS the reference delta; `/lp-level` is operational rather than diagnostic). Every command's file specifies how its content fills each section.

## The 7-pass workflow

1. `/lp-diagnose` — song diagnosis (arrangement, energy, hook, vocal, A&R verdict)
2. `/lp-edit-plan` — edit + comp + source-cleanup plan
3. `/lp-static-mix` — gain stage, balance, EQ, compression, bus routing
4. `/lp-automation` — rides, throws, lift, energy shaping
5. `/lp-reference` — compare against 2–3 commercial references
6. `/lp-master-prep` — translation, loudness, true peak, master chain check
7. `/lp-export` — streaming master, instrumental, acapella, TV track, stems

Helpers: `/lp-level <1|2|3|4>` sets authority. `/lp-truth` runs the brutally honest A&R pass.

## Permission levels

| Level | Authority |
|---|---|
| 1 | Analyze only. No changes recommended, only diagnosis. |
| 2 | Suggest only. Concrete moves listed, you decide. |
| 3 | Apply safe, reversible changes (via supported plugin layer or future MCP). Snapshot before any change. |
| 4 | Full assisted execution including master prep and export. |

Default is Level 2. Level 3+ requires explicit `/lp-level` set and respects the supported-plugin allowlist.

## Loudness targets (defaults)

These are **production targets** for modern commercially competitive material — not platform normalization targets.

- Main streaming/competitive master: **−10 LUFS-I, ceiling −1.0 dBTP**
- Safer/dynamic alt master: **−12 LUFS-I, ceiling −1.0 dBTP**
- Loud reference/preview: **−8.5 to −9 LUFS-I, ceiling −1.0 dBTP**

Country-pop crossover, lo-fi, and dynamic ballads override these downward when references demand. See `skills/mix-engineering/genre-targets.md`.

## Default genre profiles

Each is its own profile, not a blend:
1. Modern hip-hop / trap
2. Drake-style R&B
3. Dark R&B
4. Glossy pop
5. Lo-fi / bedroom
6. Country fling / country-pop crossover

## Honest limitations

- Logic Pro 10.7.4 has weak external automation hooks. AppleScript exposes very little of the mixer.
- Third-party plugin UI control is fragile per plugin and per version. The supported list is small on purpose.
- Reference comparison depends on you providing references at comparable loudness. The scripts loudness-match before analyzing, but trash references give trash output.
- Audio analysis sees what the bounce contains. It does not hear performance or songwriting. That is the A&R agent's job, and it depends on your honesty in describing intent.

## Install

This is a local Claude Code plugin. To use it:

```sh
# Option A: clone into your plugins directory
git clone https://github.com/hesterthepirate/logic-pro-producer ~/.claude/plugins/logic-pro-producer

# Option B: symlink from a working checkout
ln -s ~/Documents/GitHub/logic-pro-producer ~/.claude/plugins/logic-pro-producer
```

Then in any Claude Code session:

```
/lp-level 2
/lp-diagnose
```

## Python tooling

The analysis scripts need:

```sh
python3 -m venv .venv && source .venv/bin/activate
pip install numpy scipy librosa pyloudnorm soundfile matplotlib
```

## License

MIT.
