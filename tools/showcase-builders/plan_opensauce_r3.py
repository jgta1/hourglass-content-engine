"""Open Sauce skills (production plan): plan shared by records and builder."""
SLUG = "open-sauce-skills-r3"
TITLE = "Hourglass is giving its AI skills away"
CHECKED = "2026-11-11"
CHECKED_TEXT = "11 November 2026 (pages retrieved 9–10 November 2026)"
OS = "https://thehourglass.ai/open-sauce"
SK = "https://thehourglass.ai/skills"
PB = "https://thehourglass.ai/blog/whats-a-skill-first-one-installed"

SOURCES = [
    {"id": "S01", "cite": f"Hourglass AI, 'AI Open Sauce', retrieved 9 November 2026. {OS}", "used": "C01, C10", "type": "Hourglass's own offer page"},
    {"id": "S02", "cite": f"Hourglass AI, 'Free Hourglass skills', retrieved 10 November 2026. {SK}", "used": "C02, C03, C06–C09", "type": "Hourglass's own skills page"},
    {"id": "S03", "cite": f"Hourglass AI, 'What's a skill? Your first one installed in 5 minutes', 4 November 2026. {PB}", "used": "C04, C05, C10", "type": "Hourglass's own playbook"},
]
LIMITS = [
    "This is a promotional film for Hourglass's own free offer; claims are Hourglass's own.",
    "'Businesses pay Hourglass thousands' paraphrases the offer page: 'The skills and playbooks clients pay us thousands to set up'.",
    "'Eleven skills' is the count listed on the skills page on 10 November 2026; it may change.",
    "The invoice, chats, email, competitor site and report are illustrations of what each skill does, not real outputs or client data.",
    "The skills need a work email (Google or Microsoft) and join the Hourglass newsletter; the end card says 'free with a work email'.",
    "Claude and ChatGPT are named in plain text only; no third-party logos.",
]

def C(id, line, wording, src, exact, ver="supported"):
    return {"id": id, "script_line": line, "wording": wording, "source": src, "source_url": {"S01": OS, "S02": SK, "S03": PB}.get(src, "editorial"),
            "exact_source_text": exact, "verification": ver, "confidence": "confirmed" if ver == "supported" else "editorial", "event_status": "not_applicable"}

CLAIMS = [
    C("C01", 1, "Clients pay Hourglass thousands to set up these skills and playbooks; Open Sauce gives them away free.", "S01", "The skills and playbooks clients pay us thousands to set up, from 20+ companies. All yours, free."),
    C("C02", 3, "The skills page lists eleven skills.", "S02", "Funnel teardown … Interview me … Sound less like AI … Quick-fire questions … Board review panel … Skill maker … Consume … Tutor … Eval gates … Skills usage … Getting started tour"),
    C("C03", 3, "They are the skills that run Hourglass, from work at more than twenty companies.", "S02", "The skills that run Hourglass, free in your Claude."),
    C("C04", 2, "You can get a good answer from AI once; a skill gets the same good answer every time without pasting instructions into every chat.", "S03", "You can get a good answer out of Claude once. A skill gets you that same good answer every time, without pasting your instructions into every chat."),
    C("C05", 2, "A skill is a set of written instructions the AI follows to do one job the same way every time.", "S03", "A Claude skill is a set of written instructions Claude follows to do one job the same way every time."),
    C("C06", 4, "Sound less like AI strips the AI tells out of emails, posts and docs.", "S02", "Strips the AI tells out of your emails, posts and docs."),
    C("C07", 5, "Funnel teardown maps how a competitor wins customers, from first ad to signed deal, and what to copy.", "S02", "Maps how a competitor wins customers, from first ad to signed deal, and what to copy."),
    C("C08", 6, "Skill maker turns a task your team repeats every week into a new skill that runs the same way every time.", "S02", "Turns a task your team repeats every week into a new skill Claude runs the same way every time."),
    C("C09", 8, "The skills add to Claude or ChatGPT in about two minutes with no code.", "S02", "No code, about two minutes."),
    C("C10", 8, "The skills are free and need a work email.", "S03", "There's nothing to pay and no key to paste. … A work email on Google or Microsoft."),
    C("C11", 7, "One repeatable job at a time is how a company becomes AI-native (Hourglass's view).", "editorial", "Hourglass interpretation", ver="interpretation"),
]

