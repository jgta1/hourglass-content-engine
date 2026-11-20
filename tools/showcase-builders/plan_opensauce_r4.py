import os
"""Open Sauce r4: value-led money hook and numbered examples."""
import copy
from plan_opensauce_r3 import *  # noqa
import plan_opensauce_r3 as _B

SLUG = "open-sauce-skills-r4"
TITLE = "The AI skills clients pay us thousands for, now free"
CHECKED = "2026-11-16"
CHECKED_TEXT = "16 November 2026 (pages retrieved 9–10 November 2026)"
SOURCES = copy.deepcopy(_B.SOURCES)
SOURCES[0]["used"] = "C01, C03, C10, C12, C13"
LIMITS = [
    "This is a promotional film for Hourglass's own free offer, narrated in Hourglass's voice ('us', 'our company'); claims are Hourglass's own.",
    "'Clients pay us thousands to set up the AI skills our company runs on' combines two lines of Hourglass's pages: 'The skills and playbooks clients pay us thousands to set up' and 'The skills that run Hourglass'.",
    "'What we've learned building AI for more than twenty companies' paraphrases 'from 20+ companies'. Not everything is shared: the page keeps the AI Brain, evals, client prompts and product code private.",
    "'Eleven skills' is the count listed on the skills page on 10 November 2026; recheck before publishing.",
    "The industry chips are the sectors listed on the Open Sauce page; they are not named clients.",
    "Price tags read $X,XXX: no invented amounts. Chats, email, competitor site and report are illustrations of what each skill does.",
    "The skills need a work email (Google or Microsoft) and join the Hourglass newsletter; the film says 'free with a work email'.",
]
CLAIMS = copy.deepcopy(_B.CLAIMS)
by = {c["id"]: c for c in CLAIMS}
by["C01"].update(wording="Clients pay Hourglass thousands to set up these skills; Open Sauce now gives them away free.")
by["C03"].update(wording="The skills run Hourglass and come from AI work at more than twenty companies.",
                 exact_source_text="The skills that run Hourglass, free in your Claude. … The skills and playbooks clients pay us thousands to set up, from 20+ companies.")
by["C04"].update(wording="Without a skill, each new chat needs the instructions again; a skill gives the same good answer every time.")
by["C09"].update(wording="The skills add to Claude or ChatGPT in about two minutes.")
CLAIMS += [
    C("C12", 2, "No engineers are needed: the skills add in a few clicks and the playbooks are written for teams with no engineers.", "S01",
      "Do I need to be technical? No. The skills add to Claude or ChatGPT in a few clicks, and the playbooks are written for teams with no engineers."),
    C("C13", 4, "Open Sauce also has step-by-step playbooks, with new ones added as they land.", "S01",
      "Every skill and playbook now, then each new one by email. … A playbook is a written how-to your team follows, step by step."),
]
LINES = {"C01": 1, "C03": 2, "C12": 2, "C04": 3, "C05": 3, "C02": 4, "C13": 4, "C06": 5, "C07": 6, "C08": 7, "C11": 8, "C09": 9, "C10": 9}
for c in CLAIMS:
    c["script_line"] = LINES[c["id"]]

BRIEF = copy.deepcopy(_B.BRIEF)
BRIEF["topic"] = "Hourglass gives away, for free, the AI skills clients pay it thousands to set up"
BRIEF["viewer_value"] = "The setup an AI firm charges thousands for, built from 20+ companies, free and usable today without engineers; three concrete examples and a way to make your own."
BRIEF["engagement_trigger"] = "Money first: what clients pay thousands for, now free."
BRIEF["story_hypothesis"] = "Leading on the price clients pay, then making it free, stops the scroll; explaining why skills matter keeps the viewer for the examples."
BRIEF["target_duration_sec"] = 90
BRIEF["directing"] = dict(BRIEF["directing"], poster_frame="Skill cards with $X,XXX price tags, FREE slammed across them",
    first_complete_idea_by_sec=3, hardest_comprehension_shot="why a skill matters: a chat wiping back to blank every time, replaced by one skill card",
    planned_stop="Start with one job, then the next",
    energy_curve=["money hook", "free", "credibility", "why it matters", "what's included", "three demonstrations", "meaning", "ask"],
    sync_points=["price tags slap on on 'thousands'", "tags tear off and FREE slams on 'free'", "industry chips pour in on 'twenty companies'", "the stack drops into the AI window on 'your team'", "chat wipes on 'from scratch'", "skill card on 'A skill'", "1, 2, 3 on 'Here are three'"])
