# Directing and rhythm system

Use this before storyboarding or revising a film that feels technically correct but unengaging.

## Director decision

Write one sentence containing:

- the single idea the viewer should repeat afterward;
- the brand personality for this story;
- the chosen material mix;
- the motion route: continuous, montage or hybrid.

For Hourglass, default to precise, premium and investigative rather than loud, playful or template-like. The design system may repeat; the film's central object and motion metaphor must come from the story.

## Poster and hook

Develop a standalone cover and a motion opening together; they may use different crops or wording for their different jobs. The opening picture and spoken words together must make the situation and audience relevance apparent within the first three seconds at a natural pace. Do not reserve the reason to care for the later reveal, or certify a long line from its final words. The first action should expose the relevant tension, not merely draw decorative lines. Apply the opening-unit test in `story-clarity-system.md`; measured performance still needs review.

The first frame is already part of the hook. An opening that names the brand and then explains loses the viewer. The Open Sauce opening instead leads with value ("Clients pay us thousands…"), puts the money on screen as it is spoken and makes the contrast happen as an action (price tags tearing off, FREE landing) with sound from frame zero. Treat these as defaults for a promotional or explainer opening, not a template:

- Lead with the stake the viewer feels (money, risk, time or a surprising fact). A company or product name alone is not a reason to keep watching.
- Frame 0 should already show the subject, dimmed or in motion, and the words should be on screen. Do not open on an empty frame that reveals later.
- The spoken contrast should be visible as an action landing on its word, with a matching sound, and not only as a caption.
- Bed, motion and first effect all begin by 0.3 s. A long music fade-in reads as dead air.

## Continuity object

Choose a recognisable story object or action that can carry the argument: the actual evidence object, a tool in someone's hands, a signal, packet, component, vehicle or exchange (a document only when the story is about one). It should change meaning or state as the story develops. Continuity can pass through a match cut, viewpoint change, repeated geometry, a returned object or an action completed in the next shot. It does not require the same DOM object, layout or actor chart to remain visible throughout.

## Shot grammar, not a permanent dashboard

Before animation, describe each shot's viewer question, main action, framing and handoff. Change the viewpoint when the story moves between actions or participants: a control close-up can pull back into a workspace, then enter the correspondence or mechanism. Use cuts and reframes that reveal new information, not camera movement added to hide a static layout.

Keep only the explanatory layers needed now. A workflow chart may suit a mechanism, but should not become permanent navigation behind every subsequent claim. Avoid a recurring stack of large headline + evidence card + tiny actor diagram + subtitles when those layers merely repeat one another. Let the evidence or illustration own the shot; captions can carry the spoken detail without a second competing headline.

Keep the material language consistent across shot sizes: palette, stroke/fill treatment, typography and evidence conventions. Fine-line drawing is one technique, not the only permitted animation. A selective fill, meaningful click, physical transfer, viewport move or controlled cut can explain an action more clearly than another traced line. For a new full film, review the sequence as a contact sheet and in motion; different text inside an unchanged layout is not meaningful shot variety.

## Story-specific immersion

Before choosing visual components, identify what the viewer could experience rather than read: making a request, entering a workspace, following a signal, examining evidence or watching an object change hands. Choose the viewpoint that makes that action understandable, then carry a recognisable object or consequence into the next shot. Use a fresh viewpoint when it reveals a missing participant or changes the meaning of the action. Do not impose the CAPTCHA film's laptop, chat or shot count on a different topic.

Atmosphere is part of immersion: a static flat field behind cards reads as a slide. A shared scenery layer can give depth without competing with the evidence. Examples are a slow breathing glow, faint drifting particles, a little film grain and a vignette, all marked `data-hg-layer="scenery"` with no text. Fill the essential region (about 150–1150 px down the frame) with the shot's subject, and do not leave the picture in the top half above an empty band. The frames legibility pass reports `picture_area_mostly_empty` for this. Keep one music bed at a constant level unless a listener has approved a deliberate cut. The contract warns `music_bed_gap` / `music_level_step` (owner review, 16 Nov 2026: "comes in and cuts out").

Show material human or tool assistance as concrete operations with named actors, not just an abstract caveat: who supplied access, suggested a route, operated the interface or passed information between participants? Give the operation enough spoken and visual time to understand. An icon or passive label is insufficient when removing that assistance would change the viewer's interpretation of the central claim.