BRIEF = {
    "topic": "Hourglass's Open Sauce gives away the AI skills it runs its own company on",
    "audience": "Curious operators and business leaders at 20–100-person Australian companies",
    "desired_response": "comment",
    "content_job": "lead_generation",
    "story_type": "promotion",
    "viewer_value": "Free, ready-made AI skills that solve re-explaining the same job to AI, with three concrete examples and a way to make your own.",
    "cta_required": True,
    "cta_naturalness_notes": "The question about which job to turn into a skill grows from the skill maker example.",
    "engagement_trigger": "Something businesses pay thousands for, now free.",
    "commentable_proposition": "Which job would you turn into a skill first?",
    "credible_counterposition": "Free skills still need someone to own them; results vary by run.",
    "caption_mode": "editorial_expansion",
    "caption_require_new_information": True,
    "caption_first_line_must_differ_from_hook": True,
    "caption_outputs": ["CAPTIONS.md", "captions.json"],
    "media_sourcing": {"primary_source_search_required": True, "generated_fallback_allowed": False, "media_source_ledger": "media-ledger.json", "visual_credits_required": True,
                       "notes": "All picture is original code illustration; no third-party logos."},
    "cover": {"output": "COVER-SPEC.md", "visual_asset_ids": [], "source_credit_ids": ["S01", "S02"], "brand_lock": "hourglass_official_wordmark"},
    "engagement_risk_limit": "No invented prices or results; the examples are labelled illustrations.",
    "platforms": ["instagram", "tiktok", "linkedin"],
    "target_duration_sec": 80,
    "directing": {
        "poster_frame": "An invoice line stamped FREE",
        "first_complete_idea_by_sec": 4,
        "hardest_comprehension_shot": "what a skill is: three chats retyping the same instructions replaced by one skill card",
        "continuity_object": "the skill card",
        "motion_route": "hybrid",
        "peak_moment": "the skill maker folding a weekly report into a skill",
        "planned_stop": "Start with one job, then the next",
        "energy_curve": ["surprise", "problem", "what's included", "three demonstrations", "meaning", "ask"],
        "sync_points": ["FREE stamps on 'free'", "skill card replaces the chats on 'A skill'", "AI tells struck out", "path draws ad → deal", "report folds into a skill"],
    },
    "tone": ["generous", "clear", "practical"],
    "story_family": "promotion_value",
    "story_hypothesis": "Starting from a problem every AI user has makes the free skills' value obvious before any example.",
    "story_clarity": {
        "governing_question": "What do you actually get for free, and why is it worth having?",
        "plain_language_retelling": "Hourglass is giving away the AI skills it charges clients to set up. A skill stops you re-explaining the same job to AI. One makes AI writing sound human, one maps how a competitor wins customers, and the skill maker turns your own repeat work into a skill. They add to Claude or ChatGPT in two minutes, free with a work email.",
        "actors_and_stable_names": ["Hourglass", "skills", "your team"],
        "essential_context_before_action": ["the re-explaining problem"],
        "terms_to_explain_before_use": ["skill: written instructions your AI follows to do one job your way, every time"],
        "likely_confusion_points": ["free with a work email, not anonymous"],
        "first_listen_review": "pending",
        "ending": {
            "documented_outcome": "Eleven skills are free on Hourglass's site, adding to Claude or ChatGPT in about two minutes.",
            "higher_level_meaning": "Turning repeat jobs into skills, one at a time, is how a company becomes AI-native.",
            "evidence_bridge": "The skill maker turns a weekly job into a skill that runs the same way every time.",
            "viewer_relevance": "Any team has weekly jobs it could turn into skills.",
            "source_and_scope_limit": "Hourglass's own pages; examples illustrative.",
            "opening_payoff": "The 'free' from the hook is delivered with how to get it.",
        },
    },
    "ending_cta": {
        "kind": "comment_prompt",
        "spoken_line": "Which job would you turn into a skill first? Tell us below, or get them all at AI Open Sauce, on thehourglass.ai.",
        "on_screen_line": "11 free AI skills · thehourglass.ai/open-sauce",
        "connects_to": "the skill maker example and the re-explaining problem",
        "none_reason": None,
    },
    "must_include": ["free with a work email", "examples labelled as illustrations"],
    "must_avoid": ["third-party logos", "invented prices"],
    "voice": {"route": "house_preset", "consent_or_licence_id": None},
    "music": {"mode": "story_selected", "recognition_priority": "medium", "licensed_asset_id": "phase-shift"},
}

