---
name: hourglass-content-engine
description: Research, script, package, produce, and quality-check evidence-led vertical videos for Hourglass AI across Instagram, TikTok, and LinkedIn. Use for new Hourglass organic-social stories, platform variants, engagement plans, lead-magnet campaigns, or revisions to this reusable video system; do not use for unrelated brand content or direct publishing.
---

# Hourglass Content Engine

Create a truthful, visually distinctive Reel that turns a surprising technology fact into a short editorial story. Match the system, not another creator's identity.

Load references only for the current stage. For ideas, read references/editorial-system.md. For script/story direction, add story-clarity-system.md and directing-rhythm-system.md. Before building, read production-contract.md, visual-motion-qa.md and brand-identity-system.md. For posting drafts, load platform-content-system.md and caption-description-system.md; use engagement-conversion-system.md only when considering an explicit ask/resource. For sound, read audio-music-system.md; choose each film's music from written criteria and a comparison of candidates (catalogue, newly registered with npm run music:register, or a platform sound planned for posting), not by default. For generated media, read immersive-generated-media-system.md. For orchestration or model routing, load the matching reference only when needed. Root CLAUDE.md and docs/VOICE-SETUP.md own setup and narrator identity; do not re-run intake or auditions from another skill.
Before writing or approving a script/storyboard, read [references/story-clarity-system.md](references/story-clarity-system.md). Use its first-listen and narration/picture checks within the existing story-direction review, especially after comprehension feedback. Include its line audit table for the full script in that review, and use its journalism shape for reported stories.

For review feedback, or changes to reusable rules, read [references/feedback-learning-system.md](references/feedback-learning-system.md). Record issue/retest evidence in `review-record.json`; use `scripts/review_gate.py` to check review completeness and file freshness. This helper does not generate or judge a film.

## Operating rules

- Use primary sources for the story's central factual claim. Add secondary sources only for context or audience language.
- Preserve nuance. A provocative hook may simplify the question, but the second beat must correct any likely misconception.
- Keep a claim ledger with the exact source, supported wording, and confidence. Never invent quotations, dates, metrics, or attribution.
- Keep a media ledger for every photograph, video still, generated reconstruction and cover asset. Never let a design label obscure a face or factual subject; reserve a separate credit/header rail.
- Treat virality as a storytelling constraint, not permission to overclaim.
- Give each post one primary job: reach, conversation, authority, lead capture, or series continuation. Do not ask for several actions at once.
- Group human review into idea, story direction and finished preview. Keep the underlying approvals separate in state, but do not turn each internal check or output file into another approval request. Use the feedback-learning reference to diagnose and retest failures before adding rules.
- Give each story one commentable proposition before writing a CTA: a defensible tension, trade-off, identity stake, expert disagreement or useful unresolved question. A CTA cannot rescue a story with nothing worth discussing.
- Make the CTA a consequence of the value delivered. Never append a generic “comment below” merely to manufacture engagement. No CTA is preferable to an unnatural one.
- Do not imitate Glasshouse branding, scripts, or assets. Reuse only the broad editorial grammar: curiosity gap, evidence, clean diagrams, documentary pacing, and a reflective final turn.
- Do not publish or render a final MP4 until the human approves the preview, unless they explicitly request an autonomous final render.

## Workflow

