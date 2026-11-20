"""Write a plan's SFX list into the project's cue sheet (keeps music decision and sound design)."""
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
PACK = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
plan = importlib.import_module(sys.argv[1])
p = os.path.join(PACK, "projects", plan.SLUG, "music-cue-sheet.json")
cue = json.load(open(p))
old = {s["id"]: s for s in cue["sfx"]}
cue["sfx"] = [dict(s, **({"start": old[s["id"]]["start"]} if s["id"] in old and "start" in old[s["id"]] else {})) for s in plan.SFX]
cue["sound_design"] = plan.SOUND
cue["music_decision"] = plan.MUSIC
json.dump(cue, open(p, "w"), indent=2, ensure_ascii=False)
print(plan.SLUG, len(cue["sfx"]), "cues")
