"""CommBank: plan shared by records and builder."""
SLUG = "commbank-scam-bots-r2"
TITLE = "The scammer was talking to an AI"
CHECKED = "2026-11-11"
CHECKED_TEXT = "11 November 2026"
FORBES = "https://www.forbes.com.au/covers/magazine/how-a-sydney-professor-built-an-ai-army-to-scam-the-scammers/"
CBA = "https://www.commbank.com.au/articles/newsroom/2025/06/apate-ai.html"
INDAILY = "https://www.indailyqld.com.au/news/business/2026/02/11/australias-biggest-bank-posts-5-billion-half-year-profit"

SOURCES = [
    {"id": "S01", "cite": f"Johanna Leggatt, 'How a Sydney professor built an AI army to scam the scammers', Forbes Australia, 19 October 2026. {FORBES}", "used": "C01–C03, C08, C09, C11", "type": "Secondary: magazine interview with the founder; company figures attributed"},
    {"id": "S02", "cite": f"CommBank Newsroom, 'CommBank harnesses near real-time, AI-powered intelligence to outsmart the scammers', 27 June 2025. {CBA}; press photo from the same release", "used": "C05–C07, C10, C12; Kaafar photo", "type": "Primary: the bank's own announcement, citing National Anti-Scam Centre data"},
    {"id": "S03", "cite": f"InDaily (AAP), 'Australia's biggest bank posts $5 billion half-year profit', 11 February 2026. {INDAILY}", "used": "C04", "type": "News report; CBA is Australia's largest bank by market capitalisation"},
]
LIMITS = [
    "The opening call, its timer and the caller cards are a reconstruction. Forbes reports Apate's record call at 2 hours 12 minutes at the time of its interview; no real recording is used.",
    "Figures about bots and call lengths come from Apate's founder via Forbes Australia. The diverted-calls figure and the near-real-time feed are CommBank's own statements (June 2025).",
    "'Phone calls are where scams cost Australians the most' is CommBank's summary of National Anti-Scam Centre data for 2024.",
    "Persona cards, links and account numbers on screen are invented and redacted examples, not real data.",
    "CommBank does not publish its methods, so the path from conversation to bank is drawn as a concept.",
    "The kicker and the closing line about AI that learns from conversations are Hourglass's interpretation, not statements by CommBank or Apate.",
    "Logos and the press photo identify the organisations and person discussed (editorial use). Hourglass is not affiliated with CommBank or Apate.",
]

def C(id, line, wording, src, exact, ver="attributed", cond=None):
    c = {"id": id, "script_line": line, "wording": wording, "source": src,
         "source_url": {"S01": FORBES, "S02": CBA, "S03": INDAILY}.get(src, "editorial"),
         "exact_source_text": exact, "verification": ver,
         "confidence": "attributed_to_source" if ver == "attributed" else ("confirmed" if ver == "supported" else "editorial"),
         "event_status": "not_applicable"}
    if cond: c["script_condition"] = cond
    return c

