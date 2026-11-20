"""Cadence: plan shared by records and builder."""
SLUG = "cadence-ai-native-r2"
TITLE = "Here's exactly what Hourglass did"
CHECKED = "2026-11-11"
CHECKED_TEXT = "11 November 2026 (page retrieved 9 November 2026)"
URL = "https://thehourglass.ai/results/cadence-property-group"

SOURCES = [
    {"id": "S01", "cite": f"Hourglass AI, 'How Cadence cut its client presentation time by 50%', results page, retrieved 9 November 2026. {URL}", "used": "C01–C14", "type": "Hourglass's own published client result; quotes from Cadence staff as published"},
]
LIMITS = [
    "Every figure and quote is from Hourglass's own published results page: a client story told by Hourglass, not independent journalism.",
    "Time savings are the operations manager's estimates; he says time saving is hard to put a number on. They appear as quoted statements, not meters.",
    "Staff below the operations manager are not named (operator direction). The operations manager is described by role.",
    "Office, inbox, brain, skills and websites are illustrations, not screenshots of Cadence's systems. Product names (SharePoint, GitHub) appear as plain text only.",
    "Cadence's consent to this film and to any use of its name must be confirmed before publishing.",
]

def C(id, line, wording, exact, ver="attributed"):
    return {"id": id, "script_line": line, "wording": wording, "source": "S01" if ver != "interpretation" else "editorial", "source_url": URL if ver != "interpretation" else "editorial",
            "exact_source_text": exact, "verification": ver, "confidence": {"attributed": "attributed_to_source", "supported": "confirmed"}.get(ver, "editorial"), "event_status": "not_applicable"}

CLAIMS = [
    C("C01", 1, "Cadence Property Group has 36 staff and about $1 billion in its pipeline.", "It has 36 staff and about $1 billion in its pipeline.", ver="supported"),
    C("C02", 1, "Five people were using AI at kickoff, mostly as a chatbot; seven weeks after kickoff most of the office was using it.", "7 weeks From 5 people using AI to most of the office", ver="supported"),
    C("C03", 1, "Seven weeks after kickoff, staff with no coding background were building their own tools.", "staff with no coding background were building their own tools"),
    C("C04", 2, "Cadence's work involves a lot of compliance, administration, reporting and information processing; presentations were 'massively time-consuming'.", "there's a lot of compliance, there's a lot of administration, there's a lot of reporting"),
    C("C05", 2, "Staff used AI 'like a glorified Google search engine'.", "it took a long time for people to stop using AI as like a glorified Google search engine"),
    C("C06", 2, "The operations manager: 'we're not software engineers'.", "the truth is we're in the property sector. You know, we're not software engineers."),
    C("C07", 3, "Email sorting for the executive assistants' inboxes started with labels only until the labels were right; it labels and drafts, a person sends; it never sends or deletes anything.", "It started with labels only, until the labels were right. ... It labels and drafts, a person sends. ... never sends or deletes anything."),
    C("C08", 3, "In the week to 23 October the email sorting handled 3,686 emails.", "In the week to 23 October the email sorting handled 3,686 emails", ver="supported"),
    C("C09", 4, "A company AI brain reads Cadence's SharePoint and email and is backed up to Cadence's own GitHub.", "The brain reads Cadence's SharePoint and email ... It is backed up to Cadence's own GitHub."),
    C("C10", 5, "A shared library of skills includes skills for sign-off sheets and equity drawdown notices.", "skills for sign-off sheets and equity drawdown notices"),
    C("C11", 6, "Hourglass trained the team and ran a working session every fortnight; it helped build the foundations, then taught the team to build on top.", "Training for the team, and a working session every fortnight. ... We helped the team build the foundations, then taught them to build on top of them."),
    C("C12", 7, "A finance team member with no coding experience built interactive websites that show the finance numbers; a new deal is set up by dragging in one email.", "has no coding experience. He built interactive websites that show the finance numbers ... I drag an email and I tell it to set up the deal"),
    C("C13", 7, "The operations manager puts presentations at half the time, at least.", "Brock puts presentations at half the time , at least."),
    C("C14", 8, "The operations manager's advice: 'This space moves so fast, you need to have someone in your corner.'", "This space moves so fast, you need to have someone in your corner."),
    C("C15", 9, "If your team still uses AI as a search box, talk to Hourglass (Hourglass's ask).", "Hourglass ask", ver="interpretation"),
]