BRIEF["story_clarity"] = dict(BRIEF["story_clarity"], governing_question="What do clients pay thousands for, and why would my team want it now it's free?",
    plain_language_retelling="Clients pay Hourglass thousands to set up the AI skills it runs on; now they're free. They come from AI work at 20+ companies and need no engineers. A skill matters because every new chat starts from scratch; a skill does one job your way every time. There are eleven plus playbooks. Three examples: make AI writing sound human, map how a competitor wins customers, and turn your own weekly job into a skill.")
BRIEF["story_clarity"]["ending"] = dict(BRIEF["story_clarity"]["ending"], opening_payoff="The 'free' from the money hook is delivered with how to get it.")

BEATS = copy.deepcopy(_B.BEATS)
BEATS[0]["states"] = [
    {"role": "evidence", "visible_state": "a chat wipes back to blank and the instructions are typed again", "event_id": "ev-scratch", "visible_label": "New chat"},
    {"role": "interpretation", "visible_state": "one skill card replaces the retyping", "event_id": "ev-skill-replaces", "visible_label": "Your way, every time"},
    {"role": "consequence", "visible_state": "three teammates run the same skill and get matching reports", "event_id": "ev-three-runs", "visible_label": "Same every time"},
]
BEATS[0]["original_meaning"] = "Each new chat starts blank, so the same instructions are typed again."
BEATS[1] = {"id": "free-value", "role": "context", "kind": "state_change", "source_claims": ["C01", "C03"],
    "viewer_understanding": "Skills that clients pay thousands for are now free.",
    "original_meaning": "The company's working skill cards, each priced $X,XXX.",
    "changed_meaning": "The price tags tear off under a FREE stamp.",
    "consequence": "What 20+ companies taught Hourglass drops into your team's AI.",
    "factual_limit": "Placeholder prices; no invented amounts.",
    "states": [{"role": "before", "visible_state": "price tags on the skill cards", "event_id": "ev-thousands"},
               {"role": "after", "visible_state": "tags torn off, FREE stamped", "event_id": "ev-free-stamp"}]}

SHOTS = copy.deepcopy(_B.SHOTS)
SHOTS[0] = {"id": "S1", "subject": "the AI skills the company runs on", "relationship": "close on the live stack of skill cards", "action": "cards light up in a ripple; $X,XXX tags slap onto them; on 'free' the tags tear away and FREE slams across", "visible_state": "what clients pay thousands for is free", "label": "FREE", "camera": ("cut", (1100, 800), 1.0, "ev-open"), "reason": "money first, in motion from frame one"}
SHOTS.insert(1, {"id": "S1b", "subject": "what 20+ companies taught Hourglass", "relationship": "facing the stack as industries pour in", "action": "industry chips stream into the stack; '20+ companies' counts up; the stack drops into a team's AI window", "visible_state": "learned at 20+ companies, ready for your team", "label": "20+ companies", "camera": ("cut", (5500, 2700), 1.0, "ev-learned"), "reason": "credibility and 'today, no engineers' made visible"})
for s in SHOTS:
    if s["id"] == "S2":
        s.update(subject="a new AI chat", relationship="facing the chat window", action="the chat wipes to blank and the instructions are typed again, three times; one skill card replaces them", visible_state="a skill ends starting from scratch", camera=("cut", (3300, 800), 1.0, "ev-why"))
    if s["id"] == "S8":
        s.update(relationship="facing three setup facts", action="Claude or ChatGPT · about 2 minutes · free with a work email, each lighting on its word")
    if s["id"] == "S3":
        s.update(action="eleven named skill cards arrive in order, a playbooks shelf and 'more on the way' slots join, then three light as 1, 2, 3", visible_state="eleven skills plus playbooks; three shown")