CLAIMS = [
    C("C01", 1, "Apate's voice bots often keep scammers on the line for more than two hours; the record at the time of the interview was two hours and 12 minutes.", "S01", "It's not unusual for Apate.ai voice bots to keep scammers on the line for more than two hours, with the record at two hours and 12 minutes", cond="The opening call is a labelled reconstruction of a record-length call."),
    C("C02", 2, "Apate runs more than 200,000 bots.", "S01", "as we evolved to more than 200,000 bots, now they just have ID numbers"),
    C("C03", 2, "Apate is a Sydney company founded by Macquarie University professor Dali Kaafar.", "S01", "How a Sydney professor built an AI army to scam the scammers"),
    C("C04", 2, "Commonwealth Bank is Australia's biggest bank.", "S03", "Australia's biggest bank posts $5 billion half-year profit", ver="supported"),
    C("C05", 2, "Commonwealth Bank was Apate's first customer.", "S01", "Commonwealth Bank was the company's first customer"),
    C("C06", 3, "In 2024, phone scams accounted for the highest overall financial losses, according to National Anti-Scam Centre data cited by CommBank.", "S02", "In 2024, phone scams accounted for the highest overall financial losses"),
    C("C07", 3, "Scammers are increasingly using AI to refine their tactics.", "S02", "As cybercriminals increasingly leverage AI to refine their tactics"),
    C("C08", 4, "Kaafar took a scam call at a family picnic and kept the scammer talking for 44 minutes, then set out to build a fleet of AI agents to do it.", "S01", "those are 44 minutes of your own life that you will never get back"),
    C("C09", 5, "Apate's bots have their own phone numbers, personalities and pet peeves, and some use Australian slang.", "S01", "they have personalities, PayIDs and pet peeves"),
    C("C10", 5, "CommBank says hundreds of thousands of scam calls have been diverted to the bots.", "S02", "This has seen hundreds of thousands of scam calls diverted to bots", cond="Say 'says'; June 2025 figure."),
    C("C11", 6, "Bot conversations yield scammer tactics, phishing links and mule bank accounts.", "S01", "gathering details of scammer impersonation tactics, phishing URLs, mule bank accounts and crypto wallets"),
    C("C12", 6, "CommBank feeds the intelligence into its scam systems in near real time to generate alerts and blocks for customers.", "S02", "intelligence gathered helping to generate near real-time alerts and blocks to protect CommBank customers"),
    C("C13", 7, "The scammer's own conversation becomes the evidence the bank uses (Hourglass's reading of C11–C12).", "editorial", "Hourglass interpretation", ver="interpretation"),
    C("C14", 8, "Useful AI learns from every conversation and acts on it (Hourglass's view).", "editorial", "Hourglass interpretation", ver="interpretation"),
]