BRIEF = {
    "topic": "How Hourglass took a 36-person property firm from five AI users to staff building their own tools in seven weeks",
    "audience": "Curious operators and business leaders at 20–100-person Australian companies",
    "desired_response": "contact",
    "content_job": "conversion",
    "story_type": "client_story",
    "viewer_value": "A concrete, retellable method for AI adoption in a non-technical business: one job first, shared foundations, shared skills, teach the team to build.",
    "cta_required": True,
    "cta_naturalness_notes": "The ask calls back to the 'search box' before-state; the end card carries Hourglass's published call offer.",
    "engagement_trigger": "Seven weeks from five users to staff who'd never coded building tools; 'Here's exactly what Hourglass did.'",
    "commentable_proposition": "Most firms start AI with a big system; Cadence started with one inbox.",
    "credible_counterposition": "Time savings are estimates; results depend on a team willing to learn and a fortnightly cadence.",
    "caption_mode": "editorial_expansion",
    "caption_require_new_information": True,
    "caption_first_line_must_differ_from_hook": True,
    "caption_outputs": ["CAPTIONS.md", "captions.json"],
    "media_sourcing": {"primary_source_search_required": True, "generated_fallback_allowed": False, "media_source_ledger": "media-ledger.json", "visual_credits_required": True,
                       "notes": "All picture is original code illustration. No Cadence logo without consent; no staff faces."},
    "cover": {"output": "COVER-SPEC.md", "visual_asset_ids": [], "source_credit_ids": ["S01"], "brand_lock": "hourglass_official_wordmark"},
    "engagement_risk_limit": "Keep estimates attributed and quoted; do not claim measured ROI; do not name staff below the operations manager.",
    "platforms": ["instagram", "tiktok", "linkedin"],
    "target_duration_sec": 90,
    "directing": {
        "poster_frame": "The office of 36 desks with five lit, the rest about to light",
        "first_complete_idea_by_sec": 4,
        "hardest_comprehension_shot": "step 1: labels only until right, then drafts, never sends",
        "continuity_object": "the office desks, which light up and gain tools",
        "motion_route": "hybrid",
        "peak_moment": "Then the team started building",
        "planned_stop": "the operations manager's quote",
        "energy_curve": ["scale", "transformation promise", "before", "four steps", "payoff", "quote", "ask"],
        "sync_points": ["$1bn stamps on 'billion'", "five desks light on 'five'", "office floods on 'most of the office'", "each step numeral lands on First/Second/Third/Fourth", "deal folders appear on 'sets itself up'"],
    },
    "tone": ["clear", "confident", "warm", "restrained"],
    "story_family": "client_method",
    "story_hypothesis": "Naming Hourglass's four steps with their design choices makes Hourglass's role retellable and credible.",
    "story_clarity": {
        "governing_question": "How did a property firm with no software engineers get most of its office using AI, and building tools, in seven weeks?",
        "plain_language_retelling": "Cadence used AI like a search engine. Hourglass started with one job, sorting the assistants' inboxes, carefully, then built a company brain and shared skills with the team, then taught them to build. Within seven weeks most of the office used AI and people who'd never coded built their own tools.",
        "actors_and_stable_names": ["Cadence Property Group", "Hourglass", "the executive assistants", "the operations manager", "someone in finance"],
        "essential_context_before_action": ["they are not software engineers", "they used AI as a search box"],
        "terms_to_explain_before_use": ["company brain: AI that reads Cadence's SharePoint and email", "skill: shown doing its job"],
        "likely_confusion_points": ["who built what: Hourglass built foundations with the team; the team built tools"],
        "first_listen_review": "pending",
        "ending": {
            "documented_outcome": "Seven weeks after kickoff most of the office used AI; staff with no coding background built tools; presentations at half the time, at least (estimate).",
            "higher_level_meaning": "AI adoption works as a method: one job first, shared foundations, then teach the team to build.",
            "evidence_bridge": "Each step is from the results page; the outcomes followed the fourth step (training and fortnightly sessions).",
            "viewer_relevance": "A 20–100 person business can follow the same order; Hourglass can be the someone in their corner.",
            "source_and_scope_limit": "Hourglass's own client page; time savings are estimates.",
            "opening_payoff": "The 'search box' before-state returns in the ask.",
        },
    },
    "ending_cta": {
        "kind": "contact",
        "spoken_line": "If your team still uses AI as a search box, talk to Hourglass.",
        "on_screen_line": "30-minute call: we'll find the 3 jobs eating your team's week · thehourglass.ai",
        "connects_to": "the 'glorified Google search engine' before-state and the four-step method",
        "none_reason": None,
    },
    "must_include": ["the four numbered steps", "estimates attributed to the operations manager"],
    "must_avoid": ["staff names below the operations manager", "a Cadence logo without consent", "measured ROI claims"],
    "voice": {"route": "house_preset", "consent_or_licence_id": None},
    "music": {"mode": "story_selected", "recognition_priority": "medium", "licensed_asset_id": "life-in-silico"},
}