1. Define the audience, one primary content job, one desired audience action, and the practical value the viewer receives even if they never follow Hourglass.
2. Turn the topic into three truthful hooks. Prefer the hook with the strongest tension between common belief and documented reality.
3. Build the claim ledger and `SOURCES.md` before finalising the script.
4. Develop the ending’s meaning and evidence bridge in the brief before writing the complete script; follow story-clarity-system.md, and do not confuse the outcome with why it matters. Write a story at the shortest length that delivers the evidence; 45–75 seconds is a common example, not a minimum or padding target. Choose its causal spine rather than forcing every topic into the Wi-Fi origin sequence: an exchange, investigation, reversal or decision may suit better. The spoken beats must pass the plain-language chain in `editorial-system.md`. Before storyboarding, lock the poster frame, continuity object, motion route, energy curve and three to five picture-and-sound sync points from `directing-rhythm-system.md`.
5. Choose the engagement trigger and CTA after the story works. First test whether the post needs an explicit ask at all. Generate `CAPTIONS.md` and `captions.json` using the TL;DR+ rule: each description must add verified context or interpretation rather than replay the video. Produce Instagram, TikTok, LinkedIn and optional X wrappers with a platform-appropriate opening, close, description, optional pinned comment, cover and measurement target. The CTA should normally live outside the voiceover when a spoken ask would weaken the ending.
6. Plan the shots the causal story needs (no fixed count) as the spatial shot plan in `visual-story.json`: subject, the viewer's relationship to it, continuous action, visible state change, framing. First identify what the viewer can experience visually, then choose framing and handoffs using the story-specific immersion guidance in `directing-rhythm-system.md`. Give each shot one focal idea, one proof element, a source-action-outcome visual thesis, one explanatory verb, and establish-transform-land comprehension states. Make material human/tool assistance concrete. Build the hardest comprehension shot first; do not complete the whole film around an unproven mechanism.
7. Reuse the approved HyperFrames production components and brand assets, not the previous film's scenes. Preserve the current BRAND-LOCK.md: the approved dark canvas, paper as the material for documents (not a default stage), Instrument Serif display, Hanken Grotesk body, IBM Plex Mono labels, meaning-bearing green, safe caption band and deterministic animation. Only when it resolves a specific material uncertainty, propose a short motion test inside the existing story-direction review; do not create a fourth routine checkpoint or paid narration test by default. Include the locked voice only with provider-spend authorization. A static storyboard or passing technical checks is not proof of engagement; review the short test before committing to full narration and production.
8. Choose the media architecture before generating anything. Code illustration and purposeful animation are the default; add sourced or generated media when it performs a named editorial job better. Do not fill an image-generation percentage quota. One to three generated hero inserts may suit a 45–75second film; zero is valid. Preserve approved media when revising another stage.
9. Fill music-cue-sheet.json for this story before scoring or placing effects; read the audio reference for track variety, scoped approvals and selective micro-Foley. Prefer local transcription, story-selected/material-specific SFX, configurable narration, and vector/typographic scenes. When generated media earns a place, approve its anchor frame, continuity plan and cost estimate first; keep critical facts, labels and captions outside the generated pixels; log every asset and model invocation.
10. Generate captions from word timings, assemble the timeline, inject transitions, and run lint/check. Fix real errors rather than suppressing them.
11. Run `npm run frames` and production:audit --mix for frame-0 and before/during/after action frames, guard intrusion, early marks, actual opening words, placed audio and mix flags, then run structural QA, inspect one representative frame per scene, and review the start, midpoint and end of every generated insert and every new diagram or evidence-to-proof transformation. Then watch once at normal speed and record the three most consequential director notes. Fix those notes before presenting the preview, claim ledger, platform plan and CTA/value asset for approval.
12. Render only after approval. Always deliver an original-score master and a musicless narration/SFX master so platform-cleared music remains an optional posting-time choice.
13. Record review failures, targeted repairs and retests using `feedback-learning-system.md`. After posting, record retention, shares/sends, saves, qualified comments, DM opt-ins and downstream actions. Turn the best audience questions into candidate follow-up stories.

## Required outputs

- `BRIEF.yaml`, `SOURCES.md`, `SCRIPT.md`, and `STORYBOARD.md`, plus `visual-story.json` for the central explanation
- editable HyperFrames composition and local media
- word-timed captions and audio metadata
- contact sheet and passed QA report
- final MP4 only after the render gate
- `CAPTIONS.md`, `captions.json`, `COVER-SPEC.md`, cover image, source note, visual credits, brand lock, and asset-rights ledger
- platform approach, optional CTA/pinned comment, community notes and a measurement hypothesis within `CAPTIONS.md`; no separate platform/CTA files are required
- the promised value asset and tested delivery flow whenever lead capture is selected
- `music-cue-sheet.json` plus separate voice, SFX and score stems
- machine-readable `project-state.json` so Claude or another orchestrator can resume at the correct approval gate

When revising an existing film, treat its facts, timings, design system and scene files as the baseline. Make the smallest targeted change and rerun the preview checks.

Follow the central-proof, safe-motion and frozen-review controls in root CLAUDE.md. Never infer human approval.
