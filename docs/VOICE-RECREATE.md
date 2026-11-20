# Rebuilding a similar narrator

This is another way to get a narrator in your own ElevenLabs account. Instead of cloning a recording, it replays a saved Voice Design recipe (prompt, seed 380338, candidate 3 and the narration settings), stored in `runtime/voice-recreation/`. The result is a new voice that's similar to the house narrator, a little higher-pitched and more synthetic. Listen before adopting it. The house preset itself doesn't change.

## What you need

- An ElevenLabs plan that allows Voice Design through the API (the free plan doesn't)
- One free custom voice slot
- An agreed allowance: up to 352 characters for the design and 352 for a test narration

## What happens

Sign in through ElevenLabs' official page when Claude opens it. Claude then replays the saved recipe once, checks that the new preview matches the bundled one, saves the voice to your account and records a short test narration. You listen once and decide. After that, every film reuses the same voice and settings, and nothing is redesigned per film.

## Steps (Claude runs these)

1. `npm run voice:recreate -- plan` shows the two calls and their character counts. Nothing is sent.
2. Reuse the saved connection, or connect through the official sign-in ([VOICE-SETUP.md](VOICE-SETUP.md)). A `reference_voice_not_accessible` result doesn't affect the connection.
3. With the design allowance: `npm run voice:recreate -- generate --allow-paid --max-chars 352`. This makes one request, with no automatic retry. A 403 response means the plan doesn't allow the design API; that's a plan issue, not a sign-in problem. Never change the saved recipe to get a different result.
4. The new preview 3 is compared with the bundled preview, decoded to raw audio. If they don't match, Claude stops and plays you both. Any further attempt needs your approval.
5. If they match, `npm run voice:recreate -- save` adds the voice to your account. Saving doesn't make it the active narrator.
6. With the test allowance: `npm run voice:recreate -- audition --allow-paid --max-chars 352` records a short narration. Listen to `.voice/option3/audition.mp3` beside `runtime/voice-recreation/approved-take-b.wav`, at matched loudness.
7. Only if you accept it, Claude runs `npm run voice:recreate -- accept --approve-alternative --approved-by "YOUR NAME"`. This writes `.voice/active-voice.json` and reuses the saved key. Then `npm run voice:connect` confirms access.
8. New films then use the normal narration steps: `npm run tts -- plan`, then a bounded `generate`.

If you don't accept it, the test is kept and nothing changes.

## Local records

`.voice/` holds the attempts, previews, your voice ID, the test audio and the activation. Git ignores it, as it does credentials. A saved recipe is not the original voice and doesn't guarantee identical narration over time.

References: [Voice Design](https://elevenlabs.io/docs/api-reference/text-to-voice/design), [saving a preview](https://elevenlabs.io/docs/api-reference/text-to-voice/create), [speech settings](https://elevenlabs.io/docs/api-reference/text-to-speech/convert).
