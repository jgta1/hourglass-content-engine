# Feedback, transfer testing and readiness

Use when reviewing a film, revising the engine's guidance or deciding whether the workflow is ready to run unsupervised. The purpose is to improve output with less repeated supervision. Reuse the three creative reviews below; internal evidence fields are not extra meetings.

## One loop for every story

1. **Capture the failure.** Record the viewer's observation, source and first confusing moment or timestamp when available. Separate the observation from the proposed explanation. “Hard to follow” is evidence of a problem; “the voice is too fast” is a hypothesis until the script and edit have been inspected.
2. **Locate the owner.** Route to facts, story, storyboard, narration, picture, mix or setup. Fix order/attribution/idea density before assuming the cure is slower speech or more motion. Keep accepted work outside that stage stable.
3. **Make one consequential change set.** State what should become easier to understand and why. Prefer a causal rewrite or corrected interaction over several cosmetic variants. Keep the previous candidate for comparison.
4. **Retest the failure.** Use the same comprehension question, actual normal-speed clip or relevant endpoint/mix check. During system validation or after comprehension feedback, ask an unfamiliar listener for their own retelling before explaining the intended story. Record what they actually understood. Routine accepted films do not need another external reviewer merely to satisfy a paperwork count. Tool results and agent critique do not stand in for listener evidence.
5. **Test transfer.** If the fix suggests a reusable rule, exercise it on a different story structure. Keep a source/correctness/framework requirement firm when evidence warrants it; keep an editorial heuristic provisional until its use improves another output. Do not universalise one story's word count, number of shots, CTA, metaphor or pause schedule.
6. **Keep or simplify.** Record whether the repair helped, failed or remains untested. Edit the existing owning reference; remove or reconcile the old conflicting instruction. Avoid appending every critique as a new universal rule.

Track these in the project's `review-record.json`: `feedback` contains observed failures; `rule_trials` contains transferable hypotheses and results. `checks` records the candidate's current evidence. Use `assets/templates/review-record.json` or initialise it with `scripts/review_gate.py`. Keep each record brief and omit unnecessary personal details.

A check marked `pass` names the reviewer/type, describes the evidence, and lists the reviewed `subjects` as relative paths with SHA-256 fingerprints. Human judgments use `reviewer_type: human` or `user_relayed_human`; tool measurements use `tool`. A blocking feedback entry names its `blocking_gates` (`story`, `preview`, `handover`). To close it, record `status: resolved` and `resolution` with a description in `evidence` and the relevant `check_ids`. Those checks must still be current. Merely typing “resolved” does not close the loop.

## Three reviews, separate decisions underneath

- **Idea:** choose/supply the topic, honest hook and viewer value.
- **Story direction:** script, proposed picture sequence and platform approach together. Include a complete dry read or hardest-shot test when that is the cheapest way to resolve uncertainty. Reuse the locked voice identity; do not restart auditions on every story. A new performance is heard in this or the finished-preview review as appropriate.
- **Finished preview:** picture, narration, mix, ending and posting package together. Record their decisions separately so a sound correction does not reopen approved facts or picture without cause. This response can also authorise the delivery renders.

Produce concrete artifacts before requesting the relevant decision. Respect existing authorisation for reversible work and bounded provider use; these groups do not add new permission requirements. Clarify only missing consequential decisions. Never infer full acceptance from qualified praise accompanied by a material unresolved issue.

## The minimum useful test set

Exercise different cognitive jobs, not the same film with different nouns:

- **Discovery/origin:** can a viewer explain the contribution and its limits without attributing the whole invention to one person?
- **Exchange/decision:** can a viewer track who asked, who acted, who helped and what the result establishes?
- **Mechanism/trade-off:** can a viewer explain what changed and what caused it, without needing the full narration to decode the drawing?

The Wi-Fi and CAPTCHA projects supply two development examples, not a blind generalisation result. Before calling the system plug and play, run one selected unseen topic from a clean copy in a fresh agent context. Do not keep commissioning full films to test every small wording edit; a script/read, difficult shot or corrected clip can be enough for the specific issue. An unvoiced storyboard cannot establish delivery pace or sound quality.

When testing a new editorial rule, freeze one common brief and the first complete script/storyboard candidates for several different story structures before receiving case-specific corrections. Assess the actual openings without their explanatory pitches. Record whether each establishes the situation, audience stake, truthful tension and a story-specific payoff. A research reversal, product closure and invention/adoption story are one useful mix, not a compulsory topic list. Keep agent self-audit separate from owner/listener responses and distinguish a same-context demonstration from a fresh-context test. `engine/evaluations/stakes-transfer-2026-10-29.md` contains the first demonstration and its unresolved risks; it is not an accepted template to copy scene for scene.

## Bound the work

Use one consolidated corrective round as the initial target. If the same major failure returns, diagnose the system before adding another full render. Change the owning instruction, component or provider route, then test that change at the smallest useful scale. For a comprehension failure in the picture, first try changing what the subject does, where it is, or the viewer's relationship to it before adding text, labels or cards; a label requirement is not the default repair. This is a production convention, not a performance benchmark or a ban on user-authorised further revisions. Minor taste differences can be recorded as accepted trade-offs; comprehension or factual failures stay explicit.

## A readiness decision with evidence

From the pack root, run `python3 engine/scripts/review_gate.py check PROJECT --gate story|preview|handover`. It reads explicit decisions and verifies that the reviewed files still match their recorded SHA-256 fingerprints. Changed dependencies make that check stale; unrelated accepted work remains current. The command does not judge taste, truth, virality or whether a human report is authentic. It prevents missing/failed reviews or changed files from silently becoming a pass.

`story` requires supported facts, first-listen comprehension and a reviewed storyboard. `preview` adds picture, narration, mix and full technical evidence. `handover` (the final gate) also requires actual delivery files, portable setup, a tested provider route and a fresh-context proving run. A passed native image check is not a full-film technical pass.

The workflow is ready to run unsupervised when the example films are accepted, a fresh run succeeds with the person only making the approval decisions, dependencies and provider permissions work in the account being used, and the delivery opens from a clean copy. Record time, paid calls/cost, manual interventions and unresolved items; do not promise a saving without the observed run. Do not put secrets, account sessions or a local-only voice dependency into the repository as if another installation could reuse them.

Until then, describe it as supervised, not fully automated. Publishing and external sending remain separate actions.
