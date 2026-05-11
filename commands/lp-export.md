---
description: Pass 7 — Deliverables. Streaming master, instrumental, acapella, TV/performance track, clean, stems.
argument-hint: <title> [--targets streaming,club,preview]
---

# /lp-export — Pass 7: Deliverables

Final pass. Ship the right files in the right formats at the right loudness, with the right metadata. Wrong deliverables get rejected by labels, sync agents, and DSPs.

## What to do

1. Confirm `/lp-master-prep` was completed and mix readiness gate passed.
2. Confirm Project Alternative `MASTERED_<date>` exists.
3. For each deliverable, set up the bounce, run it, verify, and log.
4. Output a delivery manifest with filenames, formats, LUFS-I, dBTP, and notes.

## Deliverables (default set)

### 1. Main master
- File: `<Artist> - <Title> (Master).wav`
- 24-bit, session sample rate, stereo.
- Target loudness from `/lp-master-prep`.

### 2. Streaming-safe master (optional, if main is >−10 LUFS-I)
- File: `<Artist> - <Title> (Master - Streaming).wav`
- −12 LUFS-I, −1.0 dBTP. For users who want pre-normalized for DSPs.

### 3. Instrumental
- All vocal tracks (lead, doubles, harmonies, ad-libs, vocal FX, vocal-only reverbs/delays) muted at the track level — NOT at the bus level (so vocal reverb on the music bus doesn't accidentally also kill music ambience).
- File: `<Artist> - <Title> (Instrumental).wav`
- Same master chain as main. Same LUFS target.
- **Verify**: solo the master output and confirm zero vocal residue. Listen for bleed from reverb tails on the music bus if vocal verb ran into shared reverb.

### 4. Acapella
- All non-vocal tracks muted. Vocal chain + vocal-only reverbs/delays remain.
- File: `<Artist> - <Title> (Acapella).wav`
- Typically NOT mastered (no limiter, no mix bus chain) — sync/remix users want clean acapella with mix-level processing intact but no master compression.
- **Verify**: check for music bleed (drum room mics? leakage?). Strip silence aggressively.

### 5. TV / Performance track
- Backing track with main vocal removed but doubles, harmonies, ad-libs intact (for live performance / TV).
- File: `<Artist> - <Title> (TV Track).wav`
- Same master chain as main.

### 6. Clean version (if explicit)
- Profanity muted, reversed, or replaced as agreed with artist.
- File: `<Artist> - <Title> (Clean).wav`
- Document every edit (timestamp + word + treatment).

### 7. Stems (delivery to mix engineer / label / sync)
Stems are stereo printed buses, each containing one element group, lined up at bar 1. They should sum to ~the mix when imported.

Default stem set:
- DRUMS
- BASS
- MUSIC
- LEAD VOCAL
- BACKING VOCALS (doubles, harmonies, ad-libs)
- VOCAL FX (reverbs, delays, vocal-only effects)
- MUSIC FX (instrument effects)
- (optional) LEAD VOCAL + ALL VOX = "VOX BUS combined" if requested

Each stem printed with mix-level processing intact, but **without** the master chain (label/sync re-masters). Print at peak ≤ −6 dBFS to leave headroom.

File naming: `<Artist> - <Title> - STEM 01 DRUMS.wav`, etc., 24-bit.

## Delivery manifest

Output a final manifest in this format:

```
TITLE: <title>
ARTIST: <artist>
SESSION DATE: <date>
GENRE: <genre>
KEY: <key> / TEMPO: <bpm>

DELIVERABLES:
- Master (Main):       LUFS-I -10.0  dBTP -1.0  file ✓
- Master (Streaming):  LUFS-I -12.0  dBTP -1.0  file ✓
- Instrumental:        LUFS-I -10.1  dBTP -1.0  file ✓ vocal residue: none
- Acapella:            unmastered                file ✓ music bleed: none
- TV Track:            LUFS-I -10.0  dBTP -1.0  file ✓
- Clean:               n/a or LUFS-I -10.0       file ✓ edits logged
- Stems (8):                                     bundle ✓ sum-check: passes within 0.2 dB

REFERENCES USED: <ref1>, <ref2>, <ref3>
A/B VERDICT: <competitive / close / song-strong-mix-strong>
NOTES: <any caveats or known compromises>
```

## Rules

- Verify every deliverable by listening to at least the first 30s and last 30s after bounce.
- File integrity: no clipping anywhere. Open files in a fresh DAW or check with `scripts/lufs_check.py`.
- Naming consistency wins jobs. Don't ship `final_master_final_v3.wav`.
- Stems must sum to mix within tolerance — bounce them by soloing groups, not by muting (mute can leave verb sends in).

After Pass 7, this record is done. Archive the session.