BEATS = [
    {"id": "retype-to-skill", "role": "central_proof", "kind": "state_change", "source_claims": ["C04", "C05", "C08"],
     "viewer_understanding": "Without a skill you re-explain the same job in every chat; a skill captures it once so it runs the same way every time, for anyone on the team.",
     "original_meaning": "Monday, Tuesday and Wednesday chats each retyping the same long instructions.",
     "changed_meaning": "One skill card replaces the retyped instructions.",
     "consequence": "Three teammates run the weekly-report skill and get matching reports.",
     "factual_limit": "Illustrative chats and report.",
     "states": [
         {"role": "evidence", "visible_state": "three chats retyping the same instructions", "event_id": "ev-retype", "visible_label": "Mon · Tue · Wed"},
         {"role": "interpretation", "visible_state": "one skill card replaces them", "event_id": "ev-skill-replaces", "visible_label": "Your way, every time"},
         {"role": "consequence", "visible_state": "three teammates run the same skill and get matching reports", "event_id": "ev-three-runs", "visible_label": "Same every time"},
     ]},
    {"id": "free-value", "role": "context", "kind": "state_change", "source_claims": ["C01", "C02"],
     "viewer_understanding": "What businesses pay for is now free: eleven skills.",
     "original_meaning": "An invoice line for AI skills setup.",
     "changed_meaning": "Stamped FREE.",
     "consequence": "Eleven skill cards fan out.",
     "factual_limit": "Illustrative invoice with no amount; count as of 10 November 2026.",
     "states": [
         {"role": "before", "visible_state": "invoice line", "event_id": "ev-invoice"},
         {"role": "after", "visible_state": "FREE stamp", "event_id": "ev-free-stamp"},
     ]},
]

# Sets: A invoice (1100,800) · B problem (3300,800) · C eleven (1100,2700) · D example 1 (3300,2700)
# E example 2 (1100,4600) · F skill maker (3300,4600) · G shelf (1100,6500) · H setup (3300,6500) · I end (5500,800)
SHOTS = [
    {"id": "S1", "subject": "an invoice line for AI skills setup", "relationship": "reading the invoice", "action": "the line writes on; FREE stamps across it", "visible_state": "what businesses pay for is free", "label": "FREE", "camera": ("cut", (1100, 800), 1.0, "ev-invoice"), "reason": "the value contrast in one object"},
    {"id": "S2", "subject": "AI chats on three days", "relationship": "facing the chat windows", "action": "a great answer once; then the same instructions retyped Monday, Tuesday, Wednesday; one skill card replaces them", "visible_state": "a skill ends the re-explaining", "label": "Your way, every time", "camera": ("cut", (3300, 800), 1.0, "ev-problem"), "reason": "the problem before the product"},
    {"id": "S3", "subject": "Hourglass's eleven skills", "relationship": "facing the grid of skill cards", "action": "eleven named skill cards arrive in reading order under the Hourglass workspace while the count ticks to 11", "visible_state": "eleven skills, from 20+ companies", "label": "11 skills", "camera": ("cut", (1100, 2700), 1.0, "ev-eleven"), "reason": "show the size of what's free"},
    {"id": "S4", "subject": "an AI-drafted email", "relationship": "reading the draft", "action": "the giveaway phrases highlight and strike out; a plain human version settles", "visible_state": "AI writing that reads like a person", "label": "Sound less like AI", "camera": ("cut", (3300, 2700), 1.0, "ev-ex1"), "reason": "the change has to be readable"},
    {"id": "S5", "subject": "a competitor's path to a sale", "relationship": "looking down at the map", "action": "a website card unrolls into Ad → Page → Call → Deal with 'worth copying' tags", "visible_state": "how a rival wins customers", "label": "Funnel teardown", "camera": ("cut", (1100, 4600), 1.0, "ev-ex2"), "reason": "revenue value made visible"},
    {"id": "S6", "subject": "a weekly report folding into a skill", "relationship": "facing the skill card and the team", "action": "scattered steps fold into a 'Weekly report' skill card; three teammates run it and get matching reports", "visible_state": "your own repeat work as a skill", "label": "Skill maker", "camera": ("cut", (3300, 4600), 1.0, "ev-ex3"), "reason": "the biggest value, and it answers the opening problem"},
    {"id": "S7", "subject": "the team's skills building into a tower", "relationship": "facing the tower as it builds", "action": "skill blocks stack one on top of another; a value bar rises; AI-native crowns the top", "visible_state": "one job, then the next", "label": "AI-native", "camera": ("cut", (1100, 6500), 1.0, "ev-shelf"), "reason": "the meaning as accumulation"},
    {"id": "S8", "subject": "how to get them", "relationship": "facing four setup facts", "action": "Claude · ChatGPT · ~2 minutes · no code · free with a work email", "visible_state": "easy and free", "camera": ("cut", (3300, 6500), 1.0, "ev-setup"), "reason": "ease before the ask"},
    {"id": "S9", "subject": "the Hourglass end card", "relationship": "clean field", "action": "wordmark, the question and the address settle", "visible_state": "Which job would you turn into a skill first?", "camera": ("cut", (5500, 800), 1.0, "ev-endcard"), "reason": "brand field clear of the guards"},
]

