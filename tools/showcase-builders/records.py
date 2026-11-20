"""Write story-stage records for an example film from its plan module."""
import json, os, re, sys, importlib
PACK = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))


def ystr(s):
    return json.dumps(s, ensure_ascii=False)


def yaml(o, ind=0):
    sp = '  ' * ind
    out = []
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, dict) and v:
                out.append(f"{sp}{k}:"); out.append(yaml(v, ind + 1))
            elif isinstance(v, list) and v:
                out.append(f"{sp}{k}:")
                for it in v:
                    if isinstance(it, dict):
                        first = True
                        for kk, vv in it.items():
                            pre = f"{sp}  - " if first else f"{sp}    "
                            first = False
                            out.append(f"{pre}{kk}: {scalar(vv)}")
                    else:
                        out.append(f"{sp}  - {scalar(it)}")
            else:
                out.append(f"{sp}{k}: {scalar(v)}")
    return "\n".join(out)


def scalar(v):
    if v is None: return "null"
    if v is True: return "true"
    if v is False: return "false"
    if isinstance(v, (int, float)): return str(v)
    if isinstance(v, (list, dict)) and not v: return "[]" if isinstance(v, list) else "{}"
    if isinstance(v, list): return json.dumps(v, ensure_ascii=False)
    return ystr(v)


def write(plan):
    d = os.path.join(PACK, "projects", plan.SLUG)
    narr = open(os.path.join(d, "narration.txt")).read().strip() + "\n"
    # claims
    json.dump({"schema_version": 1, "project_id": plan.SLUG, "checked_at": plan.CHECKED, "status": "story_direction_approved",
               "claims": plan.CLAIMS}, open(os.path.join(d, "claims.json"), "w"), indent=2, ensure_ascii=False)
    # sources
    rows = "\n".join(f"| {s['id']} | {s['cite']} | {s['used']} | {s['type']} |" for s in plan.SOURCES)
    lim = "\n".join(f"- {x}" for x in plan.LIMITS)
    open(os.path.join(d, "SOURCES.md"), "w").write(f"# Sources · {plan.TITLE}\n\nChecked {plan.CHECKED_TEXT}.\n\n| ID | Source | Used for | Type |\n|---|---|---|---|\n{rows}\n\n## Limits the film keeps\n\n{lim}\n")
    # brief
    brief = dict(plan.BRIEF)
    brief = {"contract_version": 4, "project_id": plan.SLUG, **brief}
    open(os.path.join(d, "BRIEF.yaml"), "w").write(yaml(brief) + "\n")
    # visual story
    vs = json.load(open(os.path.join(d, "visual-story.json")))
    vs["beats"] = plan.BEATS
    vs["shots"] = shots_json(plan)
    json.dump(vs, open(os.path.join(d, "visual-story.json"), "w"), indent=2, ensure_ascii=False)
    # cue sheet
    cue = json.load(open(os.path.join(d, "music-cue-sheet.json")))
    cue["music_decision"] = plan.MUSIC
    cue["sound_design"] = plan.SOUND
    cue["sfx"] = plan.SFX
    json.dump(cue, open(os.path.join(d, "music-cue-sheet.json"), "w"), indent=2, ensure_ascii=False)
    # script with audit
    paras = narr.strip().split("\n\n")
    audit = "\n".join("| " + " | ".join(r) + " |" for r in plan.AUDIT)
    open(os.path.join(d, "SCRIPT.md"), "w").write(
        f"# Script · {plan.TITLE}\n\nNarrator: Take B house preset. {len(narr.strip())} characters.\n\n"
        + "\n\n".join(paras) + "\n\n## Line audit\n\n| # | Line | Job | Sets up | Pays off | Link to next |\n|---|---|---|---|---|---|\n" + audit + "\n")
    sb = "\n".join(f"### {s['id']} · {s['subject']}\n- Relationship: {s['relationship']}\n- Action: {s['action']}\n- Visible state: {s['visible_state']}\n- Camera: {s['camera'][0]} on `{s['camera'][3]}`, focus {list(s['camera'][1])}, scale {s['camera'][2]} — {s['reason']}\n" for s in plan.SHOTS)
    open(os.path.join(d, "STORYBOARD.md"), "w").write(f"# Storyboard · {plan.TITLE}\n\nWorld sets on one illustrated plane, joined by cuts and motivated moves. Built framings are checked by `npm run shots`.\n\n{sb}")
    print(plan.SLUG, "records written", len(narr.strip()), "chars")


def shots_json(plan, times=None):
    out = []
    for i, s in enumerate(plan.SHOTS):
        typ, focus, scale, ev = s["camera"][:4]
        cam = {"type": typ, "focus": list(focus), "scale": scale, "reason": s["reason"]}
        if i == 0: cam["at_sec"] = 0
        else: cam["event_id"] = ev
        if typ == "move": cam["duration_sec"] = s["camera"][4]
        o = {"id": s["id"], "subject": s["subject"], "viewer_relationship": s["relationship"], "action": s["action"], "visible_state": s["visible_state"]}
        if s.get("label"): o["visible_label"] = s["label"]
        o["camera"] = cam
        if i < len(plan.SHOTS) - 1:
            o["handoff"] = ("cut to " if plan.SHOTS[i + 1]["camera"][0] == "cut" else "move to ") + plan.SHOTS[i + 1]["subject"]
        out.append(o)
    return out


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(__file__))
    write(importlib.import_module(sys.argv[1]))
