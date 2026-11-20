"""Write platform captions, cover spec and brand lock for the three revision-2 films."""
import json, os
PACK = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))

FILMS = {
 "commbank-scam-bots-r2": {
  "title": "The scammer was talking to an AI",
  "music": ("Nightfall", "https://www.scottbuckley.com.au/library/nightfall/"),
  "sources": "CommBank Newsroom, 27 June 2025 (https://www.commbank.com.au/articles/newsroom/2025/06/apate-ai.html); Forbes Australia, 19 October 2026 (https://www.forbes.com.au/covers/magazine/how-a-sydney-professor-built-an-ai-army-to-scam-the-scammers/); ASIC, Scams Prevention Framework (https://www.asic.gov.au/regulatory-resources/scams/scams-prevention-framework); InDaily (AAP), 11 February 2026",
  "credits": ["Kaafar photo: CommBank press photo (27 Jun 2025), cropped", "Person on a phone: Unsplash, photo by Vitaly Gariev", "CommBank and Apate logos identify the companies discussed; Hourglass is not affiliated with either", "Call, personas, chat, bank systems and customer phone: illustration (Hourglass), not real calls, data or CommBank screens"],
  "platforms": {
   "instagram": {"first_line": "Australia's biggest bank sends scam calls to 200,000 AI bots. Here's why it wants them to keep talking.",
     "body": "Apate started with about 200 named personas. There are now so many bots they just have ID numbers.\n\nThe timing matters too. From 31 March 2027, Australia's Scams Prevention Framework will require banks, telcos and digital platforms to prevent, detect and disrupt scams, not only respond to them. Evidence gathered in near real time is one way to do that.\n\nWould you keep a scammer talking, or hang up? Tell us below.\n\nHourglass isn't affiliated with CommBank or Apate. Sources: CommBank Newsroom (Jun 2025); Forbes Australia (Oct 2026); ASIC.",
     "hashtags": ["#AI", "#scams", "#australianbusiness"], "adds_beyond_video": ["~200 named personas became ID numbers", "Scams Prevention Framework duties from 31 March 2027"]},
   "tiktok": {"first_line": "This scammer spent 2 hours 12 minutes trying to scam an AI.",
     "body": "The bank's real prize isn't the wasted time. It's the evidence. Would you keep a scammer talking?",
     "hashtags": ["#AI", "#scams"], "adds_beyond_video": []},
   "linkedin": {"first_line": "The interesting part of CommBank's scam bots isn't the bots.",
     "body": "Apate.ai runs more than 200,000 AI personas that keep scammers on the phone. CommBank, its first customer, says hundreds of thousands of scam calls have been diverted to them.\n\nThe value is what happens next: the fake links and mule accounts the scammer reveals go into CommBank's scam systems in near real time, so the bank can warn customers and block scams as tactics change.\n\nFrom 31 March 2027, the Scams Prevention Framework will require banks to prevent, detect and disrupt scams. Learning from every conversation is how you do that at scale.\n\nMost businesses have conversations they never learn from: sales calls, support tickets, complaints. Which ones would you start with?\n\nSources: CommBank Newsroom, 27 Jun 2025; Forbes Australia, 19 Oct 2026; ASIC. Hourglass is not affiliated with CommBank or Apate.",
     "hashtags": [], "adds_beyond_video": ["Scams Prevention Framework", "the business pattern"]},
  },
  "cover": {"headline": "The scammer was talking to an AI.", "t": 6.9, "image": "Rings of bot handsets, 200,000+ AI bots answering scam calls, around one scammer in red.", "made": "Designed artwork in the film's palette and type, built in `renders/cover/index.html`"},
 },
 "cadence-ai-native-r2": {
  "title": "Here's exactly what Hourglass did",
  "music": ("Life in Silico", "https://www.scottbuckley.com.au/library/life-in-silico/"),
  "sources": "Hourglass AI, 'How Cadence cut its client presentation time by 50%' (https://thehourglass.ai/results/cadence-property-group), retrieved 9 November 2026",
  "credits": ["All picture: illustration (Hourglass), not Cadence's systems or staff", "Quotes and estimates from Cadence staff as published by Hourglass"],
  "platforms": {
   "instagram": {"first_line": "Seven weeks from five AI users to staff building their own tools. The order mattered.",
     "body": "1. One job first: the assistants' inboxes. Labels only until they were right, then drafts. It never sends or deletes, and it checks the inbox every five minutes.\n2. A company brain that reads SharePoint and email, backed up to Cadence's own GitHub. 24 people used it in one week.\n3. Shared skills for real jobs, like sign-off sheets and drawdown notices.\n4. Training, with a working session every fortnight.\n\nThe team named its own AI leads the Claude Lords.\n\nStill using AI as a search box? Book a 30-minute call at thehourglass.ai: we'll find the 3 jobs eating your team's week.",
     "hashtags": ["#AI", "#AIadoption", "#australianbusiness"], "adds_beyond_video": ["checks every five minutes", "24 brain users in one week", "Claude Lords"]},
   "tiktok": {"first_line": "How a 36-person property firm went from AI as a search box to building its own tools.",
     "body": "Four steps, seven weeks. Which step would your team need first?",
     "hashtags": ["#AI", "#business"], "adds_beyond_video": []},
   "linkedin": {"first_line": "Most AI rollouts start with a big system. Cadence started with one inbox.",
     "body": "Cadence Property Group: 36 people, a $1bn pipeline, and in their own words, 'we're not software engineers'.\n\nWhat we did, in order: one careful job (email sorting that labels and drafts but never sends), then shared foundations (a company brain backed up to Cadence's own GitHub, and shared skills), then teaching (a working session every fortnight).\n\nSeven weeks after kickoff most of the office used AI, and people with no coding background were building their own tools. Their operations manager puts presentations at half the time, at least.\n\nThe operations manager's advice: 'This space moves so fast, you need to have someone in your corner.'\n\nIf that's your team, book a 30-minute call: we'll find the 3 jobs eating your team's week.",
     "hashtags": [], "adds_beyond_video": ["the order of work as a method"]},
  },
  "cover": {"headline": "Search box to builders in 7 weeks.", "t": 12.6, "image": "Inside the Cadence office: 36 people at their screens, most lit green with AI, tool badges popping above them."},
  "consent": "Do not publish until Cadence Property Group confirms consent to this film.",
 },
 "open-sauce-skills-r3": {
  "title": "Hourglass is giving its AI skills away",
  "music": ("Machina", "https://www.scottbuckley.com.au/library/machina/"),
  "sources": "thehourglass.ai/open-sauce (retrieved 9 November 2026); thehourglass.ai/skills (retrieved 10 November 2026); 'What's a skill?' playbook (4 November 2026)",
  "credits": ["All picture: illustration (Hourglass); examples are not real outputs or companies", "Claude and ChatGPT marks (Wikimedia Commons) identify the products; Hourglass is not affiliated with Anthropic or OpenAI"],
  "platforms": {
   "instagram": {"first_line": "The AI skills our clients pay us to set up, free. Here's what's in the box.",
     "body": "Funnel teardown · Interview me · Sound less like AI · Quick-fire questions · Board review panel · Skill maker · Consume · Tutor · Eval gates · Skills usage · Getting started tour.\n\nThey add to Claude, ChatGPT, Codex, Cursor and most other AI apps in about two minutes. The skills need a work email; the playbooks are free to read with no sign-up.\n\nWhich job would you turn into a skill first? Tell us below. Everything is at thehourglass.ai/open-sauce.",
     "hashtags": ["#AI", "#claude", "#chatgpt", "#productivity"], "adds_beyond_video": ["all eleven skill names", "works in Codex, Cursor and other apps", "playbooks need no sign-up"]},
   "tiktok": {"first_line": "Stop re-explaining the same job to AI.",
     "body": "11 free AI skills from Hourglass. Which job would you turn into a skill first?",
     "hashtags": ["#AI", "#productivity"], "adds_beyond_video": []},
   "linkedin": {"first_line": "We're giving away the AI skills we run Hourglass on.",
     "body": "A skill is written instructions your AI follows to do one job your way, every time. It's the difference between a great answer once and the same great answer every week.\n\nAI Open Sauce has eleven of ours, from the work we've done at more than 20 companies: a funnel teardown for competitor research, a skill that strips the AI giveaways out of drafts, and the skill maker, which turns a job your team repeats into its own skill.\n\nNo code, about two minutes to add to Claude or ChatGPT, free with a work email.\n\nWhich weekly job would you turn into a skill first?",
     "hashtags": [], "adds_beyond_video": ["origin in client work"]},
  },
  "cover": {"headline": "The AI skills clients pay for. Free.", "t": 6.8, "image": "The invoice for 'AI skills setup', amounts blurred, stamped FREE in green."},
 },
}

