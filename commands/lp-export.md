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

## Output structure (mandatory)

Use the canonical 6-section block. Section names exact. Section order fixed.

### Diagnosis
- Confirm `/lp-master-prep` readiness pass.
- Confirm `MASTERED_<date>` Project Alternative exists.
- Inventory of required deliverables (full set or subset per release type).

### Root cause
Generally **N/A** at this pass. Exception: if a deliverable verification fails (instrumental has vocal bleed, stems don't sum, master clips on intersample peaks), name the layer here.

### Exact moves
Per-deliverable bounce plan. For each:
- File name (`<Artist> - <Title> (Role).wav`).
- Format (24-bit, session sample rate, stereo).
- Source state (tracks muted/soloed, buses active/bypassed).
- Target loudness (LUFS-I and dBTP) or "unmastered" (acapella, stems).
- Verification step (listen first 30s + last 30s, run `scripts/lufs_check.py`).

Deliverable set default: Main Master, Streaming-Safe Master (if main is hot), Instrumental, Acapella, TV/Performance Track, Clean (if explicit), 8 Stems (Drums / Bass / Music / Lead Vocal / Backing Vocals / Vocal FX / Music FX / [optional]).

### Risk notes
- **Instrumental**: verify zero vocal residue (vocal verb on music bus is a common leak).
- **Acapella**: verify zero music bleed (drum room mics often leak).
- **Stems**: must sum to mix within 0.2 dB. Bounce by soloing, not muting (mute leaves verb sends).
- **Stem headroom**: peak ≤ −6 dBFS (label/sync re-masters).
- **Naming**: no `final_v3_final.wav`. Consistent naming wins jobs.

### Reference delta
**N/A.** References are no longer the gate at delivery — final master integrity is.

### Next pass
Final manifest (one printed block):
```
TITLE / ARTIST / SESSION DATE / GENRE / KEY / TEMPO
DELIVERABLES (file ✓ + LUFS-I/dBTP measurement per file)
REFERENCES USED, A/B VERDICT, NOTES
```
Then: "Deliverables complete. Archive session. Move to release / pitch."

## Rules

- Verify every deliverable by listening to at least the first 30s and last 30s after bounce.
- File integrity: no clipping anywhere. Open files in a fresh DAW or check with `scripts/lufs_check.py`.
- Naming consistency wins jobs. Don't ship `final_master_final_v3.wav`.
- Stems must sum to mix within tolerance — bounce them by soloing groups, not by muting (mute can leave verb sends in).

After Pass 7, this record is done. Archive the session.
