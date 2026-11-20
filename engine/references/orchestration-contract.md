# Orchestration contract

This pack is designed to run cleanly in Claude Code and remains portable because its state, briefs, prompts and gates are ordinary Markdown, YAML and local commands. The orchestrator manages files, approvals and routing; HyperFrames remains the deterministic production layer.

## State machine

`idea → evidence → value → script → platform plan → storyboard → voice → word alignment → build → mix → finished preview → render → delivery → learning`

Prototype the hardest visual mechanism during story direction when needed, then produce the full timed film after narration exists. Story order precedes wording; spoken performance precedes final shot timing. If the script changes after recording, return to the script/voice stage and regenerate or re-record within authorisation before retiming. Never animate a new script against the previous film's word clock.

Every stage writes its artifacts before advancing. Group human decisions into three reviews: idea; story direction (script/storyboard/platform approach and any needed dry-read/hardest-shot test); finished preview (picture/narration/mix/ending and delivery-render decision). Keep the underlying fields separate. A locked voice identity does not need another identity audition for each story; new performance is judged in the relevant combined review. Rejection returns to the owning stage without deleting approved upstream work. See `feedback-learning-system.md` for this loop and the handover test.

When engagement is uncertain, use a short opening or hardest-shot test in the story-direction review. When the concern is whole-story comprehension, a complete dry read may be the smaller and more useful test. Avoid automatically buying both an opening take and full take. Work within the existing authorisation/budget; a limited test is not permission for unlimited narration generations. Qualified praise with a material unresolved issue keeps the affected decision open. Record authorisation separately from quality acceptance.

## Required state file

Maintain `project-state.json` with:

```json
{
  "project_id": null,
  "topic": null,
  "current_stage": "idea",
  "content_job": "reach",
  "viewer_value": null,
  "caption_system": "tldr_plus",
  "caption_mode": "editorial_expansion",
  "explicit_cta_default": false,
  "approved": {
    "idea": false,
    "evidence": false,
    "value": false,
    "script": false,
    "platform_plan": false,
    "storyboard": false,
    "picture": false,
    "voice": false,
    "mix": false,
    "render": false
  },
  "music_mode": "original",
  "platforms": [
    "instagram",
    "tiktok",
    "linkedin"
  ],
  "cta_by_platform": {},
  "value_asset": null,
  "artifacts": {},
  "qa": {},
  "manual_interventions": []
}
```

The orchestrator may read and update this file, create local artifacts, run approved checks and prepare previews. It may not infer a missing approval or expand authorisation for publishing, messaging automation, provider spending, voice cloning or uploading recordings. Existing explicit authorisation remains valid within its scope; do not request it again merely because the stage changed.

## Claude operating pattern

- The root `CLAUDE.md` is the entrypoint and names the source files, commands and approval boundaries.
- Use the brief and `project-state.json` as the resume context instead of pasting the whole prior conversation.
- Separate evidence extraction, editorial selection, build and visual critique into distinct passes so one pass does not silently approve its own work.
- At `platform plan`, generate both `CAPTIONS.md` and `captions.json`. Run the caption overlap audit against the chosen spoken story beats and allow `pinned_comment: null` when no comment earns the slot.
- Use headless or automated execution only for deterministic local work after inputs are approved. Publishing, paid generation, external messaging and activation remain explicit human actions.

Only pass approved facts and the minimum necessary files between stages. The final model does not need the whole research transcript.

## Failure policy

- A factual conflict returns to `evidence`.
- A weak viewer benefit or forced CTA returns to `value`.
- An unclear hook or script returns to `script`.
- A generic cross-post or platform-policy mismatch returns to `platform plan`.
- A silent-frame or overlap failure returns to `storyboard` or `build`.
- A robotic narrator returns to `voice`; never hide it with processing.
- A poor mix returns to `mix`; never redesign approved picture to solve audio.
- A failed render returns to `render`; never bypass validation.

## Final proving run

To prove the workflow, start from a clean copy in a fresh agent context with a new selected topic. The human should only need to select/supply the idea, configure their credentials and approve the three review groups. The workflow is proven only when that run succeeds, produces usable deliverables and platform variants, and repeated interventions have a tested repair. Use `review-record.json` and `scripts/review_gate.py check PROJECT --gate handover`; missing evidence remains pending. Passing the helper only verifies declared review records and file freshness; it is not a substitute for executing the fresh run.
