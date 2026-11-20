# Engagement and conversion system

## Choose one job

Every post has one primary job:

- reach: earn watch time and a send/share;
- conversation: collect useful experiences, examples or disagreements;
- authority: give a decision-relevant insight to a professional audience;
- lead capture: deliver a relevant resource to an opted-in viewer;
- continuation: let the audience choose or anticipate the next story.

The CTA is optional in voiceover. Preserve a strong documentary ending when the action can live on the final card, caption or pinned comment.

## Build the reason to comment before the CTA

Do not confuse a question with an engagement strategy. Strong editorial posts often receive comments without asking because the story contains a proposition people want to support, dispute, correct or relate to.

Define one primary engagement trigger:

- **debate:** two defensible interpretations of the same evidence;
- **correction:** a familiar claim whose wording experts or locals will want to refine;
- **identity:** national, professional or generational pride without attacking a group;
- **personal stake:** money, work, home, status, access or a lived consequence;
- **expertise:** a precise gap that invites practitioners to add context;
- **humour:** an in-group observation that releases tension without trivialising the facts;
- **resource:** a concrete artifact that resolves curiosity the short video cannot.

Write the `commentable_proposition` as a statement before writing a prompt. Examples:

- “Australia invented Wi-Fi” is useful shorthand and technically misleading at the same time.
- A$430 million in licensing revenue can look like both a commercialisation success and evidence that the larger scaling opportunity went elsewhere.
- The most important Australian contribution was not “Wi-Fi”; it was a solution to the indoor multipath problem.

If the proposition is weak, fix the story. Do not compensate with “what do you think?”

## Use the least intrusive action

Choose the lowest-pressure ending that still serves the post:

1. no CTA; let the final idea land;
2. a caption or pinned observation that invites a natural reply;
3. one specific question that follows from unresolved tension in the story;
4. a relevant resource offer;
5. a commercial action only when the content has genuinely earned it.

Do not ask viewers to perform engagement for the account. Give them a reason to respond for themselves: correct a belief, add experience, challenge an interpretation, request evidence or shape a useful follow-up.

## CTA quality gate

Score each proposed CTA from 0–2 on:

1. direct relevance to the story;
2. genuine benefit to the viewer;
3. one clear action;
4. low friction;
5. usefulness of the response to future content or business learning;
6. fit with the destination platform.
7. naturalness when spoken by an informed person rather than a creator persona;
8. continuity with the exact thought or tension immediately before it.

Reject any CTA with a zero for relevance, benefit, platform fit, naturalness or continuity. Read it aloud after the ending. If it sounds like a separate social-media script, move it to the caption, rewrite it, or remove it. Prefer fewer meaningful replies over comments that merely repeat a keyword.

Reject stock phrases unless the context makes them unusually specific and honest:

- “thoughts?”;
- “agree or disagree?”;
- “follow for part two”;
- “tag someone who needs to see this”;
- “send this to someone who…”;
- “which one should we do next?” when no real options or production intent exist;
- branded or mysterious keywords that do not describe the promised asset.

## Story-specific endings (`ending_cta` in BRIEF.yaml)

Every film ends with an intentional ask that belongs to that film, never one stock line pasted onto every video. Record it in the brief's `ending_cta` block during the story-direction review:

- **`kind`** is one of:
  - `comment_prompt`: a real question the story raises;
  - `contact`: talk to Hourglass about the exact problem the film showed;
  - `resource`: a finished, tested asset;
  - `follow`: only when a planned follow-up exists;
  - `none`: only with a written `none_reason`.
- **`spoken_line` and `on_screen_line` may do different jobs.** For example, the voice closes with the Hourglass line and the screen carries the discussion prompt.
- **`connects_to`** names the hook, stake or question in this film that the ask answers. If you can't name one, the ask isn't earned yet.
- **Examples from the three example films:**

  | Film | Spoken | On screen |
  |---|---|---|
  | CommBank (journalism) | "What could your conversations teach you? Talk to Hourglass." | "Would you keep a scammer talking? Tell us below." (calls back to the opening call) |
  | Cadence (client) | "If your team still uses AI as a search box, talk to Hourglass." (calls back to the "search box" before-state) | Hourglass's published call offer |
  | Open Sauce (promotion) | "Which job would you turn into a skill first?" | The free resource and its address |

The quality gate above still applies. `npm run contract` warns when this block is missing, has no connection, uses a stock line ("follow for more", "link in bio", "thoughts?"…), or repeats a sibling project's line word for word. These are warnings, not taste judgments; a person decides whether the ask is earned.

## Response-design test

Do not judge a prompt by whether it sounds clever. Judge the response it is likely to produce.

A useful prompt should pass at least four of these five checks:

1. **Immediate answerability:** a relevant viewer can begin answering without research.
2. **Personal footing:** it invites a memory, experience, interpretation or informed disagreement—not a performance for the brand.
3. **Specificity:** it could not be pasted unchanged beneath an unrelated Reel.
4. **Reply potential:** Hourglass can respond with a useful fact, source, question or follow-up—not just “great point”.
5. **Editorial value:** the responses can expose confusion, surface expertise or improve the next story.

Prefer prompts that let someone answer naturally in one sentence. A longer, thoughtful reply should be possible, but never required. Do not ask viewers to prove intelligence, invent a “hardest question”, nominate from arbitrary options or speculate outside their knowledge.

Generate candidates from several grounded sources, then choose at most one explicit ask:

- **take a side:** a real tension with credible arguments on both sides;
- **correct the record:** invite knowledgeable viewers to identify what the shorthand leaves out;
- **personal consequence:** connect the story to money, work, place or lived experience;
- **in-group humour:** make the audience feel recognised without using a generic meme voice;
- **useful artifact:** offer a named resource with specific contents.