import copy, sys
_r4 = copy.deepcopy(FILMS["open-sauce-skills-r3"])
_r4["title"] = "The AI skills clients pay us thousands for, now free"
_r4["platforms"]["instagram"]["first_line"] = "Clients pay us thousands to set these AI skills up. We just made them free."
_r4["platforms"]["tiktok"]["first_line"] = "The AI skills clients pay us thousands for. Now free."
_r4["platforms"]["tiktok"]["body"] = "11 skills plus playbooks, built from AI work at 20+ companies. Which job would you turn into a skill first?"
_r4["platforms"]["linkedin"]["first_line"] = "We're giving away the AI skills clients pay us thousands to set up."
_r4["cover"] = {"headline": "Clients pay thousands. Yours, for free.", "t": 7.4, "image": "Six of the company's skill cards lit green, price tags torn away, a large FREE stamp across them and 'AI Open Sauce' beneath."}
FILMS["open-sauce-skills-r4"] = _r4
ONLY = sys.argv[1:] or list(FILMS)

for slug, F in FILMS.items():
    if slug not in ONLY: continue
    d = os.path.join(PACK, "projects", slug)
    mname, murl = F["music"]
    music = f"*Music: '{mname}' by Scott Buckley, CC-BY 4.0. {murl} · https://creativecommons.org/licenses/by/4.0/*"
    md = [f"# Platform captions · {F['title']} (drafts)\n", "Drafts for review. They add context rather than repeat the narration. Publishing and platform music selection stay human-operated.\n"]
    if F.get("consent"):
        md.append(f"> **Hold:** {F['consent']}\n")
    out = {"project_id": slug, "candidate": slug.rsplit("-", 1)[-1], "platforms": {}}
    for plat, P in F["platforms"].items():
        md.append(f"## {plat.capitalize()}\n\n**{P['first_line']}**\n\n{P['body']}\n")
        if P["hashtags"]:
            md.append("Hashtags: " + " ".join(P["hashtags"]) + "\n")
        md.append(music + "\n")
        out["platforms"][plat] = {"mode": "editorial_expansion", "first_line": P["first_line"], "body": P["body"], "pinned_comment": None, "hashtags": P["hashtags"],
                                  "source_note": F["sources"], "visual_credits": F["credits"], "resource_variant": None, "adds_beyond_video": P["adds_beyond_video"]}
    md.append(f"## Sources\n\n{F['sources']}\n")
    md.append("## Visual credits\n\n" + "\n".join(f"- {c}" for c in F["credits"]) + "\n")
    open(os.path.join(d, "CAPTIONS.md"), "w").write("\n".join(md))
    json.dump(out, open(os.path.join(d, "captions.json"), "w"), indent=1, ensure_ascii=False)
    C = F["cover"]
    made = C.get("made") or f"Captured from the film's own frame at {C['t']} s with captions and rails hidden"
    open(os.path.join(d, "COVER-SPEC.md"), "w").write(f"""# Cover spec · {slug} · revision 2

- **Headline:** "{C['headline']}" (Instrument Serif, warm paper on ink). It differs from the spoken hook and the caption first lines.
- **Image:** {C['image']} {made}; not a screenshot of any real system.
- **Crops:** 9:16 master; 4:5 crop (1080×1350, offset per film) keeps the headline and the subject inside it.
- **Brand:** `hourglass ai` wordmark, one colour, under the headline (see `BRAND-LOCK.md`).
- **Output:** `cover.png` (1080×1920) and `cover-4x5.png`, rendered from `renders/cover/index.html` (kept out of the film's review fingerprint).
- **Approval:** pending, reviewed with the finished preview.
""")
    third = ("CommBank and Apate.ai logos appear once each to identify the companies discussed (editorial use, not affiliation); the Kaafar photo is CommBank's press photo, credited." if slug.startswith("commbank") else "None. Product and company names appear as plain text only.")
    open(os.path.join(d, "BRAND-LOCK.md"), "w").write(f"""# Brand lock · {slug}

Official reference: https://thehourglass.ai/ (text checked November 2026).

- **Mark:** lowercase `hourglass ai` in Instrument Serif, one colour; a local typographic reconstruction, not a supplied official asset, with no invented symbol. It appears once, on the end card, in its own field.
- **Palette:** ink canvas `#0A1412`–`#0B1513`, paper `#F1ECE2`/`#F7F6F2` for documents and cards, signal green `#10A37F` (`#5FD3AE` for light text, `#0B6B53` on paper). Green means the thing that works or protects; amber `#E0A43A` marks pressure or a highlight; red `#E5484D` marks the scam side only.
- **Type:** Instrument Serif (display), Hanken Grotesk (captions, body), IBM Plex Mono (source rails, labels).
- **Captions:** word-synced (`HG.wordCaption`): unspoken words dim, each word lights on the narrator's real start time.
- **Third-party marks:** {third}
- **Evidence honesty:** every scene carries a source or illustration rail; quotes and figures are attributed in `claims.json`.
""")
    print(slug, "deliverable texts written")
