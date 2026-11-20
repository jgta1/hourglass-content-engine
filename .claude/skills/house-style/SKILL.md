---
name: house-style
description: Change how every future Hourglass film is chosen, written, sounds or looks, such as editorial rules, tone, audience, formats, brand colours, music direction or review steps. Use when someone wants to tune the workflow itself rather than one film.
argument-hint: "[what to change for every future film]"
---

Change the rules that every new film follows. Read `CLAUDE.md` first.

Find the right file:

| To change | Edit |
|---|---|
| Which stories are worth telling, audience, tone, formats | `engine/references/editorial-system.md` |
| Plain-language and clarity rules | `engine/references/story-clarity-system.md` |
| Pacing, shots and on-screen readability | `engine/references/directing-rhythm-system.md`, `visual-motion-qa.md` |
| Music and sound | `engine/references/audio-music-system.md` |
| Brand colours, fonts and safe zones for new films | `config.example.json` (copied to `config.json`), `engine/references/brand-identity-system.md` |
| Post captions and descriptions | `engine/references/caption-description-system.md` |
| What Claude does at each step | `CLAUDE.md`, `engine/SKILL.md` |

1. Say in plain words what will change and why, and show the edited lines.
2. Keep the change small and specific. If it is a new rule, mark it provisional until it has helped a second film.
3. If a script or test changed, run `npm test` and report the result.
4. The three showcase films keep their own colours in `tools/showcase-builders/`. Rule changes affect new films unless the person asks to rebuild a showcase film.
5. Offer to commit with a short message saying what changed.