BEATS = [
    {"id": "four-steps", "role": "central_proof", "kind": "state_change", "source_claims": ["C02", "C03", "C07", "C09", "C10", "C11"],
     "viewer_understanding": "Hourglass's order of work (one careful job, shared foundations, shared skills, teaching) turned an office of AI search-box users into people building their own tools.",
     "original_meaning": "Five lit desks and a search box: AI used as a glorified Google.",
     "changed_meaning": "Four numbered steps light up in order: inbox, brain, skills, training.",
     "consequence": "Desks across the office light up and gain tools the team built themselves.",
     "factual_limit": "Illustrated office; adoption and outcomes as published by Hourglass; estimates attributed.",
     "states": [
         {"role": "evidence", "visible_state": "36 desks with only five lit", "event_id": "ev-five-lit", "visible_label": "5 of 36 using AI"},
         {"role": "interpretation", "visible_state": "the four steps land one after another", "event_id": "ev-step4", "visible_label": "1 · 2 · 3 · 4"},
         {"role": "consequence", "visible_state": "a finance site, a self-building deal and faster presentations", "event_id": "ev-team", "visible_label": "The team builds"},
     ]},
    {"id": "inbox-first", "role": "context", "kind": "state_change", "source_claims": ["C07", "C08"],
     "viewer_understanding": "Step 1 earned trust: labels only until right, then drafts, never sending.",
     "original_meaning": "Emails arriving into an assistant's inbox.",
     "changed_meaning": "Labels land wrongly, then correctly; drafts appear with 'a person sends'.",
     "consequence": "3,686 emails in one week.",
     "factual_limit": "Illustrative emails; figure from the results page.",
     "states": [
         {"role": "before", "visible_state": "labels misfiled", "event_id": "ev-step1"},
         {"role": "after", "visible_state": "labels right, drafts waiting, a lock: never sends or deletes", "event_id": "ev-lock"},
     ]},
]

