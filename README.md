# logic-pro-producer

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

## Architecture

| Layer | Status | What it does |
|---|---|---|
| Judgment & knowledge (skills, agents) | shipping | Producer/editor/mix/master/A&R personas, genre targets, source-first philosophy |
| Audio analysis (scripts) | shipping | LUFS, true peak, tonal tilt, dynamic range, reference comparison |
| MCP control plane (`mcp/logic_control_spec.md`) | spec only | Typed verbs for future local Logic control |
| Supported plugin UI control | spec only | Profiles for Waves Tune RT, Vocal Rider, R-Vox, CLA-76, SSL EV2, Antares Auto-Tune Pro |
| Logic AppleScript inspection | minor helper | Reads only what Logic actually exposes |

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
