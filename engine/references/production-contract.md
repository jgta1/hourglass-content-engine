# Production contract

## Evidence gate

Before script lock, record for every material claim:

- exact proposed wording
- primary source URL and publisher
- what the source actually proves
- confidence: confirmed, qualified, or remove

If the main claim is qualified, the qualification belongs in the spoken script, not only in the caption.

Preserve action status as part of the fact: an announced plan, agreement, scheduled release and completed event are different claims. A source saying a firm agreed or would repay does not establish that money was already returned. Use the supported tense/status until completion is positively evidenced. Check the spoken line against the ledger's actual support, not merely its topic or confidence label. In `claims.json`, give every action claim an `event_status` (`not_applicable`, `proposed`, `agreed`, `withdrawn`, `completed`) and the `script_line` (narration paragraph) that uses it. `npm run contract` flags a proposed/agreed/withdrawn action voiced with a completed verb in its paragraph or the opening paragraph and, at preview, in captions and on-screen text. The same status belongs in pictures: an announced cut is a tag or plan, not an emptied desk. The check is lexical and sentence-scoped; a person still judges meaning. When a story mixes an open claim with completed or attributed ones, give the open claim `subject_terms` (for example `["jobs","roles","45"]`) so it governs only sentences about its own subject; a claim without terms governs every sentence.

## Build gate

The project must contain a brief, sources, script, storyboard, audio metadata, editable scene files, and local licensed assets. The timeline should remain deterministic and seek-safe.

Every scene must declare:

- a one-sentence visual thesis in source → action → outcome order
- establish, transform and land phases
- one dominant subject or evidence object, and the viewer's relationship to it (close to, inside, following, revealed)
- the semantic reason for every green accent
- its handoff into the next scene

The project must also declare one film-wide motion route, a poster frame, a continuity object, an energy curve and three to five picture-and-sound sync points. Build and approve the hardest comprehension shot before completing the remaining scenes.

Read and apply `visual-motion-qa.md`. Run the project's storyboard QA before presenting the static review.

## Preview gate

Before final render:

- lint has zero errors
- runtime/layout/motion checks pass
- caption timing and safe-area placement are readable
- one frame per scene has been reviewed in a contact sheet
- new diagram and evidence-replacement mechanics have been reviewed in motion, not inferred from a still
- every landing frame passes the silent-frame test
- all statistics, dates, names, and attributions match the claim ledger
- no media lacks a rights/source record
- every sourced image has a visible or adjacent credit treatment that does not cover a face, artefact, document title or evidence detail
- every generated image is explicitly recorded as an illustrative reconstruction; it is never labelled as archive evidence
- the end card uses the locked Hourglass wordmark treatment: an official supplied asset or the dated, verified typographic reconstruction; no invented icon or arbitrary substitute
- frame 0 is already a readable poster, not an empty build-up
- the first second after every scene change has been inspected for flashes, early text and dead frames
- the full preview has been watched once at normal speed, and the three most consequential director notes have been resolved
- the film has at least one clear contrast in scale, speed or density; uniform scene pacing is a failed creative gate even when technical checks pass
- the human explicitly chooses render

## Delivery gate

Deliver together:

- final vertical MP4, cover image and `COVER-SPEC.md`
- platform caption and first-comment source note
- editable project folder
- `SOURCES.md` and rights ledger
- one-page instructions for replacing the topic and regenerating the preview
- original-score master, musicless narration/SFX master, audio stems and music cue sheet
- resumable `project-state.json` recording the last approved gate
- `media-ledger.json` with a `usedIn` entry for video, cover, caption and thumbnail placements

Do not publish directly. Hourglass keeps final editorial and account control.

## Pack acceptance gate

The reusable system is not proven merely because one film looks good. Run one unseen topic from a clean brief through the same files and gates. The operator may approve or reject the topic, hook, contact sheet, voice and final preview, but should not need to hand-edit prompts, HTML, timing data or QA rules.

Pass only when the second Reel produces:

- a primary-source claim ledger;
- a recommended hook with recorded alternatives and one human-selected idea;
- a plain-language script and visual storyboard;
- a valid HyperFrames preview with passed creative and technical QA;
- grouped reviews (idea, story direction, finished preview) with picture, voice and mix decisions recorded separately;
- both required masters and the editable project.

Record manual interventions. A repeated costly failure triggers a repair to its owning rule, schema, validator or component and a targeted retest. Use `feedback-learning-system.md`; do not turn every taste preference into another universal instruction. A repair demonstrated in one film is distinct from a successful transfer to a different story.

A proving run must not reuse another film's scene files or timings. Reusing the design system and production components is expected; reusing a story-specific composition is not a valid test of generalisation.

## Organic-performance checklist

- The first complete idea lands within two seconds.
- The first visual change occurs before attention settles.
- The script opens a loop and resolves it near the end.
- Evidence appears on screen, not only in the description.
- Visual and narrative changes follow the causal beats; allow processing time for unfamiliar ideas instead of forcing a fixed cut cadence.
- Captions are readable without covering the focal diagram.
- Use a CTA only if it follows naturally from this story and has a realistic reason for someone to respond. A declarative ending or no pinned ask is valid; do not reuse a topic-specific question as a universal template.

## Contract version 3

New projects require visual-story.json before story review, with at least one central_proof beat. Record its intended understanding, source claim IDs, original and changed meaning, consequence and factual limit. Reclassification requires the same object and explicit evidence, interpretation and consequence states. At preview, each state must refer to an existing timed sync-map event. This gate checks recorded completeness, not semantic truth or visual quality; inspect the actual pictures.

Reusable motion helpers initialise lines, counters, stamps and captions hidden. Review before/during/after motion as well as the landing. A frozen-input fingerprint ties the technical review to the source it examined. Changes invalidate that evidence. Existing frozen version-2 examples remain untouched historical references.

Approval provenance must be explicit. An unanswered review is not an implicit user exception. Never claim an account test passed when it hasn't been run in that account.

## Contract version 4

New projects add a spatial shot plan to visual-story.json before story review: for each shot the subject, the viewer's relationship to it, the continuous action, the visible state change (a label is optional) and the framing (`cut`, `move` or a stated `hold`, with a reason). There is no shot count and no movement quota. A closer view of the same cards is flagged for review because it does not change the viewer's relationship to the subject. At preview, `npm run shots -- projects/SLUG` samples the built `#world` camera and must match the plan for the current inputs; the contract reports `shot_runtime_unchecked`, `shot_runtime_stale` or the specific finding. This proves the promised framing was built, not that it is immersive, clear or good. Coordinates are not a viewpoint: after a full `npm run frames`, run `npm run viewpoint -- projects/SLUG`. It puts each shot's actual landing frame beside its promised subject and viewer relationship and writes `viewpoint-review.json`. For every shot, record what the image actually shows (`image_shows`), `verdict` (`delivered` or `not_delivered`) and `reviewed_by`. The preview contract refuses missing, pending, stale or not-delivered reviews. A larger scale of the same overhead layout does not deliver "inside", "at headset height" or "following". Repair the set, not the wording of the promise. There is no shot count or movement quota. (Added after a fresh run in which S5 promised headset height, showed the S1 grid enlarged, and passed `shots`.)
