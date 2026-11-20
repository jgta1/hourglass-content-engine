# Caption and description system

Generate the post description from the approved story, claim ledger, platform job and any facts deliberately omitted from the video. The caption is a second editorial layer, not a transcript and not a compulsory CTA container.

## Default: TL;DR+

Use `editorial_expansion` unless the brief selects another mode. A TL;DR+ caption:

1. identifies the subject immediately in natural search language;
2. gives the accurate verdict or strongest implication;
3. adds at least one verified fact, consequence or counterpoint that the spoken video does not already explain;
4. ends on the story's tension, not a generic request for engagement;
5. includes human-readable sources where space and platform conventions permit.

The caption may reuse indispensable names, figures and the central claim. It must not walk through the same beats in the same order. Reject it if a viewer who watched the video learns nothing new from opening the description.

## Caption modes

- `editorial_expansion` — default for evidence-led stories; adds omitted context or a sharper implication.
- `search_description` — short, literal topic phrase plus the surprising verdict; suited to TikTok discovery.
- `founder_commentary` — connects the story to a specific operating, research or commercialisation lesson in Hourglass's voice.
- `debate_seed` — states two genuinely defensible positions without demanding an answer.
- `resource_offer` — explains a finished, useful asset and the least-friction way to access it. Disabled until the asset and delivery route are tested.

Do not stack modes. A resource post is not also a debate-bait post.

## Platform jobs

### Instagram

Write an editorial note rather than a second script.

- First line: a compact verdict, contradiction or implication that is not identical to the on-screen hook.
- Body: two to five short paragraphs. Add a number, actor, commercial outcome, disputed interpretation or other verified detail omitted from the video.
- Close: a memorable implication. An explicit question is optional and normally omitted.
- Sources: name the organisations or primary records in plain language; link through the bio, first comment or source page where direct caption links are impractical.
- Hashtags: zero to five specific topic or place labels. Never use a generic tag wall.
- Pinned comment: `null` by default. Pin a real viewer correction, useful source note or finished resource after publishing when that improves the thread.

Instagram leadership has identified average watch time, likes per reach and sends per reach as important signals. Optimise the story and caption for something a person would choose to send; do not reveal the tactic with a generic “send this to a friend”.

### TikTok

Make the description findable and quickly understood.

- Use the literal subject a viewer may search for, such as `Did Australia invent Wi-Fi?`, `CSIRO Wi-Fi patent`, or `Australian technology history`.
- Add one twist or qualification. Do not summarise the chronology.
- Keep the default to one or two readable sentences. Longer context belongs in a reply video, source page or case file.
- Use only directly relevant hashtags.
- Leave the pinned comment empty at publication unless it supplies a necessary correction or source. Prefer replying to an actual recurring question with a sourced video.

TikTok's Creator Search Insights exists to reveal topics people are actively searching for. Use it at topic selection and description drafting time; never stuff unrelated keywords into a caption.

### LinkedIn

Make the text useful even if the video is not played.

- Open with a specific professional thesis in Hourglass's real voice.
- Add two or three verified facts and the consequence for founders, researchers, investors, institutions or policy leaders.
- Do not paraphrase each video scene. Use the post to extend the argument.
- Close with the unresolved trade-off or strongest conclusion. A broad question such as “What do you think?” is not a strategy.
- Link or attach the sources or value asset when helpful. Prefer an ungated native document or direct source over keyword-comment capture.

LinkedIn explicitly favours authentic expertise and actionable insight, and warns against repetitive, generic, low-substance AI-assisted writing and automated engagement. Every draft therefore requires a human editorial approval and a named Hourglass perspective.

### X

Treat X as a research, distribution and conversation layer rather than a place to paste the Instagram caption.

- Lead with one clear thesis or surprising fact.
- Add one proof point, source link or visual.
- Sound human, specific and current; humour is optional and must fit the account.
- Ask a question or run a poll only when the answer changes the conversation.
- Use replies and quote posts to add evidence, context or a sharper perspective. Do not automate generic replies.