# Sets: A pipeline/office (1100,800) · B before (3300,800) · C step1 (1100,2700) · D step2 (3300,2700)
# E step3 (1100,4600) · F step4 (3300,4600) · G team builds (1100,6500) · H quote (3300,6500) · I end (5500,800)
SHOTS = [
    {"id": "S1", "subject": "a property pipeline running off the frame", "relationship": "alongside the pipeline", "action": "property tiles slide past; $1bn stamps", "visible_state": "a billion-dollar pipeline", "label": "$1bn pipeline", "camera": ("cut", (1100, 600), 1.0, "ev-pipeline"), "reason": "open on the scale of the business"},
    {"id": "S2", "subject": "the office of 36 desks", "relationship": "pulling back to see the whole office", "action": "36 desks appear; five light; then most light and tools pop up", "visible_state": "5 of 36 → most of the office, building tools", "label": "36 people · 5 using AI", "camera": ("move", (1100, 880), 0.84, "ev-office", 1.5), "reason": "the transformation in one continuous world"},
    {"id": "S3", "subject": "Cadence's workload and its search box", "relationship": "facing the workload and the search box", "action": "piles of reporting, compliance and presentations; a search box; the operations manager's quote", "visible_state": "AI as a glorified Google; not software engineers", "label": "\"We're not software engineers.\"", "camera": ("cut", (3300, 800), 1.0, "ev-before"), "reason": "the obstacle, in their own words"},
    {"id": "S3b", "subject": "the laptop's search box on the buried desk", "relationship": "pushing in over the desk to the laptop", "action": "the camera moves in as the quote appears above the search box", "visible_state": "AI used as a glorified Google", "label": "\u201ca glorified Google search engine\u201d", "camera": ("move", (3270, 690), 1.12, "ev-search", 2.0), "reason": "move into the scene as the quote lands"},
    {"id": "S4", "subject": "step 1: the assistants' inbox", "relationship": "looking over the assistant's inbox", "action": "labels land wrong, then right; drafts appear; a lock: never sends or deletes; 3,686 emails in a week", "visible_state": "one job done carefully", "label": "1 · One job first", "camera": ("cut", (1100, 2700), 1.0, "ev-step1"), "reason": "the first step earns trust"},
    {"id": "S5", "subject": "step 2: the company brain", "relationship": "facing the brain as it connects", "action": "lines draw to SharePoint and email; a backup copy goes to Cadence's GitHub", "visible_state": "a brain Cadence keeps", "label": "2 · A company brain", "camera": ("cut", (3300, 2700), 1.0, "ev-step2"), "reason": "foundations"},
    {"id": "S6", "subject": "step 3: shared skills at work", "relationship": "facing two skills as they run", "action": "a sign-off sheet fills and ticks; a drawdown notice drafts itself", "visible_state": "skills anyone can use", "label": "3 · Shared skills", "camera": ("cut", (1100, 4600), 1.0, "ev-step3"), "reason": "skills shown doing real jobs"},
    {"id": "S7", "subject": "step 4: the fortnightly sessions", "relationship": "facing the team calendar", "action": "fortnightly sessions mark across the calendar; team avatars pick up tools", "visible_state": "a team taught to build", "label": "4 · Teach the team to build", "camera": ("cut", (3300, 4600), 1.0, "ev-step4"), "reason": "teaching is the step that changes who builds"},
    {"id": "S8", "subject": "what the team built", "relationship": "facing the team's own tools", "action": "a finance site assembles; an email is dragged in and a deal with folders appears; a presentation's time halves (quoted)", "visible_state": "the team builds for itself", "label": "Built by the team", "camera": ("cut", (1100, 6500), 1.0, "ev-team"), "reason": "the payoff of step 4"},
    {"id": "S9", "subject": "the operations manager's quote", "relationship": "facing the quote", "action": "the quote writes on", "visible_state": "you need to have someone in your corner", "camera": ("cut", (3300, 6500), 1.0, "ev-quote"), "reason": "the client's own words carry the meaning"},
    {"id": "S10", "subject": "a search box", "relationship": "facing a search box as it becomes the Hourglass offer", "action": "a plain AI search box turns green and becomes Talk to Hourglass", "visible_state": "still using AI as a search box?", "camera": ("cut", (5500, 2700), 1.0, "ev-callback"), "reason": "the ask calls back to the before-state"},
    {"id": "S11", "subject": "the Hourglass end card", "relationship": "clean field", "action": "wordmark, call offer and credits settle", "visible_state": "30-minute call offer", "camera": ("cut", (5500, 800), 1.0, "ev-endcard"), "reason": "brand field clear of the guards"},
]