BRIEF = {
    "topic": "CommBank sends scam calls to Apate's AI bots, which keep scammers talking and collect the evidence the bank uses to warn customers and block scams",
    "audience": "Curious operators and business leaders at 20–100-person Australian companies; wider technology viewers are welcome",
    "desired_response": "comment",
    "content_job": "authority",
    "story_type": "journalism",
    "viewer_value": "A reported Australian AI story that answers one question (why would a bank want scammers on the phone for longer?) and leaves one transferable idea: useful AI learns from every conversation and acts on it.",
    "cta_required": True,
    "cta_naturalness_notes": "Spoken close names Hourglass once after the meaning lands; the on-screen prompt calls back to the opening call.",
    "engagement_trigger": "A scammer spends two hours twelve minutes trying to scam an AI; the bank's reason is not the wasted time.",
    "commentable_proposition": "Would you keep a scammer talking, or hang up?",
    "credible_counterposition": "Official advice is to hang up; bots only help a bank that can act on what they learn. CommBank does not publish what the bots have saved.",
    "caption_mode": "editorial_expansion",
    "caption_require_new_information": True,
    "caption_first_line_must_differ_from_hook": True,
    "caption_outputs": ["CAPTIONS.md", "captions.json"],
    "media_sourcing": {"primary_source_search_required": True, "generated_fallback_allowed": False, "media_source_ledger": "media-ledger.json", "visual_credits_required": True,
                       "notes": "Real media: CommBank press photo (Kaafar crop, credited), CommBank and Apate logos (editorial identification), Unsplash photo of a person on a phone (Unsplash License). Everything else is code illustration."},
    "cover": {"output": "COVER-SPEC.md", "visual_asset_ids": [], "source_credit_ids": ["S01", "S02"], "brand_lock": "hourglass_official_wordmark"},
    "engagement_risk_limit": "Investigative, not sensational: never imply the bots end scams or caused any fall in losses; keep company figures attributed; never mock scam victims.",
    "platforms": ["instagram", "tiktok", "linkedin"],
    "target_duration_sec": 92,
    "directing": {
        "poster_frame": "The call card flipping to 'AI' while the timer reads 2:12:00",
        "first_complete_idea_by_sec": 4,
        "hardest_comprehension_shot": "the turn: the link and account lifting out of the conversation into the bank's systems",
        "continuity_object": "the opening call card, which returns as stamped evidence",
        "motion_route": "hybrid",
        "peak_moment": "But for the bank, wasting their time isn't the prize",
        "planned_stop": "silence before the kicker",
        "energy_curve": ["tense open", "pull back to scale", "question", "human origin", "build", "turn", "resolution", "quiet meaning"],
        "sync_points": ["card flips on 'AI'", "CommBank mark lands on 'CommBank'", "timer settles on 44:00", "cut and hit on 'But'", "BLOCKED on 'block'"],
    },
    "tone": ["investigative", "intelligent", "restrained"],
    "story_family": "investigation",
    "story_hypothesis": "Stakes before the question make keeping scammers on the line feel like a contradiction; the answer (evidence, not wasted time) pays it off.",
    "story_clarity": {
        "governing_question": "Why would a bank want scammers on the phone for longer?",
        "plain_language_retelling": "A Sydney company, Apate, runs 200,000 AI bots that pretend to be Australians. CommBank, its first customer, diverts scam calls to them. The bots keep scammers talking, but the real value is what the scammer reveals: fake links and the accounts the money goes to. CommBank feeds that into its scam systems in near real time to warn customers and block scams.",
        "actors_and_stable_names": ["the scammer", "Apate (the company) and its bots", "CommBank (the bank)", "Professor Dali Kaafar (Apate's founder)", "customers"],
        "essential_context_before_action": ["phone calls are where scams cost Australians the most", "scammers use AI to refine tactics"],
        "terms_to_explain_before_use": ["mule account is shown as 'the account the money is meant to land in'"],
        "likely_confusion_points": ["who runs the bots (Apate) versus who uses the intelligence (CommBank)"],
        "first_listen_review": "pending",
        "ending": {
            "documented_outcome": "CommBank says scam calls are diverted to Apate's bots and the intelligence feeds its scam systems in near real time, generating alerts and blocks.",
            "higher_level_meaning": "The value of the AI is not the conversation itself but learning from every conversation and acting on it.",
            "evidence_bridge": "The bot records fake links and mule accounts (Forbes); CommBank feeds them into its systems to warn and block (CommBank).",
            "viewer_relevance": "Every business has conversations it could learn from; Hourglass helps businesses use AI that way.",
            "source_and_scope_limit": "CommBank does not publish its methods or a savings figure; company figures are attributed.",
            "opening_payoff": "The opening call returns: the scammer thought they were running a con, but they were handing the bank the evidence.",
        },
    },
    "ending_cta": {
        "kind": "comment_prompt",
        "spoken_line": "What could your conversations teach you? Talk to Hourglass.",
        "on_screen_line": "Would you keep a scammer talking? Tell us below.",
        "connects_to": "the opening scam call and the governing question about keeping scammers on the phone",
        "none_reason": None,
    },
    "must_include": ["attribution for every company figure", "reconstruction label on the opening call", "not-affiliated note in captions"],
    "must_avoid": ["claims that bots reduced national scam losses", "real links, numbers or accounts", "the 2027 law line and the 'doesn't say' line cut in review"],
    "voice": {"route": "house_preset", "consent_or_licence_id": None},
    "music": {"mode": "story_selected", "recognition_priority": "medium", "licensed_asset_id": "resonance"},
}

