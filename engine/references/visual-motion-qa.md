# Visual and motion QA


Apply these rules to every Hourglass Reel before static review.

## Silent-frame test

At the scene's landing frame, a muted viewer must identify the source or subject, the action or transformation, and the outcome. Show the change in the subject itself first (it moves, turns over, is carried, joins or leaves something); label only what the picture cannot show, and attach a needed label to its object. If narration is required to decode an abstract diagram, redesign it.

Design the standalone social cover separately from the opening film frame. Frame0 must itself establish an intelligible subject and tension. It must contain the subject and an unresolved claim at readable phone scale. Do not begin from darkness, a lone decorative mark or a tiny label that only becomes meaningful later.

## Explanatory verbs

Give each scene one verb that names what changes: search, duplicate, reflect, separate, verify, count, transfer or resolve. The primary motion must perform that verb. If the scene's main motion can be removed without weakening the explanation, it is decoration and should be simplified.

## Semantic connectors

Every line must join two visible labelled objects and reveal, route, compare, measure or validate something. Lines may not terminate in empty space. Decorative lines must not resemble data paths.

## Temporal replacement

Prefer one dominant state at a time. Establish evidence, transform it, then land the proof. A photographic image and a hero statistic may not compete at full size. Give one hero statistic its own uncluttered moment with its source immediately adjacent.

## Motion lanes and annotation rails

Moving objects may not share a landing zone with timestamps, measurements or explanatory labels. Reserve a separate annotation rail before animation; stop the object's full bounding box before it; reveal the annotation at arrival. Review the start, midpoint and landing frames of repeated-object sequences.

## Masked text reveals

A stroked path with a round or square cap paints a dot at its start even at full dash offset. Keep such paths at opacity 0 until their draw begins. `npm run frames` lints for this and measures pixels inside the platform guards on every landing frame; it found four such leaks and a paper edge inside the right guard in the pilot-3 audit film that `npm run check` passed.


Conceal text by at least the full height of its mask container plus an overscan margin. Do not use the text element's percentage height as the hiding distance. Inspect immediately before, during and after every reveal; no glyph fragment may appear before its authored entrance.

## Platform zones

- 1080 x 1920 master
- top guard: 150 px
- right guard: 150 px
- bottom guard: 500 px
- caption band: y=1160–1390, maximum two lines

The guards protect essential content, not the picture. Essential text, statistics, logos, faces, speech captions and diagram outcomes land outside the top and right guards and above the bottom guard; the bottom 500 px stays quiet (no essential content, low detail). Scenery may run full-bleed into the top and side guards. Mark scenery `data-hg-layer="scenery"` and essential labels nested inside it `data-hg-essential`; reveal essential labels with opacity, not `visibility`. `npm run frames` then measures essential content on a scenery-hidden capture; without annotations it reports the guards as unknown. All guard findings are advisory review prompts.

## Evidence framing and credits

- Reserve a dedicated header or footer rail for archive labels and source credits before placing the image.
- Never overlay a label across a face, head, hand, product, instrument, document title or other factual subject.
- Use `object-position` deliberately and inspect the actual crop at the start, midpoint and landing frames. A person whose head is clipped fails the evidence gate.
- Every connector must terminate at the visible centre or clearly marked port of its receiver. A line that merely reaches the receiver's bounding box fails the silent-frame test.
- Do not fade a dominant evidence object to near-black while its spoken beat is still active. If the scene needs less emphasis, reduce competing motion instead of hiding the evidence.

## Accent semantics

Green means active signal, story turn, verified proof or final correction. State the reason in the brief. When multiple accents are needed, reveal them sequentially so one meaning-bearing accent owns the frame at a time.

## Three-phase motion

Establish the subject, show the transformation and hold the result long enough to understand it. These are comprehension states, not fixed timing percentages or a mandatory entrance/hold/exit template. A continuous move may span several shots, and a fast editorial cut may establish the next state immediately. Prefer one primary explanatory action; ambient motion is optional and must not add clutter. Motion must show cause and effect.

Preferred moves: following a subject as it travels, entering the place where an interpretation happens, a close look at the actual evidence object, a reveal of a missing participant, the same object changing state, fine-line draw with real endpoints, document-to-proof replacement when the subject is a document, restrained statistic landing and shared-anchor handoff. A camera move must follow an action; a zoom into the same static cards is not a change of viewpoint.

Avoid generic bounce, simultaneous entrances, idle floating cards, social whooshes and motion without an editorial job.

## Film-wide rhythm

Choose one route before animating:

- `continuous`: one visual world or camera path carries the explanation;
- `montage`: readable shots cut on an intentional beat grid;
- `hybrid`: one continuous spine opens into one or two short bursts.