MUSIC = {
    "status": "selected",
    "story_emotion": "steady, warm momentum: a team gaining confidence step by step",
    "musical_character": "gentle electronic build with a clear pulse; sits under speech",
    "track_id": "life-in-silico",
    "fit_reason": 'A warm electronic score supports the step-by-step change.',
    "credit_required": "'Life in Silico' by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au",
}
SOUND = {
    "principle": "Small, tactile cues on the objects that change; no drama hits in a client story.",
    "families_chosen": ["stamp: $1bn statement", "interface: lights on five desks, label correcting, deal folders", "paper: drafted reply, email dragged", "pen: sign-off tick"],
    "silent_actions": ["camera moves and cuts", "captions", "desks flooding with light (music carries it)", "the brain connecting", "calendar marks"],
    "no_sfx_reason": None,
}
def S(id, ev, material, sync, file, reason, recipe, seed, dur, peak):
    return {"id": id, "visible_action_id": ev, "material": material, "sync_point": sync, "file": f"assets/audio/sfx/{file}", "reason": reason, "recipe": recipe, "seed": seed, "duration": dur, "peak_dbfs": peak}
SFX = [
    S("sfx-1bn", "ev-1bn", "rubber stamp", "$1bn stamps on the pipeline", "stamp-1bn-v1.wav", "the scale lands as a statement", "rubber_stamp", 61, 0.4, -22),
    S("sfx-five", "ev-five-lit", "soft arrival", "five desks light", "five-lit-v2.wav", "the before-state", "ui_arrive", 62, 0.16, -21),
    S("sfx-label-fix", "ev-label-corrected", "a label clicking into the right slot", "labels snap to the right folders", "label-fix-v1.wav", "the careful first job", "ui_latch", 63, 0.18, -25),
    S("sfx-draft", "ev-draft-reply", "paper slide", "a draft reply slides in", "draft-v1.wav", "drafts, not sends", "paper_slide", 64, 0.38, -27),
    S("sfx-tick", "ev-signoff-tick", "pen tick", "the sign-off sheet ticks", "signoff-tick-v1.wav", "a skill finishing a job", "pen_ticks", 65, 0.2, -25),
    S("sfx-drag", "ev-deal-drag", "paper slide", "the email is dragged in", "deal-drag-v1.wav", "one email starts the deal", "paper_slide", 66, 0.38, -26),
    S("sfx-folders", "ev-deal-folders", "soft latch", "the deal and its folders appear", "deal-folders-v1.wav", "the deal sets itself up", "ui_latch", 67, 0.18, -24),
]

AUDIT = [
    ("1", "\"A billion-dollar property pipeline… Here's exactly what Hourglass did.\"", "Hook and promise", "The four steps (3–6); 'never coded' (7)", "—", "But: why they couldn't do it alone"),
    ("2", "\"…buried in reporting… 'a glorified Google search engine'… 'We're not software engineers.'\"", "The obstacle", "Start small and teach (3, 6); 'search box' (9)", "—", "Therefore: one job first"),
    ("3", "\"First, Hourglass took one job… three and a half thousand emails.\"", "Step 1", "The foundations (4)", "The obstacle (2)", "Therefore: the foundations"),
    ("4", "\"Second, a company brain…\"", "Step 2", "What the team builds on (7)", "—", "Therefore: shared skills"),
    ("5", "\"Third, shared skills…\"", "Step 3", "What the team builds on (7)", "—", "Therefore: teach them"),
    ("6", "\"Fourth, training… so the team could build on top.\"", "Step 4", "The team building (7)", "'Not software engineers' (2)", "Therefore: they built"),
    ("7", "\"Someone in finance who'd never coded built… at least.\"", "Outcome", "The meaning (8)", "The hook's promise (1)", "Therefore: what it means"),
    ("8", "\"…you need to have someone in your corner.\"", "Meaning, in the client's words", "The ask (9)", "Hourglass's role (3–6)", "—"),
    ("9", "\"If your team still uses AI as a search box, talk to Hourglass.\"", "Ask", "—", "Callback to (2)", "—"),
]