BEATS = [
    {"id": "call-to-block", "role": "central_proof", "kind": "state_change", "source_claims": ["C11", "C12"],
     "viewer_understanding": "The scammer's own conversation becomes evidence: the fake link and the account the money is meant to land in are lifted out and fed into CommBank's scam systems, which warn customers and block the scam.",
     "original_meaning": "Inside the call, the scammer sends a payment request with a link and an account, exactly what would hurt a real victim.",
     "changed_meaning": "The link and account lift out of the conversation as tagged evidence and travel into the bank's scam systems in near real time.",
     "consequence": "On a customer's phone, the same link triggers a warning and the payment to that account is blocked.",
     "factual_limit": "Illustrative, redacted link and account. CommBank does not share specific methods; intelligence types are from Forbes; alerts and blocks are CommBank's general statement.",
     "states": [
         {"role": "evidence", "visible_state": "the scammer's payment request in the bot conversation, with a link and an account", "event_id": "ev-scam-message", "visible_label": "What the scammer sends"},
         {"role": "interpretation", "visible_state": "the link and account lift out as evidence chips and slide into the bank's scam systems", "event_id": "ev-intel-wire", "visible_label": "Evidence, in near real time"},
         {"role": "consequence", "visible_state": "a customer's phone shows a scam warning and the payment is stamped BLOCKED", "event_id": "ev-customer-warning", "visible_label": "Warned · blocked"},
     ]},
    {"id": "stakes-question", "role": "context", "kind": "state_change", "source_claims": ["C06", "C07"],
     "viewer_understanding": "Phone calls are where Australians lose the most to scams, so keeping scammers on the phone looks backwards.",
     "original_meaning": "A real person on a phone call: the place scams cost most.",
     "changed_meaning": "The call bar keeps stretching instead of ending: the bank wants these calls longer.",
     "consequence": "The question the film answers.",
     "factual_limit": "CommBank's summary of NASC 2024 data; photo is a stock image, not a scam victim.",
     "states": [
         {"role": "before", "visible_state": "a person on a phone with 'Phone calls · biggest scam losses (2024)'", "event_id": "ev-stakes"},
         {"role": "after", "visible_state": "the hang-up button slides away and the call bar keeps stretching", "event_id": "ev-question"},
     ]},
]

