---
name: logic-pro-operations
description: Use when a Logic Pro 10.7.4 operation needs to be performed or described. Covers session organization, comping, Flex Time/Pitch, channel strip, sends/buses, automation modes, bouncing/exporting, and the stock plugin reference (ChannelEQ, Compressor, ChromaVerb, etc.). Logic-specific mechanics — not generic DAW advice.
---

# Logic Pro 10.7.4 Operations

Concrete mechanics for getting things done in Logic Pro 10.7.4. Use this skill when a workflow needs Logic-specific guidance rather than generic mixing theory.

## Key commands worth memorizing

| Action | Shortcut |
|---|---|
| Play / stop | Space |
| Cycle on/off | C |
| Set cycle range to selected region(s) | U (then drag locators) |
| Save Project Alternative | `File > Project Alternatives > New Alternative…` |
| Bounce | Cmd+B |
| Bounce in place (selected regions/tracks) | Ctrl+B |
| Strip silence | Ctrl+X (on selected region) |
| Flex on/off | Cmd+F (track-level flex display) |
| Create new aux | option+drag a send / `New Track > Auxiliary` |
| Toggle automation view | A |
| Cycle automation mode (Read / Touch / Latch / Write) | per-track in automation header |
| Insert next plugin | shift-click insert slot |
| Bypass plugin | option-click insert slot |
| Open all plugin windows on selected channel | Ctrl+click channel strip |
| Solo defeat (bus / aux) | option-click solo button |
| Marker create at playhead | `;` (semicolon) |
| Cycle to next marker | shift+: / shift+; |

## Session organization

### Project Alternatives = your versioning system

Logic's Project Alternatives are non-destructive snapshots. They share audio files but have independent edits, mixing, and automation. Use them as the version control system.

Naming convention:
- `RAW_<date>` — first import, untouched.
- `EDITED_<date>` — after comping, tuning, source cleanup.
- `STATIC_MIX_v1_<date>`, `..._v2`, ... — mix snapshots.
- `MIX_AUTO_v1_<date>` — after automation pass.
- `MASTERED_<date>` — final.

Create one before any pass that could be destructive.

### Track Stacks

Use **Summing Stacks** (not Folder Stacks) for mixing groups. Each summing stack creates an aux bus you can process. Convert via right-click on selected tracks → `Create Track Stack` → choose Summing.

Typical structure:
- VOX (Lead, Doubles, Harmonies, Ad-libs as sub-stacks if needed)
- DRUMS (Kick, Snare, Hats, Perc, Room mics)
- BASS (Sub, Bass)
- MUSIC (Synths, Keys, Guitar)
- FX RETURNS (Plate, Hall, Slap, Drum Room — these are auxes receiving sends)

### Markers

Markers are arrangement labels. Create with `;` at playhead. Open the Marker List (`Track > Open Marker List`) and rename: INTRO, V1, PRE, HOOK, V2, BRIDGE, HOOK2, OUTRO. Use them for cycle range presets and for navigation.

### Colors

Use color to make the Arrange window readable at a glance. Suggested palette:
- Vocals: warm reds/oranges
- Drums: dark blues/blacks
- Bass: deep purples
- Music (synths/guitars): cool blues/greens
- FX sends: bright yellows / pinks

## Comping (Take Folders)

When recording multiple takes into the same track, Logic creates a **Take Folder**. To comp:

1. Click the take folder to expand.
2. Drag-select the best phrase from each take.
3. Logic auto-routes the selection into a comp.
4. Toggle through stored comps via the take folder header.
5. When done, `Take Folder > Flatten and Merge` to commit, or leave for non-destructive editing.

Crossfades at junctions: select adjacent regions → `F` (or `Edit > Crossfade`). Default 8–20ms equal-power.

## Flex Time and Flex Pitch

### Flex Time

Enable per track via the Flex button (track header). Modes:
- **Monophonic** — for solo vocal, bass, mono instrument.
- **Polyphonic** — for chord instruments, piano, guitar chords.
- **Rhythmic** — drums, percussion (preserves transients).
- **Slicing** — drum loops, where you want hard slice transients.
- **Tempophone** — extreme stretching, character artifact.
- **Speed (FX)** — pitched stretching for FX use.

Workflow: enable Flex, click a transient marker, drag to new position. For surgical work, zoom in and use Flex markers on the waveform.

### Flex Pitch

Built-in pitch correction. Per-note adjustment. Enable on monophonic vocal/bass/instrument tracks. Workflow:

1. Track → Flex → Flex Pitch.
2. Logic analyzes notes; each note becomes editable.
3. For transparent correction: select notes → set fine pitch to 0 (snaps to scale) but leave gain/vibrato alone. Restraint default.
4. For character preservation: leave slides, scoops, bends. Don't snap them.

For aggressive Auto-Tune-style effect, route to Antares Auto-Tune Pro or Waves Tune Real-Time instead — Flex Pitch isn't the right tool for that sound.

## Channel strip layout

Logic's channel strip slots (top to bottom):
1. **Input** — instrument or audio input
2. **MIDI FX** (instrument tracks only)
3. **EQ slot** (small Channel EQ thumbnail)
4. **Audio FX inserts** (15 slots)
5. **Sends** (up to 12 send slots)
6. **Output / bus assignment**
7. **Fader, pan, automation, gain reduction meter**

Stock plugin reference below.

## Stock plugin reference

### Channel EQ

Logic's go-to EQ. 8 bands (HPF, low shelf, low-mid bell, mid bell, high-mid bell, high shelf, LPF, and an analyzer-only band). Linear-phase mode available for mastering. Good for general work; for character EQ use a third-party (Pultec, SSL, API style).

