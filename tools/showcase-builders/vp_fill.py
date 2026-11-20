import os
"""Record agent viewpoint verdicts after inspecting each shot's landing frame. Usage: vp_fill.py SLUG verdicts.json"""
import json, sys
PACK = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
slug, vfile = sys.argv[1], sys.argv[2]
p = f"{PACK}/projects/{slug}/viewpoint-review.json"
d = json.load(open(p)); v = json.load(open(vfile))
for s in d["shots"]:
    r = v[s["shot"]]
    s["verdict"] = r.get("verdict", "delivered")
    s["image_shows"] = r["shows"]
    s["reviewed_by"] = f"operator agent (Claude), {__import__('datetime').date.today().isoformat()}; agent verdict from the landing frame, not human approval"
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
print(slug, {s["shot"]: s["verdict"] for s in d["shots"]})
