# Narration, media and costs

## Generating narration with ElevenLabs

Connect once with `npm run voice:connect` ([VOICE-SETUP.md](VOICE-SETUP.md)). The voice, model and settings come from `runtime/house-voice.json`, or from an approved clone or recreation, so there is nothing to choose per film. An unapproved environment override fails before any provider call.

Write only the words to be spoken in `projects/SLUG/narration.txt`. On-screen text can say "GPT-4" while the narration says "GPT-four". Then:

```sh
npm run tts -- plan projects/SLUG
npm run tts -- generate projects/SLUG --allow-paid --max-chars 800
```

`plan` makes no paid call. With a saved connection, it makes one read-only request to report your remaining characters and whether the narration fits (`--offline` skips that). `generate` makes one paid request, capped by the text length. It saves the original MP3, the character alignment, word timings and a request record under `assets/audio/generated/`. There is no automatic retry. If a request times out, check the account before trying again. A new take needs a new output folder, and new approval if it goes beyond the agreed allowance.

This uses ElevenLabs' [timestamped speech endpoint](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps), [model list](https://elevenlabs.io/docs/api-reference/models/list) and [voice lookup](https://elevenlabs.io/docs/api-reference/voices/get). The returned alignment is used directly for the word timings. Run transcription only when alignment is missing or to check a specific word.

## Bring your own narration

You can use narration recorded by a person or made with another tool, as long as you have the right to use it. Save the original file in the project, then create word timings locally:

```sh
npm run transcribe -- projects/SLUG assets/audio/narration-provider-original.mp3
```

This uses a local speech model, which downloads on first use. Keep the raw transcript. Check names, acronyms and pronunciation against the audio, and note any caption corrections separately. Line the edit up to the actual audio and record the offsets in `sync-map.json`.

If speech is hard to follow, fix the writing before reaching for a new voice.

## Images

Code-drawn illustrations render locally. Sourced images need a source link, creator, usage basis, crop and placement in the media ledger. Generated images are optional small inserts, with their prompt, model, cost and origin logged. Never present a reconstruction as an archival record.

## Music and sound

Choose music for each story from `runtime/music-candidates.json`, or use another sourced, credited track. `npm run music:fetch -- TRACK-ID` downloads a catalogue track and verifies it. There's no built-in music generator or paid music service. For sound effects, `npm run sfx -- projects/SLUG` builds material-specific cues from the cue sheet; recorded Foley is fine too. Platform music can be added at posting time where the account and use allow it, which is what the music-free renders are for.

## Costs

- **Narration:** ElevenLabs bills about one credit per character with `eleven_v4`. A 60–90 second film is roughly 1,300–1,400 characters.
- **Rendering:** runs locally, so there's no per-video media fee. Your Claude and ElevenLabs subscriptions are separate costs.