If none produces a prompt worth answering, publish without a question and use real unsolicited comments to shape the follow-up.

## Conversation prompts

Do not maintain a reusable library of debate questions. Stock prompts quickly sound like a growth template and make unrelated stories end in the same voice.

When a question is genuinely useful, derive it from the story's unresolved decision:

1. name the consequential choice, trade-off or disputed interpretation;
2. make sure at least two answers are defensible from the evidence;
3. phrase it as a normal sentence a knowledgeable person might actually say;
4. remove it if the preceding thesis already gives people enough to challenge.

Prefer a declarative close when it is stronger. For example, a post can end on the distinction between licensing success and company-building without asking the audience to grade Australia. A precise position often creates better disagreement than an artificial binary.

Only ask a question when the answer is something the audience can reasonably know, believe or have experienced. Avoid “Thoughts?”, “Agree?”, emoji polls, forced verdicts, in-group roll calls and requests to tag people. LinkedIn explicitly treats some artificial engagement prompts and repetitive interactions as spam or engagement bait.

## Comment-to-DM

Use this as an Instagram conversion mode, not an all-platform growth hack.

Prerequisites:

1. The content is useful without the resource.
2. The resource adds something the Reel could not contain: source map, annotated timeline, checklist, template, dataset or decision framework.
3. The resource exists, loads on mobile and has a recorded owner before the post is approved.
4. The keyword is short, literal and related to the asset. Prefer `sources`, `timeline` or `checklist` over a branded code word.
5. The flow is tested on the actual Hourglass professional account before posting.

Recommended flow:

`specific keyword comment → varied public acknowledgement → one private opening message → viewer taps/replies to opt in → resource delivery → optional one-question qualification → human handoff`

Name the artifact and the curiosity it resolves. “Guide”, “PDF” and “sources” are not enough on their own.

> We mapped the patent chain, company exit and licensing trail into a four-page Wi-Fi Case File. Comment `WIFI` if you want us to send it.

Do not disguise the automation, imply scarcity, or claim the viewer has joined a conversation before a person has replied.

Manychat’s current Instagram trigger documentation says the first private reply does not itself open the 24-hour messaging window; the user must interact with the message. It also notes that the same user’s repeated comment on one post does not retrigger the automation. Design and test around those limits.

Never use unapproved browser automation, mass follow-ups or an AI closer that continues without the user’s interaction. Do not activate a flow without explicit human approval.

## Value-asset gate

A lead magnet passes only when it is:

- narrower than a generic ebook;
- immediately useful;
- clearly connected to the story;
- fast to consume on mobile;
- honest about any later email or sales follow-up;
- attributable and source-checked where factual.

Good Hourglass examples include a one-page source timeline, an annotated “myth versus contribution” map, an AI implementation checklist, a decision tree or a curated reading pack. A transcript of the Reel is not enough.

Prefer two distinct resource families:

1. **Topic case file:** the evidence, timeline, system map, money trail and unresolved question behind a specific story. Use this for general audiences and topic enthusiasts.
2. **Build file:** the storyboard logic, animation recipe, prompts, timing map or reusable skill behind the production. Use this only when the audience is AI builders, creators or marketing operators, or when the post itself is about the making process.

Do not bundle a production resource into every journalism post. It dilutes the story and attracts a different audience. A case file may include a small “how we visualised it” appendix, but the core promise remains the topic.

A resource should contain a synthesis that is difficult to obtain from one search, be understandable in under five minutes, work on mobile, and remain useful without entering an email sequence.

## Community operation

- Reply to substantive comments while the post is active; use a real person or a human-approved draft.
- Turn recurring questions into the next content brief.
- Distinguish disagreement, correction, question, lead and abuse; do not send all five through one response.
- Record corrections in the claim ledger and update future versions.
- Buffer’s analysis of nearly two million posts found a consistent association between creator replies and higher engagement, while explicitly noting that the study is observational rather than causal.

## Measurement

Measure the job selected for the post, not vanity totals alone.

| Job | Primary measure | Downstream measure |
| --- | --- | --- |
| Reach | average watch time; completion | sends/shares per reach |
| Conversation | qualified comments | reply depth; reusable audience questions |
| Authority | qualified professional comments | profile/company visits; source clicks |
| Lead capture | DM opt-in or resource tap | asset completion; qualified reply; booked next step |
| Continuation | votes or next-story suggestions | follow-up episode watch time |

Record negative signals too: hides, spam complaints, unfollows, corrections and low-intent keyword comments. A high comment count with low opt-in or resource use is not a successful lead campaign.

## Initial experiment rule

Until Hourglass has its own baseline, do not run a lead-capture CTA in consecutive posts. Compare conversation, distribution, continuation and no-CTA endings before standardising a cadence. Change one variable at a time and review results after enough posts to avoid learning from one viral outlier.

## Current evidence base

- Buffer comment-reply analysis: https://buffer.com/resources/replying-to-comments-boosts-engagement/
- Buffer 2026 engagement study: https://buffer.com/resources/state-of-social-media-engagement-2026/
- Manychat Instagram comment trigger and limits: https://help.manychat.com/hc/en-us/articles/14281316989724-Instagram-Post-and-Reel-Comments-Trigger
- Manychat Meta-partner explanation: https://help.manychat.com/hc/en-us/articles/18624810395932-Is-Manychat-officially-approved-by-Meta
- LinkedIn 2026 feed changes: https://news.linkedin.com/2026/ImprovingTheFeed