# Scene and sound settings
SOUND = dict(SOUND, principle="Quiet, material micro-sounds on the actions that carry meaning: figures building, items arriving in sequence, lines drawing, a safeguard clicking; decorative motion stays silent.")
_drop = {"sfx-1bn", "sfx-five"}
SFX = [s for s in SFX if s["id"] not in _drop] + [
    S("sfx-count-1bn", "ev-1bn", "figure counting up", "the pipeline value climbs", "count-1bn-v1.wav", "a big number should feel big", "counter", 81, 1.1, -22),
    S("sfx-1bn-land", "ev-1bn-land", "rubber stamp", "$1bn lands", "land-1bn-v1.wav", "the figure lands", "rubber_stamp", 82, 0.4, -22),
    S("sfx-five-run", "ev-five-lit", "five soft taps", "five desks light one by one", "five-run-v1.wav", "the count is audible", "tick_run", 83, 0.9, -23),
    S("sfx-flood", "ev-flood", "a run of soft taps", "most of the office lights up", "flood-v1.wav", "the change spreads", "tick_run", 84, 1.2, -24),
    S("sfx-tools", "ev-tools", "a run of soft taps", "tool badges pop up", "tools-v1.wav", "people start building", "tick_run", 85, 0.7, -24),
    S("sfx-steps", "ev-steps-preview", "soft arrival", "the four numbered steps appear", "steps-v1.wav", "the promise", "soft_pop", 86, 0.12, -24),
    S("sfx-piles", "ev-piles", "paper riffle", "the paper piles build", "piles-v1.wav", "the workload", "paper_peel", 87, 0.62, -24),
    S("sfx-bubble", "ev-search", "soft arrival", "the quote appears over the laptop", "bubble-v1.wav", "their words arrive", "soft_pop", 88, 0.12, -24),
    S("sfx-engq", "ev-not-engineers", "soft arrival", "the operations manager's quote replaces it", "engq-v2.wav", "the obstacle", "soft_pop", 89, 0.12, -21),
    S("sfx-inbox", "ev-inbox-fill", "a run of soft taps", "emails arrive in the inbox", "inbox-v1.wav", "the job arrives", "tick_run", 90, 0.75, -24),
    S("sfx-wrong", "ev-labels-wrong", "a run of soft taps", "labels land in the wrong places", "wrong-v1.wav", "the first version", "tick_run", 91, 0.5, -24),
    S("sfx-safeguard", "ev-lock", "a latch", "the person clicks Send; the safeguard line appears", "safeguard-v1.wav", "a deliberate safeguard", "ui_latch", 92, 0.18, -22),
    S("sfx-count-emails", "ev-email-count", "figure counting up", "3,686 counts up", "count-emails-v1.wav", "a big number should feel big", "counter", 93, 1.4, -22),
    S("sfx-sp", "ev-sharepoint", "graphite line", "the line draws to SharePoint", "sp-v1.wav", "the brain connects", "graphite", 94, 0.45, -24),
    S("sfx-em", "ev-email-link", "graphite line", "the line draws to email", "em-v1.wav", "the brain connects", "graphite", 95, 0.45, -24),
    S("sfx-backup", "ev-backup", "air pass", "a copy travels to Cadence's GitHub", "backup-v1.wav", "the copy moves", "air_pass", 96, 0.8, -24),
    S("sfx-drawdown", "ev-drawdown", "pen writing", "the drawdown notice drafts itself", "drawdown-v1.wav", "the skill writes", "pen_ticks", 97, 1.0, -25),
    S("sfx-shared", "ev-shared", "a run of soft taps", "copies land on six desks", "shared-v1.wav", "anyone can use them", "tick_run", 98, 0.5, -24),
    S("sfx-sessions", "ev-sessions", "a run of soft taps", "sessions mark every second week", "sessions-v1.wav", "the cadence", "tick_run", 99, 0.56, -24),
    S("sfx-teamtools", "ev-team-tools", "a run of soft taps", "the team picks up tools", "teamtools-v1.wav", "the team can build", "tick_run", 100, 0.4, -24),
    S("sfx-bars", "ev-finance-site", "a run of soft taps", "the finance site's bars grow", "bars-v1.wav", "the site assembles", "tick_run", 101, 0.5, -24),
    S("sfx-pres", "ev-presentations", "soft arrival", "half the time, at least", "pres-v1.wav", "the outcome", "soft_pop", 102, 0.12, -23),
    S("sfx-cta", "ev-cta-turn", "a latch", "the search box turns into Talk to Hourglass", "cta-v1.wav", "the ask", "ui_latch", 103, 0.18, -22),
]

