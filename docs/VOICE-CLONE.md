# Cloning the house narrator

If your ElevenLabs account can't use the house voice directly, you can clone it from the narration already in this repository. Cloning creates a new voice in your account. Audition it before deciding whether it sounds close enough to use.

## Before you start

- **Check it's allowed.** The house voice was made with ElevenLabs Voice Design, so the recording is synthetic. Confirm with ElevenLabs that Instant Voice Cloning accepts this recording for your intended use.
- **Check your plan.** You need a plan that includes Instant Voice Cloning, and one free voice slot.
- **Approve the upload.** Confirm that you have permission to reuse the sample and that the account owner approves the upload.

The clone uses one fixed, checksum-verified 83-second sample from the Open Sauce film. It never collects audio from anything else.

## Steps (Claude runs these)

1. `npm run voice:clone -- plan` shows the sample and the character limit for the test. Nothing is sent.
2. Once the checks above are done, connect the account ([VOICE-SETUP.md](VOICE-SETUP.md)) and confirm the key can create voices and generate speech. Then run `npm run voice:clone -- create --allow-clone --confirm-synthetic-sample`. If ElevenLabs asks for verification, stop and sort it out with the account owner first.
3. With an agreed spend, run `npm run voice:clone -- audition --allow-paid --max-chars 150` for a short test line. If the key can't read the balance, use `--operator-balance N --balance-checked-on YYYY-MM-DD`. Paid calls are never retried automatically.
4. Listen to `.voice/clone/audition.mp3` next to `projects/open-sauce-skills-r4/assets/audio/generated/narration-provider-original.mp3`. If you're happy with it, Claude runs `npm run voice:clone -- accept --approve-clone --approved-by "YOUR NAME"`. If not, nothing changes, and you can pick another option.

The test audio and your approval stay in `.voice/`, which git ignores. The existing films and the house preset don't change.

References: [voice sharing](https://elevenlabs.io/docs/help-center/product/voices/my-voices/how-do-i-share-a-voice), [Instant Voice Cloning](https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning).
