---
name: edit-film
description: Change an existing Hourglass film, such as its picture, on-screen words, captions, music, sound, pacing or cover, then render it again. Use for any edit to Open Sauce, CommBank, Cadence or a film made later.
argument-hint: "[film] [what to change]"
---

Edit one film and hand back a new cut. Read `CLAUDE.md` first.

1. Work out which film is meant (`projects/<film>/`) and restate the change in one line. Ask only if the film or the change is unclear.
2. Commit first if there are uncommitted changes, because a render overwrites the film's MP4s.
3. Showcase films (Open Sauce, CommBank, Cadence) are generated. Change their plan or builder in `tools/showcase-builders/` (see its README), then rebuild. Never hand-edit their `index.html`. For films made later, edit the film's own files.
4. Reuse the existing narration and word timings for picture, caption, music and sound changes. These changes need no voice account and cost nothing. Changing spoken words means new narration. Agree the spend first.
5. Rebuild, run `npm run frames`, `npm run viewpoint` and `npm run check` for the film, and look at the frames yourself. After a music or sound change, also run `npm run production:audit -- projects/<film> --mix` and mention any moments it flags. Then run `npm run render`.
6. For a cover-only change, skip the render. Pick the frame time and headline, then run `npm run cover -- projects/<film> --at SECONDS --headline "..."`. It hides captions, sets the headline and crops the 4:5 version to fit. Use `\n` in the headline for a line break and `--crop-top N` to override the crop. A designed cover (CommBank's is one) is its own page in `renders/cover/index.html`: edit that page, then run `npm run cover -- projects/<film> --designed`. Look at both images and update `COVER-SPEC.md`.
7. Tell the person where the new MP4 or cover is and what to watch for. Ask them to watch it at phone size with sound. Offer to commit once they are happy.