MUSIC = {
    "status": "selected",
    "story_emotion": "bright, generous momentum",
    "musical_character": "light electronic pulse with lift; sits under speech",
    "track_id": "phase-shift",
    "fit_reason": 'A bright pulse supports the quick demonstrations.',
    "credit_required": "'Phase Shift' by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au",
}
SOUND = {
    "principle": "Light, tactile cues on each demonstration's key change.",
    "families_chosen": ["stamp: FREE", "keys: retyped instructions", "latch: skill card seating", "paper: cards fanning, report folding", "highlighter: AI tells struck", "graphite: competitor path drawing", "wood: skills stacking"],
    "silent_actions": ["camera cuts", "captions", "end card"],
    "no_sfx_reason": None,
}
def S(id, ev, material, sync, file, reason, recipe, seed, dur, peak):
    return {"id": id, "visible_action_id": ev, "material": material, "sync_point": sync, "file": f"assets/audio/sfx/{file}", "reason": reason, "recipe": recipe, "seed": seed, "duration": dur, "peak_dbfs": peak}
SFX = [
    S("sfx-free", "ev-free-stamp", "rubber stamp", "FREE stamps across the invoice", "free-stamp-v1.wav", "the hook's contrast lands", "rubber_stamp", 71, 0.4, -19),
    S("sfx-retype", "ev-retype", "keyboard ticks", "the instructions retype", "retype-v2.wav", "the tedium is audible", "pen_ticks", 72, 0.9, -22),
    S("sfx-skill-card", "ev-skill-replaces", "card seating", "the skill card replaces the chats", "skill-card-v1.wav", "the fix clicks into place", "ui_latch", 73, 0.18, -23),
    S("sfx-fan", "ev-eleven", "cards sliding", "eleven cards fan out", "fan-v2.wav", "the offer opens up", "paper_slide", 74, 0.38, -20),
    S("sfx-strike", "ev-tells-struck", "highlighter swipe", "the AI tells strike out", "strike-v1.wav", "the edit is physical", "highlighter", 75, 0.26, -26),
    S("sfx-path", "ev-funnel-draw", "pencil line", "the path draws ad to deal", "path-v2.wav", "the map is being drawn", "graphite", 76, 0.9, -22),
    S("sfx-fold", "ev-report-fold", "paper peel and fold", "the report folds into a skill", "fold-v1.wav", "the repeat job becomes one object", "paper_peel", 77, 0.62, -25),
    S("sfx-runs", "ev-three-runs", "soft arrival", "three matching reports arrive", "runs-v1.wav", "same every time", "ui_arrive", 78, 0.16, -25),
    S("sfx-shelf", "ev-shelf-stack", "wood tick", "a skill lands on the shelf", "shelf-v1.wav", "one job, then the next", "wood_tick", 79, 0.12, -24),
]