# Camera plan. Sets: A call (1100,800) · B Apate/CommBank (3300,800) · C stakes (1100,2700) · D Kaafar (3300,2700)
# E personas/junction (1100,4600) · F conversation (3300,4600) → bank/customer (3300,6500) · G meaning (1100,6500) · H end (5500,800)
SHOTS = [
    {"id": "S1", "subject": "a live scam call: the scammer's side and the 'victim' card", "relationship": "listening in on the line, close", "action": "the scammer's waveform pulses; the reconstructed call timer ticks to 2:12:00", "visible_state": "a call that has run over two hours", "label": "RECONSTRUCTION · RECORD CALL 2 H 12 MIN (FORBES)", "camera": ("cut", (1100, 800), 1.0, "ev-open"), "reason": "open on the scene and the stake in one frame"},
    {"id": "S2", "subject": "the 'victim' card", "relationship": "pushing in on the person being scammed", "action": "the card flips from a friendly Australian to 'AI'", "visible_state": "the victim is an AI", "label": "AI", "camera": ("move", (1210, 760), 1.18, "ev-hook-ai", 1.4), "reason": "push in on the reveal"},
    {"id": "S3", "subject": "Apate's fleet of bot handsets", "relationship": "facing one bot handset under Apate's logo", "action": "one handset multiplies into a field; Apate's logo and 200,000+ land; CommBank's mark lands as first customer", "visible_state": "a company of 200,000 bots, and its first customer is CommBank", "label": "200,000+ bots · first customer: CommBank", "camera": ("cut", (3300, 800), 1.15, "ev-fleet"), "reason": "answer 'whose AI?' with the company and the bank"},
    {"id": "S4", "subject": "the whole fleet and the CommBank mark", "relationship": "rising above the field", "action": "the field fills out ring by ring as the camera rises", "visible_state": "scale", "camera": ("move", (3300, 820), 0.92, "ev-fleet-scale", 1.6), "reason": "scale is the point"},
    {"id": "S5", "subject": "a real person on a phone call", "relationship": "close on someone taking a call", "action": "a red scam tag pulses over the call; 'AI refines tactics' glitches in", "visible_state": "phone calls are where scams cost most", "label": "Phone calls · biggest scam losses (2024)", "camera": ("cut", (1100, 2700), 1.0, "ev-stakes"), "reason": "ground the stakes in a real person"},
    {"id": "S6", "subject": "the call bar and hang-up button", "relationship": "pushing in on the call controls", "action": "the hang-up button slides away and the call bar keeps stretching", "visible_state": "the bank wants the call longer", "camera": ("move", (1100, 2900), 1.12, "ev-question", 1.2), "reason": "make the question a visible contradiction"},
    {"id": "S7", "subject": "Professor Dali Kaafar and the picnic call", "relationship": "beside him, then into the memory", "action": "press photo with name strip; the picnic phone's timer runs to 44:00", "visible_state": "one man kept a scammer talking for 44 minutes", "label": "44:00", "camera": ("cut", (3300, 2700), 1.0, "ev-kaafar"), "reason": "a human origin for the method"},
    {"id": "S8", "subject": "the picnic phone becoming many", "relationship": "pulling back as one phone becomes many", "action": "the phone copies outward into a grid on 'at scale'", "visible_state": "AI could do it at scale", "camera": ("move", (3300, 2760), 0.85, "ev-scale", 1.4), "reason": "the idea scales in front of the viewer"},
    {"id": "S9", "subject": "persona cards for three bots", "relationship": "facing three persona cards", "action": "cards deal in: number, personality, slang", "visible_state": "each bot plays a different Australian", "label": "Illustrative personas", "camera": ("cut", (1100, 4600), 1.0, "ev-personas"), "reason": "show what makes a bot believable"},
    {"id": "S10", "subject": "scam calls at a network junction", "relationship": "looking down on the junction", "action": "red scam calls head toward customers; the switch flips and they bend into the bots", "visible_state": "calls diverted to bots", "label": "Hundreds of thousands diverted (CommBank)", "camera": ("move", (1100, 4760), 0.9, "ev-junction", 1.2), "reason": "follow the calls to the diversion"},
    {"id": "S11", "subject": "inside one bot conversation", "relationship": "reading over the bot's shoulder", "action": "the scammer's payment request arrives; the link and the account are flagged", "visible_state": "the scammer gives away evidence", "label": "Fake link · the account the money lands in", "camera": ("cut", (3300, 4600), 1.05, "ev-turn"), "reason": "the central proof needs to be readable"},
    {"id": "S12", "subject": "the evidence travelling into the bank and out to a customer", "relationship": "riding the wire down into the bank", "action": "chips slide into CommBank's scam systems; a customer's phone shows a warning and BLOCKED", "visible_state": "evidence becomes protection", "label": "Warned · blocked", "camera": ("move", (3300, 6420), 1.0, "ev-intel-wire", 1.8), "reason": "follow the same evidence to its consequence"},
    {"id": "S13", "subject": "the opening call, reframed", "relationship": "back on the line, close", "action": "the call card is stamped EVIDENCE: 1 link, 1 account", "visible_state": "the con became evidence", "camera": ("cut", (1100, 800), 1.05, "ev-callback"), "reason": "the kicker reframes the opening scene"},
    {"id": "S14", "subject": "a loop: conversation, learn, act", "relationship": "facing the loop", "action": "a pulse travels around conversation → learn → act", "visible_state": "AI that learns from every conversation and acts on it", "camera": ("cut", (1100, 6500), 1.0, "ev-meaning"), "reason": "the wider point as one simple object"},
    {"id": "S15", "subject": "the Hourglass end card", "relationship": "clean field after the story resolves", "action": "wordmark, the discussion prompt and credits settle", "visible_state": "Would you keep a scammer talking?", "camera": ("cut", (5500, 800), 1.0, "ev-endcard"), "reason": "separate brand field clear of the guards"},
]

MUSIC = {
    "status": "selected",
    "story_emotion": "tense investigation: a quiet threat at the open, rising curiosity, a hard turn, then calm resolve",
    "musical_character": "sparse electronic pulse under speech; drops out for the kicker and returns for the meaning",
    "track_id": "resonance",
    "fit_reason": 'A steady electronic pulse supports the investigation.',
    "credit_required": "'Resonance' by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au",
}
SOUND = {
    "principle": "Restrained drama for a reported story: low pulse, two hits, one riser and a drop-out; small physical cues only where an object visibly acts.",
    "families_chosen": ["drama: pulse under the opening call, impact on the AI reveal and on the turn, riser into the turn", "interface: soft arrival for the CommBank mark and the customer warning; switch click on diversion", "counter: the picnic timer settling on 44:00", "stamp: BLOCKED and EVIDENCE"],
    "silent_actions": ["camera moves and cuts", "captions", "persona cards dealing", "the fleet multiplying (music carries it)", "the loop"],
    "no_sfx_reason": None,
}
def S(id, ev, material, sync, file, reason, recipe, seed, dur, peak):
    return {"id": id, "visible_action_id": ev, "material": material, "sync_point": sync, "file": f"assets/audio/sfx/{file}", "reason": reason, "recipe": recipe, "seed": seed, "duration": dur, "peak_dbfs": peak}
