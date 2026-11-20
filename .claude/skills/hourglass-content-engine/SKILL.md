---
name: hourglass-content-engine
description: Produce or revise source-led Hourglass AI social videos within the Hourglass production pack, including story research, narration setup, animation and delivery. Use the pack's runtime and examples; do not activate for unrelated brand work or direct publishing.
---

Locate the pack root containing `CLAUDE.md`, `package.json` and `engine/SKILL.md`. Read `CLAUDE.md`, then the existing `engine/SKILL.md` and only the references relevant to the current stage. The root npm commands supply the runtime; this skill is an entry point, not a second copy of the production rules or a standalone media service.

For an existing story, read its current state and review record and resume that stage. Preserve accepted story direction and picture when repairing setup or audio. For a new story, research primary evidence and group human review into idea, story direction and finished preview.

A short “Start”, “Suggest ideas”, or topic/URL is sufficient; follow CLAUDE.md's startup routing without requesting a production prompt. If narration is not connected, follow docs/VOICE-SETUP.md's official browser authorisation route. Reuse saved access and handle configuration/read-only checks locally; the human signs in and approves account access once; the approved narrator is already fixed in runtime/house-voice.json. The local form is a key-only fallback, not a mandatory manual-key step. Unavailable narrator access is an explicit blocker, never permission to choose or recreate another voice. Paid generation remains bounded by the approved script and allowance.

Normal QA, doctor output, progress notes and working projects are mutable. Git is the record of changes to this copy. Do not restore old QA or erase operator notes to make a check pass. Follow `docs/RUN-LOG.md` to log a proving run; technical checks do not certify comprehension, sound quality or readiness for publication.