AUDIT = [
    ("1", "\"Businesses pay Hourglass thousands… free.\"", "Hook: price against free", "Why they're worth it (2)", "—", "But: what is a skill worth to me?"),
    ("2", "\"You can get a great answer from AI once. But every new chat… A skill is…\"", "The problem, and what a skill is", "The examples (4–6); the skill maker (6)", "Why it's worth paying for (1)", "Therefore: what's included"),
    ("3", "\"…the eleven skills Hourglass runs its own company on…\"", "Credibility and scale", "The examples", "'These skills' (1)", "Therefore: what three of them do"),
    ("4", "\"One cleans up anything AI has written…\"", "Example: credibility of what you send", "—", "The problem (2)", "And beyond writing:"),
    ("5", "\"One studies a competitor…\"", "Example: winning customers", "—", "Value (1)", "But the biggest one:"),
    ("6", "\"…the skill maker…\"", "Example: your own skills", "The meaning (7)", "Re-explaining every chat (2)", "Therefore: why it matters"),
    ("7", "\"Start with one job, then the next…\"", "Meaning", "The ask (8)", "Example 3 (6)", "—"),
    ("8", "\"…about two minutes, with no code… free with a work email. Which job…?\"", "Ease, then the ask", "—", "'Free' (1)", "—"),
]



# Scene and sound settings
SOUND = dict(SOUND, principle="Light, tactile micro-sounds on each meaningful arrival and change; decorative motion stays silent.")
_drop = {"sfx-fan", "sfx-shelf"}
SFX = [s for s in SFX if s["id"] not in _drop] + [
    S("sfx-lines", "ev-invoice", "a run of soft taps", "invoice lines write on", "lines-v1.wav", "the invoice builds", "tick_run", 121, 1.2, -25),
    S("sfx-thousands", "ev-thousands", "soft tap", "the total pulses on 'thousands'", "thousands-v1.wav", "the price lands", "soft_pop", 122, 0.12, -24),
    S("sfx-zero", "ev-zero", "a strike-through", "amounts strike out and the total becomes $0", "zero-v1.wav", "free, made visible", "highlighter", 123, 0.26, -23),
    S("sfx-chat", "ev-problem", "soft arrival", "the first chat appears", "chat-v2.wav", "the problem starts", "soft_pop", 124, 0.12, -22),
    S("sfx-good", "ev-good", "soft tap", "GREAT ANSWER lands", "good-v1.wav", "the good answer", "soft_pop", 125, 0.12, -24),
    S("sfx-every", "ev-every-time", "soft tap", "'your way, every time' appears", "every-v1.wav", "the promise of a skill", "soft_pop", 126, 0.12, -25),
    S("sfx-eleven-run", "ev-eleven", "a run of soft taps", "eleven skills arrive in order", "eleven-run-v1.wav", "the size of what's free", "tick_run", 127, 1.25, -23),
    S("sfx-twenty", "ev-twenty", "soft tap", "'20+ companies' lands", "twenty-v1.wav", "credibility", "soft_pop", 128, 0.12, -24),
    S("sfx-ex1", "ev-ex1", "soft arrival", "skill 1 header", "ex1-v1.wav", "a new example", "soft_pop", 129, 0.12, -24),
    S("sfx-human", "ev-human-version", "paper slide", "the human version slides in", "human-v1.wav", "the result", "paper_slide", 130, 0.38, -24),
    S("sfx-ex2", "ev-ex2", "soft arrival", "skill 2 header", "ex2-v1.wav", "a new example", "soft_pop", 131, 0.12, -24),
    S("sfx-node1", "ev-node1", "soft tap", "PAGE joins the path", "node1-v1.wav", "the path builds", "soft_pop", 132, 0.12, -24),
    S("sfx-node2", "ev-node2", "soft tap", "CALL joins the path", "node2-v1.wav", "the path builds", "soft_pop", 133, 0.12, -24),
    S("sfx-node3", "ev-node3", "soft tap", "DEAL joins the path", "node3-v1.wav", "the path builds", "soft_pop", 134, 0.12, -24),
    S("sfx-copy", "ev-copy-tags", "soft arrival", "worth-copying steps light, the rest grey out", "copy-v1.wav", "what to copy", "soft_pop", 135, 0.12, -23),
    S("sfx-ex3", "ev-ex3", "cards sliding", "skill 3 header; the report steps scatter in", "ex3-v1.wav", "the repeat job", "paper_slide", 136, 0.38, -24),
    S("sfx-tower", "ev-shelf-stack", "a run of soft taps", "skill blocks stack one on another", "tower-v1.wav", "value accumulating", "tick_run", 137, 2.5, -23),
    S("sfx-native", "ev-ai-native", "soft arrival", "AI-native crowns the tower", "native-v1.wav", "the meaning lands", "soft_pop", 138, 0.12, -22),
    S("sfx-fact0", "ev-fact0", "soft tap", "Claude or ChatGPT lights", "fact0-v1.wav", "how to get them", "soft_pop", 139, 0.12, -24),
    S("sfx-fact1", "ev-fact1", "soft tap", "about 2 minutes lights", "fact1-v1.wav", "how to get them", "soft_pop", 140, 0.12, -24),
    S("sfx-fact2", "ev-fact2", "soft tap", "no code lights", "fact2-v1.wav", "how to get them", "soft_pop", 141, 0.12, -24),
    S("sfx-fact3", "ev-fact3", "soft tap", "free with a work email lights", "fact3-v1.wav", "how to get them", "soft_pop", 142, 0.12, -24),
]