SFX = [
    S("sfx-pulse", "ev-open", "low heartbeat pulses under the live call", "the call opens", "pulse-open-v1.wav", "tension before any words", "pulse", 3, 3.2, -20),
    S("sfx-hit-ai", "ev-hook-ai", "sub-bass hit", "the victim card flips to AI", "hit-ai-v1.wav", "the reveal is the hook", "impact", 5, 1.6, -15),
    S("sfx-cba-mark", "ev-cba-mark", "soft arrival", "CommBank's mark lands", "cba-mark-v2.wav", "the second reveal: who the customer is", "ui_arrive", 8, 0.16, -20),
    S("sfx-timer-44", "ev-picnic-44", "call timer digits settling", "the picnic timer lands on 44:00", "timer-44-v1.wav", "makes 44 minutes concrete", "counter", 11, 0.6, -26),
    S("sfx-divert", "ev-divert", "a call-line switch clicking over", "the switch flips the calls to the bots", "divert-v1.wav", "diversion is a physical switch", "ui_latch", 21, 0.18, -24),
    S("sfx-riser", "ev-build", "tension rising into the turn", "the junction quickens before the turn", "riser-turn-v1.wav", "lift into the turn", "riser", 13, 2.2, -21),
    S("sfx-hit-turn", "ev-turn", "sub-bass hit", "cut into the conversation on 'But'", "hit-turn-v1.wav", "marks the turn", "impact", 17, 1.6, -17),
    S("sfx-flag-link", "ev-link-flag", "highlighter swipe", "the fake link is flagged", "flag-link-v1.wav", "the evidence is marked", "highlighter", 31, 0.26, -27),
    S("sfx-flag-acct", "ev-account-flag", "highlighter swipe", "the account is flagged", "flag-acct-v1.wav", "the evidence is marked", "highlighter", 33, 0.26, -27),
    S("sfx-warn", "ev-customer-warning", "soft alert arrival", "the warning card lands on the customer's phone", "warn-v1.wav", "the protection reaches a person", "ui_arrive", 41, 0.16, -24),
    S("sfx-block", "ev-blocked", "rubber stamp", "BLOCKED stamps on the payment", "block-v1.wav", "the consequence lands", "rubber_stamp", 43, 0.4, -20),
    S("sfx-block-hit", "ev-blocked", "low hit under the stamp", "BLOCKED stamps on the payment", "block-hit-v1.wav", "the resolution of the question", "impact", 47, 1.2, -22),
    S("sfx-evidence", "ev-evidence-stamp", "rubber stamp", "the opening call is stamped EVIDENCE", "evidence-stamp-v1.wav", "the kicker reframes the call", "rubber_stamp", 53, 0.4, -21),
]