X's own community guidance recommends a human, conversational voice and questions only where they meaningfully spark conversation.

## Natural engagement hierarchy

Choose the first option that fits the story:

1. **No explicit CTA.** The thesis, identity stake, contradiction or useful finding is enough.
2. **Editorial continuation.** Offer a source, correction or next layer in a pinned comment after real audience behaviour appears.
3. **Specific social utility.** Suggest saving or sharing only when the post is genuinely reference-worthy or clearly useful to a named type of person.
4. **Resource offer.** Offer a finished, story-specific asset in plain language. State what is inside and how it helps.
5. **Direct question.** Ask only when multiple credible answers exist and the audience can answer without doing work for the brand.

Never append `Thoughts?`, `Agree?`, `Comment below`, `Tag someone`, `Follow for more`, or a binary verdict to an editorial story simply because a template expects a CTA.

## Resource language

Describe the resource before the mechanism:

> We mapped the patent chain, Radiata exit and licensing trail into a four-page Wi-Fi Case File. If you want the full version, it is available here: [destination].

If a tested Instagram comment-to-DM route is deliberately selected:

> We mapped the patent chain, Radiata exit and licensing trail into a four-page Wi-Fi Case File. Comment **WIFI** if you want us to send it.

The second version is a lead-capture experiment, not the default editorial close. Never promise the file before it exists.

## Automatic output contract

Generate both `CAPTIONS.md` for review and `captions.json` for tools. Each platform object contains:

- `mode`
- `first_line`
- `body`
- `pinned_comment` (`null` is valid and preferred when nothing earns the slot)
- `hashtags`
- `source_note`
- `visual_credits` (array; one human-readable credit per sourced or generated visual used in the video or cover)
- `resource_variant` (`null` until usable)
- `adds_beyond_video`
- `overlap_audit`
- `approval_status`

## De-duplication gate

Before presenting copy:

1. list the spoken video's six main beats;
2. list the caption's new information or interpretation;
3. reject a caption that paraphrases four or more consecutive video beats;
4. reject a first line identical to the cover or spoken hook unless exact repetition is necessary for search clarity;
5. require at least one verified addition for Instagram and at least one distinct professional implication for LinkedIn;
6. run a plain-language pass and remove template phrases, empty suspense and forced slang.

The final approval screen should show the caption beside the script summary and explicitly state what the caption adds.

## Visual-credit rule

Generate visual credits from `media-ledger.json`; do not type them from memory. Name the organisation, asset subject and date when known, and distinguish `official archive`, `licensed stock`, `public-domain`, `creator-supplied`, and `illustrative reconstruction`. If a platform description is too short for full links, keep a concise credit in the post and place the direct source URLs in the approved source page or factual reply. The cover specification must identify every visual asset it uses even when the cover itself does not display the credit.

## Evidence used for this system

- Instagram ranking signal reporting quoting Adam Mosseri on watch time, likes and sends: https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/
- TikTok Creator Search Insights: https://newsroom.tiktok.com/creator-search-insights?lang=en
- TikTok guidance on natural creator delivery, comments and keeping lengthy CTAs in the caption: https://ads.tiktok.com/business/creativecenter/quicktok/online/Spark-Ads-Creative-Playbook/pc/en
- LinkedIn on authentic expertise and actionable insight: https://www.linkedin.com/help/linkedin/answer/a7134086
- LinkedIn on repetitive, generic and low-substance AI-assisted content: https://www.linkedin.com/help/linkedin/answer/a1481496
- LinkedIn on authentic conversation and automated comments: https://news.linkedin.com/2026/authentic-content-and-conversations
- X community management guidance: https://business.x.com/en/basics/community-management
- Reference-account audit, 18 October 2026: recent high-performing Glasshouse Reels used declarative, source-dense descriptions without explicit CTAs. This is directional observation, not causal proof: https://www.instagram.com/glasshouse.aus/reels/

Recheck platform guidance every few months and whenever the platform materially changes discovery, descriptions or engagement policy.