# ---- music decision with criteria and comparison (pack rule, 15 Nov 2026)
MUSIC = dict(MUSIC, route="catalogue", track_offset_sec=0.0,
  criteria={"story_emotion": "steady, warm confidence: a team gaining capability step by step",
            "energy_arc": "light under the hook, steady through the four steps, lift for the team building, settle for the quote and ask",
            "genre_and_texture": "gentle electronic pulse with warmth; no menace",
            "reference_tracks": [], "recognisability": "low: a client story should feel calm and credible",
            "must_avoid": ["mystery or threat", "anything louder than the voice"]},
  candidates_considered=[
    {"track_id": "life-in-silico", "route": "catalogue", "verdict": "chosen: warm forward pulse that suits a method building step by step; owner did not ask to change it"},
    {"track_id": "phase-shift", "route": "catalogue", "verdict": "reflective documentary feel; less momentum for the payoff"},
    {"track_id": "nightfall", "route": "catalogue", "verdict": "too dark and mysterious for a client success story"}],
  platform_sound={"wanted": False, "reference": None, "search_terms": [], "placement": None, "base_render": "renders/musicless.mp4",
    "clearance": "Not planned for this film.", "fallback_master_track_id": "life-in-silico"})

# Scene and sound settings
for _s in SHOTS:
    if _s["id"] == "S2":
        _s.update(subject="Cadence's office: the building, then the 36 people inside",
                  relationship="coming down from the street into the office, through its windows",
                  action="an office building rises at the end of the pipeline; its windows open onto 36 people at desks; five screens light, then most; tool badges pop",
                  visible_state="5 of 36 people using AI → most of the office, building tools",
                  reason="the owner asked to go from the properties into the office and see people start using AI")
    if _s["id"] == "S3":
        _s.update(subject="one Cadence worker buried in work, typing into an AI box",
                  relationship="over the worker's shoulder at their desk",
                  action="piles labelled reporting, compliance and presentations rise around the worker; they type a question and get back a list of links",
                  visible_state="buried in work; AI used like a search engine")
    if _s["id"] == "S3b":
        _s.update(subject="the worker's laptop: a question and a list of links",
                  relationship="pushing in over the worker's shoulder to the laptop",
                  action="the camera moves in as the 'glorified Google' quote appears above the results")
SFX = SFX + [
    S("sfx-inside", "ev-inside", "air pass", "the facade pushes past into the office", "inside-v1.wav", "we go into the property", "air_pass", 104, 0.7, -27),
    S("sfx-typing", "ev-typing", "a run of soft key taps", "the worker types the question", "typing-v1.wav", "AI used like a search box", "tick_run", 105, 0.75, -26),
    S("sfx-results", "ev-results", "soft arrival", "the links come back", "results-v1.wav", "a search engine's answer", "soft_pop", 106, 0.12, -25),
]
SOUND = dict(SOUND, families_chosen=SOUND["families_chosen"] + ["air: entering the office", "keys: the worker typing"])