Hourglass investigative Reels default to `hybrid`: the persistent story object carries the causal chain, while the evidence or consequence section may briefly accelerate. Avoid six scenes that all enter, hold and leave at the same speed. At each major section boundary, change at least two of shot scale, speed, density, camera behaviour or audio texture. A planned 0.5–1.2 second stop may precede the strongest proof or final correction; an accidental dead patch is a defect.

Near-identical A/B tests are not progress. Compare directions only when they change the motion language, the story structure or the material architecture enough to produce a different viewer experience.

When a reviewer says the film feels like one static screen, inspect shot framing and information hierarchy before changing eases or decoration. Record which layers leave, what new viewpoint appears and why that change helps the story. Check human/cursor contact against the actual fingertip or pointer tip, not the SVG bounding-box centre; place labels outside the actor's swept area, including its wrist and follow-through.

## Interface geometry and optical alignment

Controls that belong to a depicted display must share its coordinate parent and camera transform. Define the actual screen interior, padding and clipping boundary before placing text, buttons and pointers. Verify the full button and its label stay inside that interior before, during and after a camera move; independently tweening a screen and its controls invites drift. An intentional pointer entrance may be clipped; the control itself may not.

Keep one horizontal axis per shot. A pill, label or logo row that is left-aligned inside an otherwise centred group reads as off-centre even when the group balances; so does a container drawn 40 px wider on one side. Owner review on 16 November 2026 flagged six such moments in one film. Centre standalone elements on the shot's axis, or deliberately left-align the whole group. Per-shot `picture_off_centre` margins can be pinned by left-aligned captions and rails, so judge the subject itself at phone size.

Check text against the visible glyphs, not only CSS line boxes. A checkbox and its label can pass box-overlap checks while looking vertically misaligned. Inspect their optical centres at full size and phone size. Technical QA cannot certify this judgment.

At the ending, verify that the viewer can name who acted, what changed and what the result does not prove. If a question is spoken, it can serve as its own large caption rather than duplicating the same sentence in two places. Keep it inside the essential-content region, retain the specific context needed to answer, and give the brand credit its own clear space.

Inspect informational findings as well as errors/warnings. Check the full travel path of credits and wordmarks: clear endpoints do not excuse crossing a conclusion or caption in transit. Choose a clear path or reposition while invisible; do not waive the collision because it is brief.

## Generated-media inserts

Generated video is a controlled insert, not the default scene system.

- Use no more than one to three generated inserts in a 45–75 second Reel and normally keep each insert between two and five seconds.
- Give every insert one named job: establish a physical world, make scale tangible, take the viewer inside a mechanism, or show a counterfactual consequence. If the job is merely “look cinematic,” remove it.
- Begin from an approved first frame. Where continuity matters, approve an end frame and use first/last-frame generation or carry the previous final frame into the next shot.
- One clip gets one primary event and one camera move. State subject motion, camera motion, lighting continuity and the exact protected negative space in the generation brief.
- Keep all critical facts, numbers, quotations, labels, logos and captions as deterministic HyperFrames layers. Generated text is never evidence.
- Prefer a persistent environment that transforms over disconnected establishing shots. Generated inserts should hand off through a shared object, line, colour signal, camera direction or matched composition.
- Review the first frame, at least two midpoints and the final frame for anatomy, object identity, geometry, text artefacts, temporal drift, collisions and unintended brand marks.
- Reject clips whose spectacle makes the explanation harder to retell.

Generated media may briefly become full bleed for a deliberate “world turn.” Otherwise place it inside a designed Hourglass evidence window with the same grid, margins, caption protection and accent semantics as the rest of the composition.

## Promised viewpoint versus the actual image

