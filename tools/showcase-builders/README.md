# Showcase film builders

These scripts generate the animation for the three showcase films. Each film's `index.html` is their output, so a change made by hand in `index.html` is lost at the next rebuild. Change the plan or the builder, then rebuild.

| Film | Plan (timings, events, sound) | Builder (scenes) |
|---|---|---|
| `projects/open-sauce-skills-r4` | `plan_opensauce_r4.py` (extends `plan_opensauce_r3.py`) | `build_opensauce_r4.py` |
| `projects/commbank-scam-bots-r2` | `plan_commbank.py` | `build_commbank.py` |
| `projects/cadence-ai-native-r2` | `plan_cadence.py` | `build_cadence.py` |

Change one film from the repository root. Commit first, because a render overwrites the film's MP4s.

```
python3 tools/showcase-builders/build_cadence.py              # regenerate index.html and records
npm run frames -- projects/cadence-ai-native-r2               # snapshot every shot (recreates qa/)
npm run viewpoint -- projects/cadence-ai-native-r2            # make the viewpoint sheets to inspect
python3 tools/showcase-builders/vp_fill.py cadence-ai-native-r2 tools/showcase-builders/vp-cd4.json
npm run check -- projects/cadence-ai-native-r2
npm run render -- projects/cadence-ai-native-r2
```

The `vp-*.json` files hold, per shot, one sentence saying what its landing frame shows (`vp-os4` Open Sauce, `vp-cb4` CommBank, `vp-cd4` Cadence). After a picture change, look at the new sheets, update the sentences for the shots that changed, then run `vp_fill.py` to record them. These are the agent's own verdicts, not human approval.

Colours are set near the top of each builder, not in `config.json`. Music is read from the film's own `assets/audio/music/`; to use a new track, put its MP3 there first.

`filmlib.py` holds the shared helpers (captions, camera, music and sound nodes). `cue_sync.py` writes a plan's sound list into the film's cue sheet. `deliverables.py` and `vp_fill.py` refresh covers and viewpoint reviews. The builders use `records.py` for shot records. `recover_timings.py` aligns a transcript with the narration when provider word timings are unavailable.

A film made from scratch with **Start** does not need these scripts. They exist because the three showcase films were built together and share helpers.