# Scene and sound settings
MUSIC = dict(MUSIC, track_id="machina", story_emotion="curious, technological momentum under a generous offer", musical_character="glitchy electronic ambience with an 80s science-fiction feel (from 1:55 of the track for a gentle lift into the ending)", fit_reason="Owner review (13 Nov 2026): more audible, more mystery and technology. Machina is the catalogue's glitchy electronic track; different from Nightfall (CommBank) and Life in Silico (Cadence). Selection hypothesis: not listened to by the agent.",
             history_note="The example films use different scores.",
             acquisition="npm run music:fetch -- machina (CC-BY 4.0, composer's site, hash-verified)",
             credit_required="'Machina' by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au",
             recognisable_reference="The Social Network (Reznor/Ross) is the owner's reference. It is not bundled; if wanted, it may be added at posting time only from the platform's licensed library for the Hourglass business account, using the musicless render.")

# ---- music decision with criteria and comparison (pack rule, 15 Nov 2026)
MUSIC = dict(MUSIC, route="catalogue", track_offset_sec=115.0,
  criteria={"story_emotion": "curiosity and a little mystery about what's free, then generous momentum",
            "energy_arc": "intrigue under the price hook, steady pulse through the three demonstrations, lift into the tower and the ask",
            "genre_and_texture": "glitchy, technological electronics; modern, not corporate",
            "reference_tracks": ["The Social Network score (texture only)"], "recognisability": "medium: a trending tech sound on TikTok could suit; master must stand alone",
            "must_avoid": ["upbeat stock pop", "anything competing with the narration"]},
  candidates_considered=[
    {"track_id": "machina", "route": "catalogue", "verdict": "chosen: glitchy 80s sci-fi electronics, technological with a hint of mystery, and different from CommBank's Nightfall"},
    {"track_id": "phase-shift", "route": "catalogue", "verdict": "reflective, owner found it hard to hear and not techy enough"},
    {"reference": "'Computations in a Snowstorm' (Scott Buckley, CC-BY 4.0)", "route": "newly_registered (not registered)", "verdict": "exploratory ambient electronics; too slow for the demonstrations"}],
  platform_sound={"wanted": False, "reference": None, "search_terms": [], "placement": None, "base_render": "renders/musicless.mp4",
    "clearance": "Optional: a person may swap in a trending tech sound from the business account's commercial library at posting.", "fallback_master_track_id": "machina"})