Read each shot's landing frame as a stranger would: what are we close to, inside, following or seeing revealed? Compare that with the shot plan's `viewer_relationship` using `npm run viewpoint`. A closer view of the same diagram is the same relationship. When the image does not deliver the promise, build the view the story needs (a different set, eye level, the object in someone's hands) or honestly downgrade the promise to a stated hold. Record the verdict and what the image shows. An agent's verdict is recorded as the agent's, never as human approval.

## Review order

1. structural storyboard QA;
2. static contact sheet for layout and wrapping;
3. motion prototype for semantic clarity and fluidity;
4. targeted snapshots across every moving diagram's travel interval;
5. first/mid/end review and continuity review for every generated insert;
6. HyperFrames runtime, layout, motion and platform-zone checks;
7. human preview approval;
8. render.

## Phone-size illustration review

Inspect key diagrams at 360×640, as well as full resolution. Judge hierarchy, optical alignment, literal meaning and reading load separately from box-overlap checks. A simulated browser is a setting, not an excuse to spend most of the film on the same tiny window. Enlarge and isolate the active object, carry it into the next consequence and retire irrelevant interface chrome.

For each connector or metaphor, name the literal relationship before drawing it. Show both endpoints and the movement it explains. A floating rectangle, empty mini-window or broken tether fails if the viewer needs a commentary explaining what it stands for. Inspect the actual moving range, not only fixed timestamps; marks, brackets and intentional outlines can still obscure a key phrase or make an ambiguous diagram. A technical pass does not waive those issues.

## Moving data and label handoffs

A copied label must not slide over its readable source or another carrier label. Separate the carrier's motion from label visibility: offset the source and copy, or fade the source wording before its copy lifts; keep payload identity clear. If carriers converge, remove or reposition their labels before a collision and reveal destination wording after arrival. Restore source context when needed by the returning viewpoint. The field-transfer regression in the continuity study demonstrates this.

Review actual encoded frames at overlap warnings, including short transitions. Zero errors and passing unit tests do not justify overlapping readable words. Clip the illustrated world above the reserved caption field; this viewport is invisible and does not require a permanent panel. Source labels cease being essential after their story job ends; hide them deliberately before a reframe would crop them under platform controls.

## Readable evidence and provisional exports

Contact-sheet pages stay within 2048 pixels per side. Open **all** contact_sheets / sheets entries; singular contact_sheet / sheet is only page 1 for compatibility. Inspect important or flagged PNGs individually at phone scale. A giant scaled atlas is not evidence of readable typography or a delivered viewpoint. The viewpoint record includes the selected PNG and its SHA-256; source changes, changed selected frames, missing images and changed bytes invalidate its verdict. Operating agents complete this check internally and retain reviewer provenance; human creative judgment is separate.

For a voice-blocked provisional animation, `npm run render -- projects/SLUG --draft` produces draft-prefixed files after bounded sampling. Every registered event, caption seam and camera review time is explicitly retained; only extra automatic tween samples are capped at240 and omissions are reported by the renderer. This is sampled **draft** validation, not exhaustive coverage or a final pass. Normal check/render are unchanged and request all transition samples. Use real narration timings and full checks before presenting a narrated final review. Never silently promote a draft.

Before first capture, finish the source and media records, then freeze. New films cannot capture media with a missing/empty or mismatched-byte ledger. Scene handoffs should identify the destination when needed to follow the current sentence, rather than leave a blank label waiting for a later proper noun. Primary values and qualified claims must stay readable in wide orientation shots; scenery labels can retire as their role ends. After a substantive repair, reconcile BRIEF promises, the shot plan, captions, cover and actual build so old phrases such as “relight” do not survive when nothing was turned off.

## Inactive sets and type at transitions

A large shared world needs visibility windows for sets that are not part of the current camera path. Move-out-of-view is insufficient: a remote room can cross the caption/platform guard during another camera move, even when both settled frames look correct. Hide inactive sets, reveal them on their intended cut, and hide them on departure; preserve only the objects needed for a continuous handoff. Check mid-move frames as well as settled shots. Do not suppress the finding with an overlap exception.

Count-up numerals need a measured text box and a separate label zone. Serif font metrics can extend below the apparent baseline. Check the largest final number and an in-flight number at the actual camera scale; reserve the glyph box plus breathing space rather than relying on baseline distance.

## Phone-scale legibility and frame use (advisory)

`npm run frames` now samples every landing frame in a project-only browser and reports `legibility` in `frames.json`:
- **Small text:** visible essential text and captions whose rendered size is under 9 px on a 360-px-wide phone (27 px at 1080).
- **Low contrast:** edge-sampled contrast under 4.5:1.
- **Empty picture area:** the share of the protected picture area (inside the guards, above the caption band) that is plain canvas; frames over 0.6 are flagged.

These are heuristics. Moving objects passing behind a label can produce false contrast flags, and deliberate dark negative space counts as empty. Open the flagged frames and judge them; never enlarge or recolour only to silence the lint.

## Graphic occlusion is not caught automatically

`npm run check` measures text-on-text overlap and container overflow. It does not flag one graphic covering another, such as a featured object clipped by a crowd of repeated icons drawn on top of it. Look for this in the `--every 0.5` sheet at phone scale, and keep a clear zone or explicit layering around hero objects.


## Frame balance and text fit

The frame lint also reports two advisory findings:
- **`text_overflows_box`:** SVG text extends more than 3 px beyond the smallest panel `<rect>` that holds its start point. Owner review caught chat bubbles and an SMS link running past their boxes that the layout audit didn't flag.
- **`picture_off_centre`:** the outermost non-canvas columns leave left and right margins more than 16 px apart, measured on rows that aren't full-bleed scenery. An empty right-guard strip reads as accidental.

Both are heuristics. Inspect the flagged frames, and fix the layout rather than the measurement.