AUDIT = [
    ("1", "\"A scammer spent two hours and twelve minutes… was an AI.\"", "Lede: scene and reversal", "Whose AI (2); the con becoming evidence (7)", "—", "Therefore: whose AI is it?"),
    ("2", "\"…bots run by Apate… first customer… CommBank.\"", "Who", "The question (3); the bank's use (6)", "Whose AI", "But: why would a bank want this?"),
    ("3", "\"Phone calls are where scams cost Australians the most… So why would a bank want scammers on the phone for longer?\"", "Stakes, then the governing question", "The answer (6); 'tactics' sets up 'as tactics change' (6)", "—", "Therefore: where the idea came from"),
    ("4", "\"The idea began at a family picnic… at scale?\"", "Mechanism: origin", "The fleet (5)", "Why keeping scammers talking is the method", "Therefore: bots built to keep them talking"),
    ("5", "\"Each bot plays a different Australian… diverted to them.\"", "Mechanism and scale", "The turn (6)", "'At scale' (4)", "But: the time isn't the prize"),
    ("6", "\"But for the bank, wasting their time isn't the prize… block those scams…\"", "Turn and answer", "The kicker (7)", "The question (3)", "Therefore: reframe the opening"),
    ("7", "\"The scammer thinks they're running a con…\"", "Kicker", "The wider point (8)", "The opening call (1)", "Therefore: what it means beyond banking"),
    ("8", "\"AI that doesn't just answer… Talk to Hourglass.\"", "Meaning and ask", "—", "The whole answer", "—"),
]


# Scene and sound settings
SOUND = dict(SOUND, principle="Restrained drama for a reported story, plus quiet material micro-sounds on the actions that carry meaning; decorative motion and camera drift stay silent.",
             families_chosen=SOUND["families_chosen"] + ["micro: soft pops for cards and labels arriving, air passes for travelling objects, tick runs for sequences, graphite for the loop drawing"])
SFX += [
    S("sfx-hero", "ev-fleet", "soft arrival", "the first bot handset appears", "hero-v1.wav", "the subject arrives", "soft_pop", 101, 0.12, -24),
    S("sfx-rings", "ev-fleet-scale", "a run of soft taps", "rings of handsets fill out", "rings-v1.wav", "scale builds audibly", "tick_run", 102, 1.4, -25),
    S("sfx-sydney", "ev-apate-sydney", "soft tap", "the Apate · Sydney tag lands", "sydney-v1.wav", "a fact arrives", "soft_pop", 103, 0.12, -25),
    S("sfx-first-cust", "ev-first-customer", "soft tap", "FIRST CUSTOMER lands", "first-cust-v1.wav", "sets up the bank", "soft_pop", 104, 0.12, -24),
    S("sfx-glitch", "ev-ai-tactics", "digital flicker", "the AI tactics plate glitches in", "glitch-v1.wav", "the AI threat is felt", "pen_ticks", 105, 0.3, -24),
    S("sfx-callctl", "ev-callctl", "soft arrival", "the call controls appear", "callctl-v1.wav", "the question's object arrives", "soft_pop", 106, 0.12, -24),
    S("sfx-hangup", "ev-hangup-away", "air pass", "the hang-up button slides away", "hangup-v1.wav", "the contradiction moves", "air_pass", 107, 0.45, -24),
    S("sfx-name", "ev-kaafar-name", "soft tap", "the name strip lands", "name-v1.wav", "introduces the person", "soft_pop", 108, 0.12, -25),
    S("sfx-grid", "ev-scale-grid", "a run of soft taps", "the picnic phone copies outward", "grid-v1.wav", "one becomes many", "tick_run", 109, 0.9, -25),
    S("sfx-deal", "ev-personas", "cards sliding", "persona cards deal in", "deal-v1.wav", "the bots arrive", "paper_slide", 110, 0.38, -24),
    S("sfx-slang", "ev-persona-slang", "soft tap", "the slang lines land", "slang-v1.wav", "the believable detail", "soft_pop", 111, 0.12, -25),
    S("sfx-waste", "ev-waste-strike", "a strike-through", "TIME WASTED is struck out", "waste-v1.wav", "the turn is visible", "highlighter", 112, 0.26, -23),
    S("sfx-msg1", "ev-scam-message", "message arrival", "the payment request arrives", "msg1-v1.wav", "the evidence enters", "ui_arrive", 113, 0.16, -23),
    S("sfx-msg2", "ev-account-message", "message arrival", "the account details arrive", "msg2-v1.wav", "the evidence enters", "ui_arrive", 114, 0.16, -23),
    S("sfx-travel", "ev-intel-wire", "air pass", "the evidence chips travel down the wire", "travel-v1.wav", "the evidence moves to the bank", "air_pass", 115, 1.5, -23),
    S("sfx-absorb", "ev-systems", "soft arrival", "the chips settle into the scam systems", "absorb-v1.wav", "the evidence lands", "soft_pop", 116, 0.12, -23),
    S("sfx-pattern", "ev-tactics-change", "soft tap", "NEW PATTERN ADDED", "pattern-v1.wav", "the system learns", "soft_pop", 117, 0.12, -24),
    S("sfx-answer", "ev-answer", "soft tap", "the ANSWER pill appears", "answer-v2.wav", "the old model", "soft_pop", 118, 0.12, -22),
    S("sfx-learn", "ev-learns", "graphite line", "the loop draws to LEARN", "learn-v1.wav", "the loop forms", "graphite", 119, 0.5, -25),
    S("sfx-act", "ev-acts", "graphite line", "the loop closes on ACT", "act-v1.wav", "the loop completes", "graphite", 120, 0.5, -25),
]