# Scene and sound settings
for _s in SHOTS:
    if _s["id"] == "S2":
        _s.update(subject="Cadence's office: the building, then a side-on cut-away of its four floors and the 36 people working in them",
                  relationship="coming down from the street to the building, which opens into a side-on cut-away of the floors",
                  action="the building rises; its facade lifts away to show four floors of people at desks; five screens light and their faces catch the glow, then most; they type; tool badges pop; four steps appear above",
                  visible_state="5 of 36 people using AI → most of the office, building tools")
    if _s["id"] == "S3":
        _s.update(subject="one Cadence worker at their desk, buried in work, using the AI chat like a search engine",
                  relationship="side-on beside the worker at their desk, their monitor turned towards us",
                  action="piles labelled reporting, compliance and presentations rise around the desk; the worker types 'drawdown notice template' into the AI chat and it answers with a list of links",
                  visible_state="buried in work; AI used like a search engine")
    if _s["id"] == "S3b":
        _s.update(subject="the worker's screen: a search-style question and a list of links",
                  relationship="pushing in to the worker's screen",
                  action="the camera moves in on the links as the quote bubble lands above the screen")
    if _s["id"] == "S4":
        _s.update(action="emails slide into the inbox; labels land wrong, then flip right; the inbox gives way to one reply being drafted, tagged DRAFTED BY AI; a person's pointer clicks Send; badge: a person sends, nothing deleted; then 3,686 emails sorted in one week")

# Scene and sound settings
# a normal-sized monitor; books cover the screen; tab overload; single-line quotes with nothing overlapping
for _s in SHOTS:
    if _s["id"] == "S2":
        _s.update(subject="Cadence's office: a two-storey office-warehouse with a sawtooth roof, then a side-on cut-away of the 36 people working inside",
                  relationship="coming down from the street to the brick front, which lifts away into a side-on cut-away with depth (back benches by the windows, desk pods, a standing desk, a meeting table)",
                  action="the building rises; its brick front lifts away; five screens light and those faces catch the glow, then most of the office; lit people type; tool badges pop; four steps appear above the roof",
                  visible_state="5 of 36 people using AI → most of the office, building tools",
                  reason="the owner asked for a modern office seen side-on, not rows of identical stalls")
    if _s["id"] == "S3":
        _s.update(subject="one Cadence worker (the same person icon as the office, close up) at a normal desk and monitor",
                  relationship="side-on beside the worker at their desk; the monitor faces us",
                  action="the worker types; reporting books, a compliance pile and presentations land on and under the desk",
                  visible_state="buried in work",
                  label="REPORTING · COMPLIANCE · PRESENTATIONS",
                  reason="the obstacle, shown on a person the viewer just met in the office")
    if _s["id"] == "S3b":
        _s.update(subject="the worker's screen: a search-style question, a list of links, then tab after tab",
                  relationship="pushed in close on the monitor",
                  action="they type 'drawdown notice template'; the AI answers with links; six tabs and four windows pop open over it",
                  visible_state="AI used like a search engine",
                  label="drawdown notice template → Here are some links:",
                  camera=("move", (3380, 862), 3.0, "ev-push", 1.1),
                  reason="show on screen how they used AI: as a search box")
_i = [k for k, s_ in enumerate(SHOTS) if s_["id"] == "S3b"][0]
if not any(s_["id"] == "S3c" for s_ in SHOTS):
    SHOTS.insert(_i + 1, {"id": "S3c", "subject": "the worker buried: books stacked over the screen",
                          "relationship": "pulled back out to the desk, beside the worker",
                          "action": "more books land in front of the monitor until it is covered; the worker slumps; the team's words, then the operations manager's",
                          "visible_state": "a glorified Google search engine; we're not software engineers",
                          "label": "“a glorified Google search engine” / “We're not software engineers.”",
                          "camera": ("move", (3290, 820), 1.0, "ev-pullback", 0.7),
                          "reason": "the cost of using AI as a search box, in their own words"})
SFX = SFX + [
    S("sfx-tabs", "ev-tabs", "a run of soft clicks", "tab after tab opens", "tabs-v1.wav", "the search-engine habit piling up", "tick_run", 107, 0.9, -27),
    S("sfx-bury", "ev-bury", "books sliding onto a pile", "the books cover the screen", "bury-v1.wav", "buried in work", "paper_slide", 108, 0.45, -26),
]
SOUND = dict(SOUND, families_chosen=SOUND["families_chosen"] + ["clicks: tabs opening", "paper: books landing on the desk"])