AUDIT = [
    ("1", "\"Clients pay us thousands… for free.\"", "Hook: money, then free", "Why they're worth it (2–3)", "—", "But: why should my team care?"),
    ("2", "\"…what we've learned building AI for more than twenty companies… no engineers.\"", "Credibility and ease", "The examples", "'Our company runs on' (1)", "But: what does a skill actually fix?"),
    ("3", "\"Here's why that matters. Every new chat, AI starts from scratch. A skill is…\"", "The problem, and what a skill is", "The examples (5–7); the skill maker (7)", "Why it's worth paying for (1)", "Therefore: what's included"),
    ("4", "\"There are eleven, plus step-by-step playbooks… Here are three.\"", "Scale, and a promise of three", "The numbered examples", "'These skills' (1)", "Therefore: the first"),
    ("5", "\"The first cleans up anything AI has written…\"", "Example 1: credibility of what you send", "—", "The problem (3)", "And beyond writing:"),
    ("6", "\"The second studies a competitor…\"", "Example 2: winning customers", "—", "Value (1)", "And the biggest one:"),
    ("7", "\"And the third, the skill maker…\"", "Example 3: your own skills", "The meaning (8)", "Starting from scratch (3)", "Therefore: why it matters"),
    ("8", "\"Start with one job, then the next…\"", "Meaning", "The ask (9)", "Example 3 (7)", "—"),
    ("9", "\"…about two minutes… free with a work email. Which job…?\"", "Ease, then the ask", "—", "'Free' (1)", "—"),
]

# ---- hook and why-it-matters sounds (owner review 16 Nov 2026: hook through sound as well as picture)
_drop = {"sfx-lines", "sfx-thousands", "sfx-zero", "sfx-free", "sfx-chat", "sfx-good", "sfx-retype"}
SFX = [s for s in _B.SFX if s["id"] not in _drop] + [
    S("sfx-open", "ev-open", "a run of soft taps", "the skill cards light up in a ripple from frame one", "open-ripple-v1.wav", "the hook moves and sounds from frame one", "tick_run", 151, 1.1, -21),
    S("sfx-tags", "ev-thousands", "a quick run of taps", "$X,XXX price tags slap onto the cards", "tags-v1.wav", "the money lands", "tick_run", 152, 0.7, -20),
    S("sfx-tear", "ev-tags-off", "a fast air pass", "the price tags tear away", "tear-v1.wav", "giving them away", "air_pass", 153, 0.45, -21),
    S("sfx-free", "ev-free-stamp", "a stamp with weight", "FREE slams across the stack", "free-stamp-v2.wav", "the hook's contrast lands", "impact", 154, 1.2, -17),
    S("sfx-chips", "ev-learned", "a run of soft taps", "industry chips stream into the stack", "chips-v1.wav", "20+ companies of experience pouring in", "tick_run", 155, 1.4, -23),
    S("sfx-drop", "ev-team", "soft arrival", "the stack drops into the team's AI window", "drop-v1.wav", "ready for your team", "ui_arrive", 156, 0.16, -22),
    S("sfx-wipe", "ev-scratch", "a fast air pass", "the chat wipes back to blank", "wipe-v1.wav", "starting from scratch", "air_pass", 157, 0.45, -23),
    S("sfx-retype", "ev-retype", "keyboard ticks", "the instructions are typed again", "retype-v3.wav", "the tedium is audible", "pen_ticks", 158, 0.9, -22),
    S("sfx-three", "ev-three", "soft taps", "1, 2, 3 light on the chosen skills", "three-v1.wav", "the promise of three", "tick_run", 159, 0.5, -23),
    S("sfx-rise", "ev-now", "rising air", "the price tags start to lift and tremble", "rise-v1.wav", "tension before 'free'", "riser", 160, 1.9, -25),
    S("sfx-noeng", "ev-no-eng", "a rubber stamp", "NO ENGINEERS NEEDED stamps onto the team's AI window", "noeng-v1.wav", "ease made definite", "rubber_stamp", 161, 0.4, -22),
    S("sfx-playbooks", "ev-playbooks", "soft paper slide", "playbooks slide onto the shelf", "playbooks-v1.wav", "more than skills", "paper_slide", 162, 0.38, -24),
]
SFX = [s for s in SFX if s["id"] != "sfx-fact3"]
for s in SFX:
    if s["id"] == "sfx-tags": s["count"] = 6
    if s["id"] == "sfx-open": s["count"] = 6
    if s["id"] == "sfx-three": s["count"] = 3
    if s["id"] == "sfx-chips": s["count"] = 10
    if s["id"] == "sfx-fact2": s.update(sync_point="'Free with a work email' lights")
SOUND = dict(_B.SOUND, principle="Hook sounds from frame one (ripple, price tags, tear, FREE impact), then light tactile micro-sounds on each meaningful arrival and change.")
MUSIC = dict(_B.MUSIC, track_offset_sec=115.0)
