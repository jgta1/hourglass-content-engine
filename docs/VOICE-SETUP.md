# Connecting ElevenLabs

New narration is generated through ElevenLabs. You connect your account once, and Claude reuses that connection for every film after.

## The house narrator

The example films use **Hourglass Signal AU 01** (voice ID `8NHcqrc9YdLfrfDMi8tb`, model `eleven_v4`). Its settings live in `runtime/house-voice.json`, and a listening reference is in `runtime/voice-recreation/approved-take-b.wav`. Normal setup never involves picking or auditioning a voice.

The voice was made with ElevenLabs Voice Design inside a different workspace. ElevenLabs keeps designed voices inside the workspace that owns them, so entering the ID in another account doesn't give access to it. If your account can't reach it, you have three options, explained in the [main read-me](../README.md#narration): clone it, rebuild a similar voice, or import narration made elsewhere.

## Connecting your account

When a film first needs narration, Claude runs `npm run voice:connect`. If there's no saved access, it asks your permission and runs `npm run voice:connect -- --authorise`, which opens ElevenLabs' official sign-in page. Sign in, check the access it asks for, and approve it. Claude waits for the approval, checks the voice and model, and saves the connection privately on your computer. No key goes into the chat, and nothing secret is committed to git.

Details for the operator:

- The official ElevenLabs CLI is pinned at version 1.8.0 in `package-lock.json`. The wrapper never runs shell text sent by the provider. It follows a `next: wait` reply with the same command's `--wait` flag, and if approval is still pending it resumes with `--authorise --wait` without restarting the sign-in.
- Connection checks are read-only: they fetch the exact voice and the model list. A voice with the same name never counts. Environment overrides that conflict with the house preset stop before any provider call.
- If the house voice isn't reachable, the result is `reference_voice_not_accessible` and the connection is kept.

## Spending and allowance

`voice:connect`, `npm run setup` and `npm run tts -- plan` read your plan, characters used, limit and reset date with one read-only request, and say whether the narration fits. Claude puts those numbers in the script review so you approve the spend with the script. If the key can't read account data, the allowance shows as unknown rather than guessed. `generate` stops before any paid request when the known allowance is too small.

What isn't known: the scopes and credit cap of a browser-issued key. The read check proves voice and model access, not text-to-speech permission or commercial-use eligibility. A local character limit is not a credit or dollar cap. Claude never widens permissions, raises caps, buys credits or makes paid test calls on its own.

### Keys that can't read the balance

A restricted key often can't read the account balance. Don't reconnect or widen permissions to get it. Instead, read the remaining credits on the ElevenLabs website the same day, and Claude passes them in:

```
npm run tts -- plan projects/SLUG --operator-balance N --balance-checked-on YYYY-MM-DD
```

`generate` refuses while the balance is unknown or the reading is from another day, and refuses before any paid call if the text doesn't fit. In the meantime Claude can keep working on clearly marked draft animation.

Each narration is one request. The original audio and timings are saved, along with an intent record that blocks automatic retries. An allowance error keeps the connection and asks only for the allowance decision.

## Using a copy of the house voice

If ElevenLabs support copies the house voice into your workspace, Claude records it, confirms access, and generates one short line (200 characters at most, with your approval) to compare by ear. Only after you accept the match does Claude write `.voice/approved-copies.json`:

- `kind: provider_copied_voice`, the new `voice_id`, the original `source_voice_id` and the unchanged `model_id`
- who copied it and when, with the provider's receipt in `provenance`
- `approved: true`, `approved_by`, `approved_at`, `listening_match: approved`
- the audition file inside `.voice/` and its `audition_sha256`

It then saves the new ID privately as `ELEVENLABS_VOICE_ID` in `.env.local`. `runtime/house-voice.json` is never edited. Missing evidence, changed audio, the wrong source or model, or an unrelated voice all fail safely. These local records are ignored by git.

## Fallback: entering a key

If the browser sign-in can't be used, Claude can run `npm run voice:setup` and open its local page. You enter one restricted key there, privately. It saves the same house preset, with no voice picker. Credential files are readable only by you on macOS and Linux. `.env.example` shows the single setting needed. The connection is set up once per computer, not once per film.

References: [ElevenLabs sign-in](https://elevenlabs.io/docs/eleven-api/quickstart), [voice types and sharing](https://elevenlabs.io/docs/eleven-creative/voices/voice-library), [workspace sharing](https://elevenlabs.io/docs/overview/administration/workspaces/sharing-resources), [workspace copying](https://elevenlabs.io/docs/overview/administration/workspaces/overview).