If the exact historical image or interface is unavailable, distinguish an illustrative mechanism from source evidence. Do not invent the original test contents or show a modern interface as a historical screenshot. Record what is unknown and label the reconstruction where a viewer could otherwise mistake it for evidence.

## Earned ending

Resolve the opening action, then show why the documented outcome matters beyond this incident. Use the brief’s evidence bridge and viewer relevance to carry the original action into its consequence; a quote or result card alone may leave that meaning implicit. Decide afterward whether a viewer has something worthwhile to answer. A question should attach to the specific exchange or decision the viewer has just understood; keep its referent visible or recall it briefly. Do not use an abstract slogan, an artificial binary or a logo-only hold to substitute for the conclusion. Allow enough time to read the ending after narration finishes. A discreet “A story by” credit may accompany the locked wordmark without competing with the conclusion; it is attribution, not protection against reposting.

## Energy curve

Describe energy on a 0–10 scale in story stretches, not every second. A useful investigative shape is:

1. immediate hook;
2. controlled build;
3. short evidence or mechanism burst around the middle;
4. strongest proof after the burst;
5. restrained landing on the final correction.

Rhythm comes from meaningful contrast in shot scale, speed, density, camera behaviour or audio texture. Use those changes to clarify story turns. Avoid resetting the camera, labels and mechanism simultaneously while the narrator introduces an unfamiliar idea. A comprehension hold can keep motion alive without adding new information; do not force a visual reset at every section boundary.

## Sync points

Before animation or music, name three to five moments that picture and sound must land together:

- hook;
- story turn;
- optional 0.5–1.2 second stop;
- proof or reveal;
- final brand or thesis landing.

Sound effects belong to these semantic landings and to a small number of necessary micro-actions. Passive drift, captions and decorative movement remain silent.

## Hardest shot first

Identify the shot most likely to fail silent comprehension. Build it at full resolution before the remaining film. It passes only when a muted viewer can identify source, action and outcome without narration. This prevents polishing five easy scenes around one broken explanation.

## Director review

Technical checks are necessary but not sufficient. Before picture approval:

1. inspect frame 0 and the first second after every cut;
2. inspect the start, midpoint and landing of every diagram;
3. watch once at normal speed without pausing;
4. write the three most consequential notes only;
5. fix those notes and repeat the normal-speed watch.

Do not create another visual variant unless it changes motion language, story structure or material architecture. Small styling differences should be decided by the director and implemented once.

## Method provenance

This system adapts relevant directing principles from the MIT-licensed Huashu Motion project—particularly its poster-frame, motion-language, energy-curve, hardest-shot-first and normal-speed review practices—into the existing Hourglass and HyperFrames workflow. Huashu Motion remains an optional reference, not a required renderer: https://github.com/alchaincyf/huashu-motion

## Spatial shot plan (contract 4)

Write the plan in visual-story.json before animating and show it in the story-direction review. For each shot: the subject (a thing in the story world, not a card), the viewer's relationship to it (close to it, inside the place where it is used, following it, seeing a missing participant revealed), the continuous action it performs, what visibly changes (a nonverbal state is valid; a label is optional), the handoff, and the framing with a reason tied to that action. A stated hold is valid; there is no shot count or movement quota.

People, not furniture: when the story is about a team, show the people acting, not empty desks or icons. An opening that starts on what the company owns or makes can travel into the place where those people work, as in the Cadence film: the property pipeline, an office building rising, its windows opening onto 36 people whose screens light as they start using AI, then one worker seen over the shoulder, buried in work and typing into an AI box that answers with a list of links. A logo shown over busy motion needs a quiet field: a soft fade behind it, and nothing moving through it.

Why the camera is checked: labelled states, guard metrics and card helpers all tend to reward a fixed document pane, and a promised push-in can be dropped without anyone noticing. So the plan is compared with the built `#world` camera (`npm run shots`). That check proves the framing was built, not that it is good. A larger zoom on the same cards is not a new shot: change what the viewer is close to or following. A moving camera over one overhead surface (a desk, an open book, a dashboard) is still a flat surface. Distinct illustrative sets joined by object/action match cuts are valid: for example a readable document detail, the details travelling into and out of a tool, the evidence object alone on the dark field, the same object carried into the interpretation, and the outcome arriving where it was used.