# Scene and sound settings
MUSIC = dict(MUSIC, track_id="nightfall", story_emotion="mystery with technological drive: a quiet, uneasy open that builds through the turn into a resolved, purposeful close", musical_character="piano and solo strings over rhythmic electronic synths and pads (from 1:40 of the track, so the film starts in the mystery and reaches the build at the turn)", fit_reason="Owner review (13 Nov 2026): the score was hard to hear and should feel more like mystery and technology, in the spirit of The Social Network's piano-over-electronics score. That score can't be bundled (no sync/master licence); Nightfall is the closest CC-BY match in the composer's library. Selection hypothesis: not listened to by the agent.",
             history_note="The example films use different scores.",
             acquisition="npm run music:fetch -- nightfall (CC-BY 4.0, composer's site, hash-verified)",
             credit_required="'Nightfall' by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au",
             recognisable_reference="The Social Network (Reznor/Ross) is the owner's reference. It is not bundled; if wanted, it may be added at posting time only from the platform's licensed library for the Hourglass business account, using the musicless render.")

# ---- music decision with criteria, comparison and platform-sound plan (pack rule, 15 Nov 2026)
MUSIC = dict(MUSIC, route="catalogue (newly registered 13 Nov 2026)", track_offset_sec=100.0,
  criteria={"story_emotion": "mystery and unease at the open, tension through the investigation, resolve at the close",
            "energy_arc": "quiet open under the hook; build from the stakes into the turn ('But for the bank'); drop out for the kicker; return under the meaning",
            "genre_and_texture": "sparse piano and strings over dark, pulsing electronics: mystery plus technology",
            "reference_tracks": ["The Social Network score (Trent Reznor & Atticus Ross)"],
            "recognisability": "high is desirable on Instagram/TikTok; master must stand alone",
            "must_avoid": ["trailer bombast", "bright corporate pop", "anything competing with the narration"]},
  candidates_considered=[
    {"track_id": "nightfall", "route": "catalogue", "verdict": "chosen: piano and strings over rhythmic electronics, builds to a dramatic close; closest licensed match to the reference"},
    {"track_id": "intervention", "route": "catalogue", "verdict": "dark thriller piano with the right mystery, but too little technological drive for the build into the turn"},
    {"track_id": "resonance", "route": "catalogue", "verdict": "electronic tension without the mystery; owner found it hard to hear and not the right vibe"},
    {"track_id": "machina", "route": "catalogue", "verdict": "glitchy and technological but lighter; better fit for the Open Sauce promotion"}],
  platform_sound={"wanted": True, "reference": "The Social Network score (Reznor/Ross): 'Hand Covers Bruise' for the open, or 'In Motion' for drive",
    "search_terms": ["The Social Network", "Hand Covers Bruise", "In Motion Trent Reznor", "dark piano tension"],
    "placement": "from the start, about 10-13 dB under the narration; fade under the kicker if the editor allows",
    "base_render": "renders/musicless.mp4", "clearance": "Only if offered in the platform's commercial/licensed library for the Hourglass business account; selected and posted by a person. LinkedIn uses the original-score master.",
    "fallback_master_track_id": "nightfall"})