Tips:
- Engage analyzer (Analyzer button) for surgical work — find resonances by ear *first*, confirm with analyzer second.
- Always HPF before doing anything else on non-bass tracks.
- "Air" shelf: high shelf at 10–14 kHz, +1 to +3 dB. Subtle.

### Compressor

Six emulations under one UI:
- **Platinum (default)** — clean VCA. Drum bus, mix bus, anywhere transparent.
- **VCA** — slightly harder, more grab.
- **FET** — fast, aggressive, color. Vocals (Drake-style intimacy + grab), snares.
- **Opto** — slow, musical, level rider. Vocal level smoothing, bass.
- **Vintage VCA** — SSL-style glue. Drum bus, mix bus glue.
- **Vintage FET** — 1176-style. Aggressive vocal grab.
- **Vintage Opto** — LA-2A-style. Slow vocal smoothing.

Tips:
- Auto-release on for vocal opto stages. Manual for transparent control.
- For lead vocal: stage opto (2–3 dB GR, level smoothing) → FET (1–2 dB GR, grab).

### Multipressor

3- or 4-band compressor. Use for surgical de-essing (band 4 only on sibilance frequencies) or for taming a problem range on a bus. Don't multipress the master bus by default — usually it does more harm than good.

### DeEsser 2

Logic's stock de-esser. Set Detector freq to the sibilance band (5–8 kHz typical), Suppressor freq the same, mode = split (transparent) or wideband (more aggressive). Aim for 2–4 dB GR on offending syllables.

### ChromaVerb

Logic's flagship reverb. Many algorithms — Bloomy, Synth Hall, Smooth, Vocal Hall, Plate, Vocal Plate, Room, Chamber, Spaces.

Tips:
- **Vocal Plate** (or Plate) for hook lift and short verbs on vocal.
- **Vocal Hall** for vibe / long tail.
- **Room** for drum room ambience (or use Drum Room algorithm).
- Always set **Predelay** — 30–60ms for vocal lets the dry signal speak before the verb blooms.
- Adjust **Damping** — higher damping = darker tail, more controlled.
- High-pass the input (Logic's reverb has built-in HPF) to keep mud out of the tail.

### Space Designer

Convolution reverb. Best when you have a specific IR you want (real room or hardware). Lower CPU than ChromaVerb in many cases. Use for realistic spaces.

### Tape Delay

Stock delay with tape character. 1/4 and 1/8 dotted are common vocal slap settings. Feedback at ~30%, tape head wear adds subtle saturation. Pan options if needed.

### Stereo Delay

Cleaner delay than Tape Delay. Independent L/R times for ping-pong. Use for cleaner ambient delays.

### Limiter / Adaptive Limiter

Logic's stock limiter. **Adaptive Limiter** has better transient preservation. For mastering:
- Lookahead engaged.
- Output ceiling −1.0 dBTP.
- Gain to taste, target LUFS-I from `/lp-master-prep`.
- Watch GR meter — if pulling more than ~3 dB on peaks, your mix is too hot.

### Loudness Meter

Logic's stock LUFS / dBTP meter. Insert on the master output. Use during mastering to hit targets. Note: for precise compliance work, third-party meters (Youlean, iZotope Insight) are more authoritative — but Logic's meter is fine for in-session work.

## Bouncing

### Bounce (Cmd+B)

Bounces the master output in real-time or offline. Settings:
- **Destination** — file format (WAV, AIFF), bit depth (24 typical), sample rate (match session).
- **Range** — usually "Start/End" with cycle off; for stems use cycle range.
- **Mode** — Offline (faster) unless you have hardware in the chain that needs real-time.
- **Normalize** — usually OFF for mastering work (you've already set levels). ON is for quick rough bounces.
- **Add to Project** — optional.

### Bounce in Place (Ctrl+B)

Bounces selected regions to new audio tracks, optionally including inserts, sends, and bus processing. Useful for:
- Printing a vocal chain to free CPU.
- Creating stems by soloing groups and bouncing in place.
- Committing automation rides to audio.

For stem exports (Pass 7), use `File > Export > All Tracks as Audio Files` or solo + bounce in place per group.

### Loudness-target bouncing

After master chain is in place, monitor the Loudness Meter during bounce. If you're targeting −10 LUFS-I:
1. Set limiter gain so the master sits at −10 LUFS-I over the entire song.
2. Bounce full song, confirm in the bounced file (re-open in Logic or use `scripts/lufs_check.py`).
3. If off by >0.3 dB, re-bounce.

## What AppleScript can and cannot do in Logic 10.7.4

**Can (limited):**
- Open / close project.
- Trigger keyboard shortcuts via System Events.
- Read clipboard / write clipboard.
- Bounce via menu navigation (slow and brittle).

**Cannot directly:**
- Read mixer state (faders, sends, plugin states).
- Set fader values via API.
- Insert/remove plugins.
- Read or write automation.
- Solo / mute tracks via API.

**Implication for this plugin:** AppleScript is a minor helper (see `scripts/logic_inspect.applescript`). Real Logic control will come from the future MCP control plane in `mcp/logic_control_spec.md`. Do not build core workflow on AppleScript.

## Output

When a workflow needs a Logic operation, name the menu path, shortcut, and any settings needed. Be specific about modes (offline bounce, monophonic flex, opto vs FET compressor). Don't say "use a compressor" — say "Compressor (Vintage Opto), 2:1, slow attack, 3 dB GR target."
