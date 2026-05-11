---
name: reference-matching
description: Use for loudness-matched A/B comparison between current mix and 2–3 commercial reference tracks. Tonal balance delta, dynamics, stereo, vocal placement. Invoked by /lp-reference and mix-engineer agent.
---

# Reference Matching

References beat guesswork. Every modern record was finished by someone who compared their work to something already on the radio. This skill formalizes that A/B process.

## The cardinal rule

**Loudness-match before judging.** Louder always sounds "better" subjectively. If the reference is at −9 LUFS-I and your mix is at −18 LUFS-I, of course the reference sounds bigger. That tells you nothing useful until they're matched.

Use `scripts/reference_compare.py` to:
1. Measure LUFS-I and true peak of mix and refs.
2. Gain-match: bring mix to reference integrated LUFS for the comparison.
3. Generate tonal-tilt comparison across 5 bands.
4. Compute crest factor / dynamic range delta.
5. Compute stereo width per band.

Then judge.

## Choosing references

Pick 2–3, not 10. Selection criteria:
- **Same lane.** Modern trap to modern trap, country-pop to country-pop. Don't compare your soft R&B record to a Skrillex master.
- **Same era.** Mastering standards shift. A 2010 master is not a 2025 target.
- **Quality of recording.** Pick well-engineered records, not "songs you like."
- **Variety within lane.** Pick 3 with slightly different tonal signatures so you don't chase one engineer's idiosyncrasy.

Examples:
- Modern trap: 3 current top-of-genre records, varying labels.
- Drake-style R&B: a Drake cut, a PARTYNEXTDOOR cut, a dvsn cut.
- Country-pop crossover: a Morgan Wallen, a Kelsea Ballerini, a Walker Hayes.

## The 5-band tonal tilt comparison

After loudness matching, compare RMS energy per band:

| Band | Range | What it tells you |
|---|---|---|
| Sub | 20–60 Hz | 808/sub weight |
| Low | 60–120 Hz | Kick fundamental, bass body |
| Low-mid | 120–400 Hz | Mud zone, vocal warmth, guitar body |
| Mid | 400 Hz – 2 kHz | Vocal presence, snare body, instrument midrange |
| High-mid | 2–8 kHz | Vocal crack, snare snap, bite |
| High | 8–20 kHz | Air, hat shimmer, top polish |

For each band, the delta tells you something:
- Mix > Ref by 1–2 dB: probably fine, watch it.
- Mix > Ref by 3+ dB: probably an issue. Specific fix indicated by the band.
- Mix < Ref by 1–2 dB: probably fine.
- Mix < Ref by 3+ dB: probably missing energy. Add at mix (not master) if possible.

## What each band tells you in practice

### Sub (20–60 Hz)
- Too much: kick/808 not controlled, sub muddiness. Fix: cut bass at 30–50 Hz if not the focal point, sidechain to kick.
- Too little: weak 808/sub. Fix: add a sub-octave generator on bass, or layer a sine wave under the kick.

### Low (60–120 Hz)
- Too much: kick boom, bass overload. Fix: cut bass body 80–100 Hz, tighten kick attack.
- Too little: kick weak, bass thin. Fix: boost kick fundamental, add 80–100 Hz bump to bass.

### Low-mid (120–400 Hz)
- Too much: **mud**. Most common issue. Fix: wide cut at 250–300 Hz on music bus, on vocal, on guitar — wherever the energy lives.
- Too little: thin, lifeless. Fix: add body at 200 Hz selectively (often vocal benefits from +0.5–1 dB here).

### Mid (400 Hz – 2 kHz)
- Too much: honky, boxy, cluttered. Fix: cut 600–1k on vocal if honky, on guitar if boxy.
- Too little: distant, muffled. Fix: add 1–2 kHz presence to vocal carefully.

### High-mid (2–8 kHz)
- Too much: harsh, fatiguing. Fix: gentle cut 3–5 kHz wherever the harshness lives (often snare or vocal sibilance).
- Too little: vocal buried, drums lack snap. Fix: add presence 3–4 kHz to vocal, 5 kHz to snare.

### High (8–20 kHz)
- Too much: brittle, sibilant, fatiguing. Fix: gentle high-shelf cut at 10–12 kHz on master, or fix de-essing in mix.
- Too little: dull, lacks air. Fix: high-shelf +1 dB at 10–12 kHz on mix bus or on vocal.

## Dynamics comparison

After loudness matching:
- Crest factor (peak − RMS) of mix vs. ref.
- Significantly lower (more compressed): mix is over-compressed for genre.
- Significantly higher: mix has more transient impact than reference, sometimes good, sometimes feels uncontrolled.

LRA (loudness range) comparison:
- Mix LRA much higher than refs: dynamics not yet controlled, master will compress them out — sometimes ok, sometimes the mix needs glue first.
- Mix LRA much lower: over-mixed for dynamics, lifeless.

## Stereo image comparison

- Per-band M/S ratio (mid energy vs. side energy).
- Where is the mix narrower than ref? Often: synth pads, ad-libs, drum room.
- Where is the mix wider than ref? Often: bass (should be narrow), kick (should be narrow), vocal (should be narrow).
- Use these deltas to guide stereo widening or narrowing — not as commands, as evidence.

## Vocal placement check

A specific, useful sub-check:
- Measure energy 2–4 kHz region (vocal presence zone) in the mix vs. references.
- If mix is 2+ dB lower in this band, the vocal is buried — automate up or open the vocal EQ.
- Listen alongside: even if the metric says vocal is matched, your ears decide. The metric is a hint.

## Reference workflow inside Logic

1. Import reference into a stereo audio track in your Logic project.
2. Route reference to a separate output (Output 3-4 or a separate bus) so it doesn't go through your mix bus.
3. Use Logic's Gain plugin to attenuate the reference to roughly match your mix's average level.
4. Solo-toggle keys for A/B (assign Mute on reference track to a key).
5. Listen in 30-second chunks at the same section.

Or use a third-party tool: Mastering The Mix's REFERENCE 2, ADPTR Audio's Streamliner, etc. — these handle the loudness match and instant A/B for you.

## Output

When `/lp-reference` is invoked, deliver:
- Loudness measurements for mix and refs.
- Loudness-matched tonal tilt deltas across 5 bands.
- Dynamics comparison.
- Stereo image comparison.
- Vocal placement check.
- **Top 3 highest-leverage fixes** ranked.

Do not deliver 10-item shopping lists. The user needs the most leveraged moves only.
