import sys, os, json, html
sys.path.insert(0, os.path.dirname(__file__))
from filmlib import Film, HEAD, atmosphere
import plan_cadence as P
import records

# A Take B pickup supplies the exact ending quote ("you need to have someone"); two words
# are inserted after index 209, so indices written against the original take are remapped here.
f = Film(P.SLUG, offset=0.15, narration="narration-take-b-ending-pickup-01.mp3",
         timings="word-timings-take-b-ending-pickup-01.json",
         timing_label="Take B provider alignment (original take, plus the ending pickup's own provider alignment from 81.34 s)")
R = lambda i: i + 2 if i >= 210 else i
f.splice = {"pickup_dir": "pickups/ending-01/assets/audio/generated", "cut_at_sec": 81.36, "pickup_from_sec": 0.02,
            "first_words": "As their operations manager says"}
T = lambda i: f.t(R(i))
E = f.e
N = len(f.words)
t_speech_end = E(N - 1)
DUR = round(t_speech_end + 3.4, 2)

ev = {}
def EV(id, time, desc):
    ev[id] = round(time, 3); f.ev(id, time, desc)
EV("ev-pipeline", 0.0, "Property tiles slide along the pipeline")
EV("ev-1bn", T(1), "$1bn stamps over the pipeline (word: billion-dollar)")
EV("ev-1bn-land", T(1) + 1.15, "$1bn lands as the count finishes")
EV("ev-office", T(4), "An office building rises at the end of the pipeline as the camera comes down to it (words: run by thirty-six)")
EV("ev-inside", T(7), "The facade lifts away: a side-on cut-away of four floors, 36 people working at their desks (word: people)")
EV("ev-five-lit", T(10), "Five people's screens light with AI (word: five)")
EV("ev-flood", T(18), "Most of the office lights up with AI (word: most)")
EV("ev-tools", T(29), "Tool icons pop above desks (word: building)")
EV("ev-steps-preview", T(33), "Four numbered steps appear above the office (word: Here's)")
EV("ev-before", T(38), "Cut: one worker side-on at their desk, monitor turned towards us (word: Cadence)")
EV("ev-piles", T(46), "Piles labelled reporting, compliance, presentations rise around the worker (word: reporting)")
EV("ev-typing", T(52), "The worker types 'drawdown notice template' into the AI chat, like a search (word: used)")
EV("ev-results", T(53) + 0.3, "The query jumps up into the chat; the AI answers with a list of links (word: AI)")
EV("ev-push", T(50), "Camera pushes in to the worker's screen (words: Its team)")
EV("ev-tabs", ev["ev-results"] + 0.45, "Tab after tab opens over the answer: search results, a template, an explainer, a forum post")
EV("ev-bury", T(63), "More books land and cover the screen (words: As their operations manager put it)")
EV("ev-search", T(58), "Search box with the quote 'a glorified Google search engine' (word: a glorified)")
EV("ev-pullback", ev["ev-search"] - 0.75, "Camera pulls back out to the desk as the windows pile up")
EV("ev-not-engineers", T(69), "Quote card: 'We're not software engineers.' (word: We're)")
EV("ev-step1", T(73), "Cut: step 1, the assistants' inbox (word: First)")
EV("ev-inbox-fill", T(78), "Emails arrive one by one in the assistants' inbox (words: the executive)")
EV("ev-labels-wrong", T(85), "Labels land, some in the wrong place (word: labelled)")
EV("ev-label-corrected", T(91), "Labels snap to the right folders (word: sorted)")
EV("ev-draft-reply", T(100), "The inbox gives way to a reply being drafted, tagged DRAFTED BY AI (word: drafted)")
EV("ev-lock", T(104), "A person's pointer clicks Send; badge: a person sends, nothing deleted (word: never)")
EV("ev-email-count", T(113), "The draft gives way to the figure: 3,686 emails sorted in one week (words: more than three and a half thousand)")
EV("ev-step2", T(121), "Cut: step 2, the company brain (word: Second)")
EV("ev-sharepoint", T(128), "A line draws from the brain to SharePoint (word: SharePoint)")
EV("ev-email-link", T(130), "A line draws to email (word: email)")
EV("ev-backup", T(133), "A copy travels down to Cadence's GitHub (words: backed up)")
EV("ev-step3", T(139), "Cut: step 3, shared skills (word: Third)")
EV("ev-signoff-tick", T(146), "The sign-off sheet fills and ticks (word: sheets)")
EV("ev-drawdown", T(148), "A drawdown notice drafts itself (word: drawdown)")
EV("ev-shared", T(149) + 0.4, "Copies go out to desks across the office")
EV("ev-step4", T(150), "Cut: step 4, the team calendar (word: Fourth)")
EV("ev-sessions", T(156), "Sessions mark every second week (words: every fortnight)")
EV("ev-team-tools", T(162), "Team avatars pick up tools (word: build)")
EV("ev-team", T(165), "Cut: what the team built (words: Then the team)")
EV("ev-finance-site", T(176), "The finance site assembles: bars grow (word: built)")
EV("ev-deal-drag", T(184), "An email is dragged into the deal box (word: deal)")
EV("ev-deal-folders", T(185), "The deal and its folders appear (words: sets itself up)")
EV("ev-presentations", T(193), "Quote: half the time, at least (word: half)")
EV("ev-quote", T(198), "Cut: the operations manager's quote (word: As)")
EV("ev-callback", T(214), "Cut: the search box from the opening returns (words: If your team)")
EV("ev-cta-turn", T(222), "The search box turns green and becomes Talk to Hourglass (word: search box)")
EV("ev-endcard", T(224), "End card: wordmark and call offer (words: talk to Hourglass)")

breaks = [4, 8, 15, 23, 28, 33, 38, 43, 50, 58, 63, 69, 73, 78, 82, 89, 98, 102, 108, 113, 121, 125, 131, 139, 145, 150, 158, 165, 170, 176, 182, 191, 198, 203, 208, 214, 224]
breaks = [R(b) for b in breaks]
f.captions(breaks)

CAM = {
    "S1": ("cut", (1100, 540), 1.3, "ev-pipeline", 0),
    "S2": ("move", (1055, 960), 0.9, "ev-office", 1.6),
    "S3": ("cut", (3290, 820), 1.0, "ev-before", 0),
    "S3b": ("move", (3380, 862), 3.0, "ev-push", 1.1),
    "S3c": ("move", (3290, 820), 1.0, "ev-pullback", 0.7),
    "S4": ("cut", (1100, 2720), 1.0, "ev-step1", 0),
    "S5": ("cut", (3300, 2720), 1.0, "ev-step2", 0),
    "S6": ("cut", (1100, 4620), 1.0, "ev-step3", 0),
    "S7": ("cut", (3300, 4620), 1.0, "ev-step4", 0),
    "S8": ("cut", (1100, 6520), 1.0, "ev-team", 0),
    "S9": ("cut", (3300, 6520), 1.0, "ev-quote", 0),
    "S10": ("cut", (5500, 2700), 1.0, "ev-callback", 0),
    "S11": ("cut", (5500, 800), 1.0, "ev-endcard", 0),
}
CENTRES = {1100, 3300, 5500}  # frame balance: content [c-450, c+390] sits centred at x 120..960
CAM = {k: (v[0], ((v[1][0] - 30) if v[1][0] in CENTRES else v[1][0], v[1][1]), *v[2:]) for k, v in CAM.items()}
FOCUS_X = {'S1': 1100, 'S4': 1085, 'S5': 3300, 'S6': 1090, 'S7': 3250, 'S8': 1085, 'S9': 3300}  # per-shot horizontal balance from the measured frame margins (picture_off_centre)
CAM = {k: (v[0], (FOCUS_X.get(k, v[1][0]), v[1][1]), *v[2:]) for k, v in CAM.items()}
for s in P.SHOTS:
    typ, focus, scale, e, dur = CAM[s["id"]]
    s["camera"] = (typ, focus, scale, e, dur) if typ == "move" else (typ, focus, scale, e)

BG = "#0b1513"; CREAM = "#f7f6f2"; MUT = "#a3b5ab"; GRN = "#10A37F"; GRN2 = "#5fd3ae"; AMB = "#E0A43A"; RED = "#E5484D"
PANEL = "#13241f"; LINE = "#2f4a42"; DARK = "#0f1d19"; WARM = "#d8c9b4"

def tx(x, y, s, size, fill=CREAM, cls="sans", anchor="start", ess=True, id=None, weight=None, extra=""):
    a = f' id="{id}"' if id else ""
    w = f' font-weight="{weight}"' if weight else ""
    e = " data-hg-essential" if ess else ""
    return f'<text{a}{e} x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w} {extra}>{html.escape(s)}</text>'

def step_head(x, y, num, title):
    return f'<g class="stepHead">{tx(x, y + 150, num, 150, GRN2, "serif", "start")}{tx(x + 110, y + 120, title, 54, CREAM, weight=600)}</g>'

# ---------- SET A: pipeline street → the Cadence office (round 7: a modern two-storey office-warehouse seen side-on, with depth)
def tile_icon(i):
    k = i % 4
    if k == 0:   # house
        return f'<path d="M22 100 L22 52 L60 24 L98 52 L98 100 Z" fill="none" stroke="{WARM}" stroke-width="4"/><rect x="50" y="70" width="20" height="30" fill="none" stroke="{WARM}" stroke-width="3"/>'
    if k == 1:   # townhouses
        return "".join(f'<path d="M{14 + j * 42} 100 L{14 + j * 42} 54 L{35 + j * 42} 36 L{56 + j * 42} 54 L{56 + j * 42} 100" fill="none" stroke="{WARM}" stroke-width="4"/>' for j in range(3))
    if k == 2:   # apartments
        return f'<rect x="34" y="18" width="62" height="82" fill="none" stroke="{WARM}" stroke-width="4"/>' + "".join(f'<rect x="{44 + (j % 3) * 16}" y="{28 + (j // 3) * 18}" width="9" height="9" fill="{WARM}" opacity=".7"/>' for j in range(12))
    return f'<rect x="26" y="40" width="44" height="60" fill="none" stroke="{WARM}" stroke-width="4"/><rect x="74" y="22" width="34" height="78" fill="none" stroke="{WARM}" stroke-width="4"/><path d="M14 100 h110" stroke="{WARM}" stroke-width="4"/>'
tiles = "".join(f'<g transform="translate({560 + i * 170} 380)"><rect width="150" height="120" rx="14" fill="#1b2c27" stroke="{LINE}" stroke-width="3"/>{tile_icon(i)}</g>' for i in range(12))
SKIN = "#3d524a"; SKIN_LIT = "#a9dcc8"; PANTS = "#1f2f2a"; CHAIR = "#17251f"; DESK = "#2a3d36"; TIMBER = "#3a2c20"
BRICK = "#2b2420"; MORTAR = "#3a302a"; GLASS = "#173029"; LEAF = "#2f5a49"; LEAF2 = "#24493b"

def worker(x, fy, rc, s=0.8, facing=1, kind="desk", tone=SKIN, op=1.0):
    """The house person icon: seated (or standing) in profile, facing right (facing=-1 mirrors), local floor = 0.
    kind: desk (own desk + monitor turned to us), stand (standing desk), table (laptop on a shared table), none (no furniture)."""
    T_ = f'translate({x} {fy}) scale({s * facing} {s})'
    stand = kind == "stand"
    out = [f'<g transform="{T_}" opacity="{op}">']
    if stand:
        out.append(f'<path d="M-6 -2 L-4 -72 M8 -2 L5 -72" stroke="{PANTS}" stroke-width="11" stroke-linecap="round"/>')
        mon_pts, glow_pts = "44,-150 74,-144 74,-112 44,-116", "44,-148 6,-160 6,-132 44,-112"
        up = (f'<path id="body{rc}" d="M-16 -70 Q-20 -122 -2 -132 L10 -130 Q18 -102 10 -70 Z" fill="{tone}"/>'
              f'<circle id="head{rc}" cx="3" cy="-150" r="15" fill="{tone}"/>'
              f'<path id="arm{rc}" d="M2 -124 L20 -102 L44 -104" fill="none" stroke="{tone}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
        furn = (f'<rect x="24" y="-98" width="72" height="7" rx="2" fill="{DESK}"/><rect x="82" y="-91" width="6" height="91" fill="{DESK}"/>'
                f'<rect x="56" y="-112" width="5" height="14" fill="#3a4f47"/>')
    else:
        out.append(f'<rect x="-36" y="-100" width="9" height="56" rx="4" fill="{CHAIR}"/><rect x="-38" y="-50" width="50" height="9" rx="4" fill="{CHAIR}"/>'
                   f'<rect x="-14" y="-42" width="7" height="34" fill="{CHAIR}"/><path d="M-32 -6 H16" stroke="{CHAIR}" stroke-width="6" stroke-linecap="round"/>'
                   f'<path d="M-10 -46 L30 -48 L32 -8" fill="none" stroke="{PANTS}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
        mon_pts, glow_pts = "40,-122 70,-116 70,-84 40,-88", "40,-120 6,-132 6,-104 40,-84"
        if kind == "table":
            mon_pts, glow_pts = "46,-100 64,-97 62,-75 46,-78", "46,-98 6,-130 6,-104 46,-78"
        up = (f'<path id="body{rc}" d="M-24 -46 Q-28 -98 -4 -106 L8 -104 Q16 -76 6 -46 Z" fill="{tone}"/>'
              f'<circle id="head{rc}" cx="3" cy="-124" r="15" fill="{tone}"/>'
              f'<path id="arm{rc}" d="M0 -98 L18 -76 L44 -78" fill="none" stroke="{tone}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
        furn = ""
        if kind == "desk":
            furn = (f'<rect x="22" y="-70" width="72" height="8" rx="2" fill="{DESK}"/><rect x="84" y="-62" width="6" height="62" fill="{DESK}"/>'
                    f'<rect x="30" y="-75" width="24" height="4" rx="1" fill="#3a4f47"/><rect x="64" y="-88" width="5" height="18" fill="#3a4f47"/>')
        if kind == "table":
            furn = f'<rect x="40" y="-76" width="26" height="4" rx="1" fill="#3a4f47"/>'
    if kind != "none":
        out.append(f'<polygon id="glow{rc}" points="{glow_pts}" fill="{GRN}" opacity="0"/>')
    out.append(f'<g id="up{rc}">{up}</g>')
    if kind != "none":
        out.append(furn + f'<polygon id="mon{rc}" points="{mon_pts}" fill="#1a2723" stroke="{LINE}" stroke-width="2"/>')
    out.append('</g>')
    return "".join(out)

def plant(x, base, h=1.0, big=False):
    w = 30 if big else 22
    leaves = "".join(f'<ellipse cx="{x + dx * h}" cy="{base - 36 * h - dy * h}" rx="{(15 if big else 11) * h}" ry="{(30 if big else 22) * h}" fill="{LEAF if k % 2 else LEAF2}" transform="rotate({rot} {x + dx * h} {base - 36 * h - dy * h})"/>'
                     for k, (dx, dy, rot) in enumerate([(-14, 24, -30), (14, 26, 28), (0, 44, 0), (-8, 6, -55), (10, 8, 50)]))
    return f'<g>{leaves}<path d="M{x - w / 2} {base - 34 * h} L{x + w / 2} {base - 34 * h} L{x + w / 2 - 4} {base} L{x - w / 2 + 4} {base} Z" fill="#4a3b2c"/></g>'

def pendant(x, top):
    return (f'<path d="M{x} {top} V{top + 36}" stroke="#2c4039" stroke-width="3"/><path d="M{x - 16} {top + 50} L{x - 9} {top + 36} H{x + 9} L{x + 16} {top + 50} Z" fill="#3b3324"/>'
            f'<ellipse cx="{x}" cy="{top + 58}" rx="70" ry="16" fill="{WARM}" opacity=".08"/>')

FLOORS = [1088, 1420]                  # upper and ground floor lines; building x 590..1520, y 756..1420
S_FRONT, S_BACK = 0.9, 0.5
FRONT = [  # (id, x, facing, kind) per floor: desk pods face each other, a standing desk, a meeting table
    [("F00", 650, 1, "desk"), ("F01", 812, -1, "desk"), ("F02", 960, 1, "stand"), ("F03", 1100, 1, "desk"), ("F04", 1262, -1, "desk"), ("F05", 1400, 1, "desk")],
    [("F10", 650, 1, "desk"), ("F11", 812, -1, "desk"), ("F12", 935, 1, "table"), ("F13", 1115, -1, "table"), ("F14", 1205, 1, "stand"), ("F15", 1390, 1, "desk")],
]
BACK = [[(f"B{fl}_{i}", 630 + i * 78, -1 if i in (3, 8) else 1) for i in range(12)] for fl in range(2)]
ALL = {}
for fl in range(2):
    for rc, x, fc, kind in FRONT[fl]:
        ALL[rc] = (fl, x, fc, kind, S_FRONT)
    for rc, x, fc in BACK[fl]:
        ALL[rc] = (fl, x, fc, "desk", S_BACK)
assert len(ALL) == 36
lit5 = ["F02", "F04", "F11", "F15", "B0_7"]
unlit = ["B0_1", "B0_10", "B1_4", "B1_9"]
flood = [rc for rc in ALL if rc not in lit5 and rc not in unlit]
toolset = ["F00", "F03", "F05", "F10", "F12", "F14", "B0_5", "B1_2"]
def head_xy(rc):
    fl, x, fc, kind, s = ALL[rc]
    base = FLOORS[fl] - (110 if rc.startswith("B") else 0)
    return x + 3 * s * fc, base - (150 if kind == "stand" else 124) * s, s

floors_in, people = [], []
for fl, fy in enumerate(FLOORS):
    top = 756 if fl == 0 else 1098
    win = "".join(f'<rect x="{x0}" y="{top + 34}" width="{w}" height="118" fill="{GLASS}"/>'
                  + "".join(f'<circle cx="{x0 + 20 + j * 46}" cy="{top + 112}" r="{18 + (j % 2) * 8}" fill="#183229"/>' for j in range(int(w / 46)))
                  + "".join(f'<rect x="{x0 + j * 58}" y="{top + 34}" width="4" height="118" fill="#0d1714"/>' for j in range(int(w / 58) + 1))
                  + f'<rect x="{x0}" y="{top + 92}" width="{w}" height="4" fill="#0d1714"/>'
                  for x0, w in ([(620, 290), (930, 260), (1210, 280)] if fl == 0 else [(620, 290), (1190, 300)]))
    extra = ""
    if fl == 1:  # ground floor: a wall screen behind the meeting table
        extra = (f'<rect x="964" y="{top + 44}" width="132" height="78" rx="4" fill="#0f1a17" stroke="#2c4039" stroke-width="3"/>'
                 f'<rect x="976" y="{top + 56}" width="108" height="54" fill="#15302a"/><path d="M984 {top + 98} l22 -18 l18 10 l26 -24 l24 12" stroke="{GRN}" stroke-width="3" fill="none" opacity=".6"/>')
    floor_band = (f'<polygon points="606,{fy - 110} 1504,{fy - 110} 1504,{fy} 606,{fy}" fill="#1c1813"/>'
                  + "".join(f'<rect x="606" y="{fy - k}" width="898" height="2" fill="#2e261e" opacity=".8"/>' for k in (84, 56, 28)))
    lamps = "".join(pendant(x, top) for x in (720, 960, 1200, 1430))
    floors_in.append(f'<g>{win}{extra}{floor_band}{lamps}'
                     f'{plant(612, fy - 110, 1.25, True)}{plant(1492, fy - 110, 1.2, True)}</g>')
    back = "".join(worker(x, fy - 110, rc, S_BACK, fc, "desk", SKIN, .8) for rc, x, fc in BACK[fl])
    front = "".join(worker(x, fy, rc, S_FRONT, fc, kind) for rc, x, fc, kind in FRONT[fl])
    table = (f'<rect x="958" y="{fy - 66}" width="132" height="8" rx="3" fill="{TIMBER}"/><rect x="1020" y="{fy - 58}" width="8" height="58" fill="#2a2119"/>'
             f'<path d="M998 {fy - 2} H1050" stroke="#2a2119" stroke-width="6" stroke-linecap="round"/>') if fl == 1 else ""
    plants = plant(880, fy, 1.0) + (plant(1330, fy, 1.0) if fl == 0 else plant(1305, fy, 1.0))
    people.append(f'<g>{back}{table}{front}{plants}</g>')

roof = "".join(f'<polygon points="{590 + j * 186},756 {590 + j * 186},702 {776 + j * 186},756" fill="#2a4038" stroke="#3c5a50" stroke-width="3" stroke-linejoin="round"/>'
               f'<rect x="{590 + j * 186}" y="702" width="8" height="54" fill="#5fa894" opacity=".8"/>' for j in range(5))
facade_wins = "".join(
    f'<g><rect x="{x0}" y="{top + 52}" width="176" height="210" fill="{"#3b3324" if (j + fl) % 3 == 0 else "#18302a"}"/>'
    + "".join(f'<rect x="{x0 + k * 58}" y="{top + 52}" width="6" height="210" fill="#0b0f0e"/>' for k in range(4))
    + "".join(f'<rect x="{x0}" y="{top + 52 + k * 70}" width="176" height="6" fill="#0b0f0e"/>' for k in range(4)) + '</g>'
    for fl, top in enumerate([756, 1098]) for j, x0 in enumerate([640, 860, 1080, 1300]) if not (fl == 1 and j == 2))
facade = (f'<rect x="590" y="756" width="930" height="664" fill="{BRICK}" stroke="#2c4039" stroke-width="4"/>'
          + "".join(f'<rect x="592" y="{y}" width="926" height="2" fill="{MORTAR}" opacity=".45"/>' for y in range(772, 1420, 18))
          + facade_wins
          + f'<rect x="1090" y="1180" width="156" height="240" fill="#18302a"/><rect x="1166" y="1180" width="5" height="240" fill="#0b0f0e"/>'
          + f'<rect x="590" y="1088" width="930" height="10" fill="#1d1915"/>')
tools = "".join((lambda hx, hy, s: f'<g id="tool{n}"><circle cx="{hx:.0f}" cy="{hy - 30 * s / 0.9:.0f}" r="{16 if s > .6 else 12}" fill="{AMB}"/>'
                 f'<path d="M{hx - 6 * s / 0.9:.0f} {hy - 30 * s / 0.9:.0f} l{6 * s / 0.9:.0f} {6 * s / 0.9:.0f} l{9 * s / 0.9:.0f} {-12 * s / 0.9:.0f}" stroke="#1a1206" stroke-width="4" fill="none"/></g>')(*head_xy(rc))
                for n, rc in enumerate(toolset))
setA = f'''
<g id="setA">
 <g id="tiles">{tiles}</g>
 <g id="roof">{roof}</g>
 <g id="facade">{facade}</g>
 <g id="office">
  <rect x="590" y="756" width="930" height="664" fill="#12201c" stroke="#2c4039" stroke-width="4"/>
  {"".join(floors_in)}
  <rect x="590" y="1088" width="930" height="10" fill="#2b241d"/>
  {"".join(people)}
  <rect x="590" y="756" width="16" height="664" fill="{BRICK}"/><rect x="1504" y="756" width="16" height="664" fill="{BRICK}"/>
 </g>
 <path d="M440 1429 H1760" stroke="#2c4039" stroke-width="4"/>
 <g id="tools">{tools}</g>
 <g id="bnStamp"><rect x="790" y="506" width="620" height="186" rx="20" fill="rgba(11,21,19,.92)" stroke="{AMB}" stroke-width="5"/>
  <text id="bnCount" data-hg-essential data-hg-claims="C01" x="1100" y="609" class="serif" font-size="104" fill="{CREAM}" text-anchor="middle">$1bn</text>
  {tx(1100, 672, "PROPERTY PIPELINE", 30, AMB, "mono", "middle")}</g>
 <g id="officeTag"><rect x="640" y="600" width="600" height="64" rx="14" fill="{PANEL}"/>{tx(664, 645, "36 PEOPLE ·", 36, CREAM, "mono")}<text id="fiveCount" data-hg-essential data-hg-claims="C02" x="930" y="645" class="mono" font-size="36" fill="{GRN2}">5 USING AI</text></g>
 <g id="officeTag2"><rect x="640" y="600" width="600" height="64" rx="14" fill="#0d3a2e"/>{tx(664, 645, "7 WEEKS · MOST USING AI", 36, GRN2, "mono")}</g>
 <g id="stepsRow">{"".join(f'<g><circle cx="{770 + k * 190}" cy="630" r="44" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>{tx(770 + k * 190, 649, str(k + 1), 54, GRN2, "serif", "middle")}</g>' for k in range(4))}</g>
</g>'''

# ---------- SET B: the same person icon, close: one Cadence worker at a normal desk, buried, using AI like a search engine
def bubble_path(x0, y0, w, h, r, tail_x, tip):
    x1, y1 = x0 + w, y0 + h
    return (f"M{x0 + r} {y0} H{x1 - r} Q{x1} {y0} {x1} {y0 + r} V{y1 - r} Q{x1} {y1} {x1 - r} {y1} "
            f"H{tail_x + 46} L{tip[0]} {tip[1]} L{tail_x} {y1} H{x0 + r} Q{x0} {y1} {x0} {y1 - r} V{y0 + r} Q{x0} {y0} {x0 + r} {y0} Z")
def card_path(x0, y0, w, h, r):
    x1, y1 = x0 + w, y0 + h
    return f"M{x0 + r} {y0} H{x1 - r} Q{x1} {y0} {x1} {y0 + r} V{y1 - r} Q{x1} {y1} {x1 - r} {y1} H{x0 + r} Q{x0} {y1} {x0} {y1 - r} V{y0 + r} Q{x0} {y0} {x0 + r} {y0} Z"
BOOKC = ["#e8e1d4", "#b8925a", "#9fb6c9", "#cfc6b7", "#7d9a8c", "#d9c39a"]
def stack(cx, base, specs, sid):
    """specs: list of (width, height, phase) bottom-up; each book is its own rect so phases can drop in."""
    out, y = [], base
    for k, (w, h, ph) in enumerate(specs):
        y -= h
        off = ((k * 7) % 11) - 5
        out.append(f'<rect class="bk-{sid}-{ph}" x="{cx - w / 2 + off}" y="{y}" width="{w}" height="{h - 2}" rx="2" fill="{BOOKC[(k + len(sid)) % len(BOOKC)]}"/>')
    return f'<g id="{sid}">{"".join(out)}</g>'
# stack0/1 in front of the monitor: 2 books early (below the screen), then 4 at the pull-back, then 6 more at "As their operations manager"
st0 = stack(3318, 970, [(136, 15, 1), (128, 16, 1), (140, 14, 2), (124, 17, 2), (134, 15, 2), (128, 16, 2)] + [(130 + (k % 3) * 6, 15, 3) for k in range(6)], "stack0")
st1 = stack(3446, 970, [(130, 16, 1), (138, 14, 1), (126, 17, 2), (134, 15, 2), (130, 16, 2)] + [(128 + (k % 2) * 10, 16, 3) for k in range(6)], "stack1")
st2 = stack(3584, 970, [(104, 15, 0)] * 2 + [(98, 16, 0), (106, 14, 0), (100, 15, 0), (96, 15, 0), (104, 16, 2), (100, 15, 2), (102, 14, 3), (98, 16, 3), (104, 15, 3), (100, 15, 3)], "stack2")
floorpile = "".join(f'<rect class="fp" x="{3192 + (k % 3) * 5}" y="{1180 - (k + 1) * 11}" width="130" height="9" rx="2" fill="{["#e8e1d4", "#cfc6b7"][k % 2]}"/>' for k in range(11))
SCR = (3258, 792)  # inner screen origin; inner size 244 × 140. Readable once the camera is in at scale 3 (10 px → 30 px)
links = ["Drawdown notice template", "What is a drawdown notice?", "Sample drawdown letter"]
results = "".join(f'<g id="res{k}"><path d="M3266 {870 + k * 14} l6 -6 m-5 0 h5 v5" stroke="#8fb4e3" stroke-width="1.6" fill="none"/>'
                  f'{tx(3277, 873 + k * 14, t, 10, "#8fb4e3", ess=False)}<rect x="3277" y="{875 + k * 14}" width="{len(t) * 5.1:.0f}" height="1" fill="#8fb4e3" opacity=".6"/></g>' for k, t in enumerate(links))
wins = [("Search: drawdown", 3288, 806), ("Template (1).docx", 3310, 822), ("What is a drawdown?", 3332, 838), ("Forum: sample letter", 3354, 854)]
popups = "".join(f'<g id="win{k}"><rect x="{x}" y="{y}" width="134" height="66" rx="4" fill="#1b2a26" stroke="#47605a" stroke-width="1.5"/>'
                 f'<rect x="{x}" y="{y}" width="134" height="15" rx="4" fill="#2a3d37"/>{tx(x + 6, y + 11, t, 10, CREAM, ess=False, extra="data-layout-allow-overlap")}'
                 + "".join(f'<rect x="{x + 8}" y="{y + 24 + j * 9}" width="{[104, 86, 112, 70][j]}" height="4" rx="2" fill="#3f554e"/>' for j in range(4)) + '</g>'
                 for k, (t, x, y) in enumerate(wins))
tabs = "".join(f'<g id="tab{k}"><rect x="{3262 + k * 33}" y="795" width="30" height="10" rx="3" fill="{"#2a3d37" if k else "#35504a"}"/><circle cx="{3268 + k * 33}" cy="800" r="2.2" fill="{["#8fb4e3", "#e0a43a", "#8fb4e3", "#5fd3ae", "#cfc6b7", "#8fb4e3", "#e0a43a"][k]}"/></g>' for k in range(7))
QB = bubble_path(2985, 512, 676, 116, 24, 3010, (3036, 742))
QC = card_path(2985, 512, 676, 116, 24)
setB = f'''
<g id="setB">
 <rect x="2700" y="1180" width="1200" height="200" fill="#0e1916"/><path d="M2700 1180 H3900" stroke="#2c4039" stroke-width="4"/>
 <rect x="3070" y="970" width="580" height="18" rx="3" fill="{TIMBER}"/><rect x="3090" y="988" width="18" height="192" fill="#2a2119"/><rect x="3612" y="988" width="18" height="192" fill="#2a2119"/>
 <g opacity=".75"><rect x="2720" y="640" width="1160" height="250" fill="#152a24"/>{"".join(f'<circle cx="{2760 + j * 92}" cy="{745 + (j % 3) * 14}" r="{30 + (j % 2) * 12}" fill="#183229"/>' for j in range(13))}
  {"".join(f'<rect x="{2720 + j * 145}" y="640" width="6" height="250" fill="#0d1714"/>' for j in range(9))}<rect x="2720" y="760" width="1160" height="6" fill="#0d1714"/></g>
 <path d="M3150 420 V470" stroke="#2c4039" stroke-width="4"/><path d="M3120 500 L3134 470 H3166 L3180 500 Z" fill="#3b3324"/><ellipse cx="3150" cy="516" rx="150" ry="34" fill="{WARM}" opacity=".06"/>
 {plant(2790, 1180, 2.2, True)}
 <g id="pile1">{floorpile}</g>
 <rect x="3110" y="960" width="122" height="10" rx="3" fill="#2a3b35"/>
 <g id="glowW" opacity="0"><polygon points="3250,800 3046,780 3046,846 3250,930" fill="{GRN}" opacity=".16"/></g>
 <g id="person">{worker(3020, 1180, "W", 3.0, 1, "none", SKIN_LIT)}</g>
 <g id="laptop">
  <rect x="3370" y="940" width="20" height="22" fill="#2a3b35"/><rect x="3335" y="962" width="90" height="8" rx="3" fill="#2a3b35"/>
  <rect x="3250" y="784" width="260" height="156" rx="8" fill="#0b1412" stroke="#3a4a44" stroke-width="4"/>
  <rect x="3258" y="792" width="244" height="140" rx="3" fill="{DARK}"/>
  <rect x="3258" y="792" width="244" height="15" fill="#0e1916"/>{tabs}
  {tx(3264, 820, "AI assistant", 8, MUT, ess=False, extra="data-layout-allow-overlap")}
  <g id="qBubble"><rect x="3352" y="826" width="144" height="18" rx="6" fill="#1d3a32"/>{tx(3358, 839, "drawdown notice template", 10, CREAM, ess=False, extra="data-layout-allow-overlap")}</g>
  <g id="replyHead">{tx(3266, 858, "Here are some links:", 10, MUT, ess=False)}</g>
  <g id="results">{results}</g>
  <g id="inputBar"><rect x="3264" y="910" width="232" height="18" rx="9" fill="#1b2c27" stroke="{LINE}" stroke-width="1.5"/>
   <g id="phText">{tx(3274, 923, "Ask AI anything…", 10, MUT, ess=False)}</g>
   <g id="typed">{tx(3274, 923, "drawdown notice template", 10, CREAM, ess=False)}<rect id="typeCover" x="3272" y="912" width="128" height="14" fill="#1b2c27"/></g>
   <rect id="cursor" x="3272" y="914" width="1.6" height="11" fill="{CREAM}"/></g>
  <g id="popups">{popups}</g>
 </g>
 {st0}{st1}{st2}
 <g id="lab0"><rect x="3504" y="832" width="170" height="40" rx="10" fill="{PANEL}" stroke="{AMB}" stroke-width="2"/>{tx(3589, 862, "REPORTING", 27, AMB, "mono", "middle")}</g>
 <g id="lab1"><rect x="3164" y="1004" width="184" height="40" rx="10" fill="{PANEL}" stroke="{AMB}" stroke-width="2"/>{tx(3256, 1034, "COMPLIANCE", 27, AMB, "mono", "middle")}</g>
 <g id="lab2"><rect x="3266" y="888" width="232" height="40" rx="10" fill="{PANEL}" stroke="{AMB}" stroke-width="2"/>{tx(3382, 918, "PRESENTATIONS", 27, AMB, "mono", "middle")}</g>
 <g id="googleQuote"><path d="{QB}" fill="{PANEL}" stroke="{GRN}" stroke-width="3" stroke-linejoin="round"/>
  {tx(3016, 566, "“a glorified Google search engine”", 44, CREAM, "serif")}{tx(3016, 608, "THE CADENCE TEAM, IN THEIR WORDS", 27, MUT, "mono")}</g>
 <g id="engQuote"><path d="{QC}" fill="{PANEL}" stroke="{AMB}" stroke-width="3" stroke-linejoin="round"/>
  {tx(3016, 566, "“We're not software engineers.”", 44, CREAM, "serif")}{tx(3016, 608, "OPERATIONS MANAGER, CADENCE", 27, MUT, "mono")}</g>
</g>'''

LIT5_JS = json.dumps([[rc, round(k * 0.18, 2)] for k, rc in enumerate(lit5)])
FLOOD_JS = json.dumps([[rc, round((ALL[rc][1] - 590) / 930 * 0.7 + ALL[rc][0] * 0.08, 3)] for rc in sorted(flood, key=lambda r: (ALL[r][1], ALL[r][0]))])
_odd = lambda n: max(1, n - (1 - n % 2))
TYPE1_N = _odd(int((ev['ev-push'] - ev['ev-before'] - 0.35) / 0.14))
TYPE2_N = _odd(int((ev['ev-bury'] - ev['ev-search'] - 0.6) / 0.14))

# ---------- SET C: step 1, the assistants' inbox (1100, 2700): one thing at a time
mails = [("Lot 14 settlement", "Settlements", "Board"), ("Board pack draft", "Board", "Finance"), ("Council DA update", "Planning", "Investors"),
         ("Investor query", "Investors", "Planning"), ("Invoice #2291", "Finance", "Settlements")]
rows = []
for k, (subj, right, wrong) in enumerate(mails):
    y = 2470 + k * 98
    rows.append(f'''<g><rect x="680" y="{y}" width="810" height="84" rx="14" fill="#16241f"/>
  <circle cx="720" cy="{y + 42}" r="14" fill="{MUT}" opacity=".5"/>{tx(750, y + 54, subj, 34, CREAM)}
  <g id="lblW{k}"><rect x="1220" y="{y + 18}" width="250" height="50" rx="25" fill="#3a1a1c" stroke="{RED}" stroke-width="3"/>{tx(1345, y + 53, wrong, 28, "#ffb3a8", "mono", "middle")}</g>
  <g id="lblR{k}"><rect x="1220" y="{y + 18}" width="250" height="50" rx="25" fill="#0d3a2e" stroke="{GRN}" stroke-width="3"/>{tx(1345, y + 53, right, 28, GRN2, "mono", "middle")}</g></g>''')
drafts = "".join(f'<rect id="dr{k}" x="712" y="{2588 + k * 40}" width="{720 - (k * 97) % 260}" height="12" rx="6" fill="{WARM}"/>' for k in range(5))
setC = f'''
<g id="setC">
 {step_head(680, 2210, "1", "One job first")}
 <rect x="645" y="2425" width="880" height="550" rx="34" fill="#18221f" stroke="#3a4a44" stroke-width="5"/>
 <rect x="660" y="2440" width="850" height="520" rx="26" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
 <g id="rowsAll">{"".join(f'<g id="row{k}">{r}</g>' for k, r in enumerate(rows))}</g>
 <g id="compose">
  {tx(712, 2522, "Re: Investor query", 36, CREAM, weight=600)}{tx(1462, 2522, "DRAFT", 28, AMB, "mono", "end")}
  <rect x="700" y="2546" width="770" height="3" fill="{LINE}"/>
  {drafts}
  <g id="aiChip"><rect x="700" y="2832" width="300" height="52" rx="26" fill="#0d3a2e" stroke="{GRN}" stroke-width="3"/>{tx(850, 2867, "DRAFTED BY AI", 28, GRN2, "mono", "middle")}</g>
  <g id="sendBtn"><rect id="sendRect" x="1290" y="2828" width="180" height="60" rx="30" fill="#2a3b35" stroke="{MUT}" stroke-width="3"/>{tx(1380, 2868, "SEND", 30, CREAM, "mono", "middle")}</g>
  <path id="ptr" d="M1180 2740 l0 44 l11 -11 l9 21 l8 -4 l-9 -20 l16 0 z" fill="{CREAM}" stroke="#0b1513" stroke-width="2"/>
 </g>
 <g id="heroCount">
  <text id="emailCount" data-hg-essential data-hg-claims="C08" x="1085" y="2700" class="serif" font-size="176" fill="{CREAM}" text-anchor="middle">3,686</text>
  {tx(1085, 2800, "emails sorted in one week", 42, GRN2, "sans", "middle")}{tx(1085, 2852, "WEEK TO 23 OCT", 28, MUT, "mono", "middle")}</g>
 <g id="lockBadge"><rect x="700" y="3004" width="770" height="66" rx="33" fill="#2a2210" stroke="{AMB}" stroke-width="3"/>
  <path d="M752 3020 l16 6 v12 c0 10 -7 16 -16 20 c-9 -4 -16 -10 -16 -20 v-12 z" fill="{AMB}"/>{tx(1100, 3048, "A PERSON SENDS · NOTHING DELETED", 28, AMB, "mono", "middle")}</g>
</g>'''

# ---------- SET D: step 2 brain (3300, 2700)
setD = f'''
<g id="setD">
 {step_head(2850, 2210, "2", "A company brain")}
 <path id="lnSP" d="M3168 2680 L3000 2565" stroke="{GRN2}" stroke-width="6" fill="none"/>
 <path id="lnEM" d="M3432 2680 L3590 2565" stroke="{GRN2}" stroke-width="6" fill="none"/>
 <path id="lnGH" d="M3300 2830 L3300 2960" stroke="{AMB}" stroke-width="6" fill="none" stroke-dasharray="14 10"/>
 <g transform="translate(3300 2718) scale(1.32) translate(-3300 -2718)"><g id="brain"><path d="M3300 2615 C3280 2595 3230 2595 3215 2625 C3175 2620 3150 2660 3165 2690 C3140 2710 3145 2760 3175 2775 C3170 2810 3210 2835 3245 2820 C3260 2840 3290 2840 3300 2825 Z" fill="#0d3a2e" stroke="#5fd3ae" stroke-width="7" stroke-linejoin="round"/><path d="M3215 2625 C3230 2645 3240 2665 3230 2685" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3165 2690 C3195 2690 3210 2710 3205 2735" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3175 2775 C3200 2765 3220 2775 3225 2795" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3260 2650 C3272 2670 3255 2692 3270 2712" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3238 2745 C3258 2740 3274 2756 3268 2778" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3300 2615 C3320 2595 3370 2595 3385 2625 C3425 2620 3450 2660 3435 2690 C3460 2710 3455 2760 3425 2775 C3430 2810 3390 2835 3355 2820 C3340 2840 3310 2840 3300 2825 Z" fill="#0d3a2e" stroke="#5fd3ae" stroke-width="7" stroke-linejoin="round"/><path d="M3385 2625 C3370 2645 3360 2665 3370 2685" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3435 2690 C3405 2690 3390 2710 3395 2735" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3425 2775 C3400 2765 3380 2775 3375 2795" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3340 2650 C3328 2670 3345 2692 3330 2712" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/><path d="M3362 2745 C3342 2740 3326 2756 3332 2778" fill="none" stroke="#5fd3ae" stroke-width="5" stroke-linecap="round"/></g></g>
 <g id="nSP"><rect x="2840" y="2470" width="300" height="90" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>{tx(2990, 2528, "SharePoint", 38, CREAM, "sans", "middle")}</g>
 <g id="nEM"><rect x="3460" y="2470" width="220" height="90" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>{tx(3570, 2528, "Email", 38, CREAM, "sans", "middle")}</g>
 <g id="vault"><rect x="3020" y="2960" width="560" height="120" rx="20" fill="#2a2210" stroke="{AMB}" stroke-width="4"/>
  {tx(3300, 3012, "Cadence's own GitHub", 40, CREAM, "sans", "middle", weight=600)}{tx(3300, 3056, "BACKED UP", 28, AMB, "mono", "middle")}</g>
 <g id="copyDoc"><rect x="3270" y="2835" width="60" height="76" rx="6" fill="{WARM}"/></g>
</g>'''

# ---------- SET E: step 3 skills (1100, 4600)
fields = "".join(f'<g><rect x="710" y="{4430 + k * 66}" width="330" height="10" rx="5" fill="#2a3b35"/><rect id="fld{k}" x="710" y="{4430 + k * 66}" width="{220 + (k * 37) % 110}" height="10" rx="5" fill="{WARM}"/></g>' for k in range(5))
lines = "".join(f'<rect id="dl{k}" x="1130" y="{4430 + k * 52}" width="{300 - (k * 41) % 120}" height="12" rx="6" fill="{WARM}"/>' for k in range(7))
avatars = "".join(f'<g id="av{k}"><circle cx="{720 + k * 150}" cy="5000" r="32" fill="#2a3b35"/><rect id="avc{k}" x="{742 + k * 150}" y="4952" width="30" height="40" rx="5" fill="{WARM}"/></g>' for k in range(6))
setE = f'''
<g id="setE">
 {step_head(680, 4110, "3", "Shared skills")}
 <g id="skSign"><rect x="680" y="4340" width="390" height="470" rx="22" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  {tx(706, 4396, "Sign-off sheet", 36, CREAM, weight=600)}{fields}
  <g id="tick"><circle cx="985" cy="4760" r="34" fill="{GRN}"/><path d="M968 4760 l12 12 l22 -26" stroke="{CREAM}" stroke-width="7" fill="none" stroke-linecap="round"/></g></g>
 <g id="skDraw"><rect x="1100" y="4340" width="390" height="470" rx="22" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  {tx(1126, 4396, "Drawdown notice", 36, CREAM, weight=600)}{lines}
  {tx(1126, 4790, "DRAFT", 28, AMB, "mono", id="drawTag")}</g>
 {tx(680, 4900, "ANYONE IN THE OFFICE CAN USE THEM", 30, MUT, "mono", id="anyoneTag")}
 <g id="avatars">{avatars}</g>
</g>'''

# ---------- SET F: step 4 training (3300, 4600)
weeks = "".join(f'<g><rect x="{2840 + k * 104}" y="4380" width="94" height="200" rx="14" fill="#16241f"/>{tx(2887 + k * 104, 4420, f"W{k + 1}", 28, MUT, "mono", "middle")}</g>' for k in range(8))
marks = "".join(f'<g id="ses{k}"><rect x="{2848 + (2 * k + 1) * 104}" y="4450" width="78" height="110" rx="12" fill="#0d3a2e" stroke="{GRN}" stroke-width="3"/><circle cx="{2887 + (2 * k + 1) * 104}" cy="4505" r="18" fill="{GRN2}"/></g>' for k in range(4))
team = "".join(f'<g><circle cx="{2900 + k * 150}" cy="4800" r="40" fill="#2a3b35"/><path d="M{2860 + k * 150} 4890 q40 -50 80 0" fill="#2a3b35"/><g id="tt{k}"><circle cx="{2940 + k * 150}" cy="4762" r="20" fill="{AMB}"/><path d="M{2932 + k * 150} 4762 l8 8 l10 -14" stroke="#1a1206" stroke-width="4" fill="none"/></g></g>' for k in range(5))
setF = f'''
<g id="setF">
 {step_head(2850, 4110, "4", "Teach the team")}
 {weeks}{marks}
 {tx(2840, 4640, "A WORKING SESSION EVERY FORTNIGHT", 30, MUT, "mono", id="fortTag")}
 {team}
 {tx(2840, 4970, "SO THE TEAM CAN BUILD", 30, GRN2, "mono", id="buildTag")}
</g>'''

# ---------- SET G: what the team built (1100, 6500)
bars = "".join(f'<rect id="fb{k}" x="{760 + k * 70}" y="{6330 - h}" width="46" height="{h}" rx="6" fill="{GRN2 if k % 2 else GRN}"/>' for k, h in enumerate([80, 120, 95, 150, 130, 170]))
setG = f'''
<g id="setG">
 <g id="finSite"><rect x="680" y="6060" width="810" height="300" rx="22" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  <rect x="680" y="6060" width="810" height="48" rx="22" fill="#1b2c27"/>{tx(710, 6095, "finance · numbers", 27, MUT, "mono")}
  {bars}
  {tx(1340, 6190, "Built by", 30, MUT, "sans", "middle")}{tx(1340, 6232, "someone in", 30, MUT, "sans", "middle")}{tx(1340, 6274, "finance", 30, MUT, "sans", "middle")}</g>
 <g id="dealRow"><rect x="680" y="6390" width="810" height="200" rx="22" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  <g id="dealMail"><rect x="710" y="6430" width="240" height="120" rx="14" fill="#1b2c27" stroke="{MUT}" stroke-width="3"/><path d="M710 6440 l120 60 l120 -60" stroke="{MUT}" stroke-width="4" fill="none"/></g>
  <g id="dealBox"><rect x="1150" y="6420" width="310" height="140" rx="16" fill="#0d3a2e" stroke="{GRN}" stroke-width="3"/>{tx(1305, 6470, "New deal", 34, CREAM, "sans", "middle", weight=600)}
   <g id="folders">{"".join(f'<path d="M{1180 + k * 92} 6500 h30 l8 10 h40 v40 h-78z" fill="{AMB}"/>' for k in range(3))}</g></g></g>
 <g id="presRow"><rect x="680" y="6620" width="810" height="200" rx="22" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  <rect x="712" y="6652" width="190" height="136" rx="10" fill="#1b2c27" stroke="{MUT}" stroke-width="3"/><rect x="740" y="6690" width="134" height="12" rx="6" fill="{WARM}"/><rect x="740" y="6722" width="96" height="12" rx="6" fill="{WARM}"/>
  {tx(930, 6705, "Presentations:", 34, CREAM, weight=600)}
  <g id="presQuote">{tx(930, 6758, "“half the time, at least”", 40, GRN2, "serif")}</g></g>
</g>'''

# ---------- SET H: quote (3300, 6500)
setH = f'''
<g id="setH">
 <g id="qMark">{tx(3300, 6290, "“", 220, GRN, "serif", "middle")}</g>
 <g id="qL1">{tx(3300, 6380, "This space moves", 74, CREAM, "serif", "middle")}</g>
 <g id="qL2">{tx(3300, 6470, "so fast, you need", 74, CREAM, "serif", "middle")}</g>
 <g id="qL3">{tx(3300, 6560, "to have someone", 74, CREAM, "serif", "middle")}</g>
 <g id="qL4">{tx(3300, 6650, "in your corner.”", 74, GRN2, "serif", "middle")}</g>
 <g id="qWho">{tx(3300, 6740, "OPERATIONS MANAGER,", 30, MUT, "mono", "middle")}{tx(3300, 6782, "CADENCE PROPERTY GROUP", 30, MUT, "mono", "middle")}</g>
</g>'''

# ---------- SET I: end card (5500, 800)
setI = f'''
<g id="setI">
 <text id="wordmark" x="5470" y="520" text-anchor="middle" class="serif" font-size="124" fill="{CREAM}">hourglass ai</text>
 <g id="offer"><rect x="5090" y="600" width="760" height="250" rx="26" fill="#0d3a2e" stroke="{GRN}" stroke-width="4"/>
  {tx(5470, 668, "30-minute call", 52, CREAM, "sans", "middle", weight=700)}
  {tx(5470, 728, "We'll find the 3 jobs", 42, CREAM, "sans", "middle")}
  {tx(5470, 778, "eating your team's week.", 42, CREAM, "sans", "middle")}
  {tx(5470, 828, "THEHOURGLASS.AI", 30, GRN2, "mono", "middle")}</g>
 <g id="credits">
  {tx(5470, 940, "Source: Hourglass AI, Cadence results page, Nov 2026.", 27, MUT, "sans", "middle")}
  {tx(5470, 976, "Time savings are Cadence's own estimates.", 27, MUT, "sans", "middle")}
  {tx(5470, 1012, "Illustrations, not Cadence's systems.", 27, MUT, "sans", "middle")}
  {tx(5470, 1048, "Music: ‘Life in Silico’ · Scott Buckley · CC-BY 4.0", 27, MUT, "sans", "middle")}
 </g>
</g>'''

setJ = f'''
<g id="setJ">
 {tx(5470, 2470, "STILL USING AI LIKE THIS?", 36, MUT, "mono", "middle", id="stillTag")}
 <g id="sbBox"><rect id="sbRect" x="5080" y="2540" width="780" height="160" rx="80" fill="#1b2c27" stroke="{LINE}" stroke-width="4"/>
  </g>
 <g id="sbText"><circle cx="5164" cy="2612" r="24" fill="none" stroke="{MUT}" stroke-width="6"/><path d="M5181 2629 l20 20" stroke="{MUT}" stroke-width="6" stroke-linecap="round"/>{tx(5226, 2638, "Ask AI anything…", 52, MUT)}</g>
 <g id="sbCta">{tx(5140, 2642, "Talk to Hourglass", 58, CREAM, weight=700)}{tx(5810, 2642, "→", 58, GRN2, "sans", "end")}</g>
</g>'''

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="6600" height="7400" viewBox="0 0 6600 7400">
<!-- SET A --> {setA}
<!-- SET B --> {setB}
<!-- SET C --> {setC}
<!-- SET D --> {setD}
<!-- SET E --> {setE}
<!-- SET F --> {setF}
<!-- SET G --> {setG}
<!-- SET H --> {setH}
<!-- SET I --> {setI}
<!-- SET J --> {setJ}
</svg>'''

RAILS = [
    (0, T(38), "HOURGLASS AI, CADENCE RESULTS PAGE"),
    (T(38), T(73), "QUOTES AS PUBLISHED BY HOURGLASS"),
    (T(73), T(165), "FIGURES: HOURGLASS AI, CADENCE RESULTS PAGE"),
    (T(165), T(198), "TIME SAVINGS ARE THE OPERATIONS MANAGER'S ESTIMATES"),
    (T(198), T(214), "AS PUBLISHED ON HOURGLASS'S RESULTS PAGE"),
]
rail_html = "\n".join(f'<div class="rail abs" id="rail-{i}">{html.escape(t)}</div>' for i, (_, _, t) in enumerate(RAILS))
rail_js = "\n".join(f"HG.reveal(tl,'#rail-{i}',{{at:{max(0.001, a) + 0.05:.3f},duration:.2}});tl.to('#rail-{i}',{{opacity:0,duration:.12}},{b - 0.14:.3f});" for i, (a, b, _) in enumerate(RAILS))

f.events.sort(key=lambda e: e["visual_time_sec"])
vo = f.vo_node()
# One continuous bed at a constant level (owner review 16 Nov: no stepped or dropped music).
CD_GAIN = 0.0885
music = f.music_node("life-in-silico-even-r5", DUR, CD_GAIN, segments=[(0, DUR, 0.3, 2.4, CD_GAIN)])
sfx = f.sfx_nodes()

cam_js = []
for i, s in enumerate(P.SHOTS):
    typ, focus, scale, e = s["camera"][:4]
    if i == 0:
        cam_js.append(f"HG.world(tl,'#world',{{focus:[{focus[0]},{focus[1]}],scale:{scale}}});")
    else:
        dur = s["camera"][4] if typ == "move" else 0
        cam_js.append(f"HG.camera(tl,'#world',{{at:{ev[e]:.3f},duration:{dur},focus:[{focus[0]},{focus[1]}],scale:{scale}}}); // {s['id']}")
W = lambda k: f"{ev[k]:.3f}"
SETS = {"#setA": [[0, T(38)]], "#setB": [[T(38), T(73)]], "#setJ": [[T(214), T(224)]], "#setC": [[T(73), T(121)]], "#setD": [[T(121), T(139)]],
        "#setE": [[T(139), T(150)]], "#setF": [[T(150), T(165)]], "#setG": [[T(165), T(198)]], "#setH": [[T(198), T(214)]], "#setI": [[T(224), DUR]]}
sets_js = "const SETS=" + json.dumps({k: [[round(a, 3), round(b, 3)] for a, b in v] for k, v in SETS.items()}) + ";"

ATM_BACK, ATM_FRONT, ATM_CSS, ATM_JS = atmosphere(DUR, seed=31)
JS = f"""
const tl=gsap.timeline({{paused:true}});
const F=(t,from,to,at,dur,ease='power2.inOut')=>tl.fromTo(t,from,{{...to,duration:dur,ease,immediateRender:false}},at);
{chr(10).join(cam_js)}
gsap.set(['#office','#facade','#roof','#tab1','#tab2','#tab3','#tab4','#tab5','#tab6','#win0','#win1','#win2','#win3','#officeTag2','#typed','#res0','#res1','#res2','#lab0','#lab1','#lab2','#qBubble','#replyHead','#compose','#heroCount','#lockBadge','#ptr','#aiChip','#googleQuote','#lblW0','#lblW1','#lblW2','#lblW3','#lblW4','#lblR0','#lblR1','#lblR2','#lblR3','#lblR4','#sbCta','#engQuote','#copyDoc','#tick','#folders','#avc0','#avc1','#avc2','#avc3','#avc4','#avc5'],{{opacity:0}});
gsap.set(['#fb0','#fb1','#fb2','#fb3','#fb4','#fb5'],{{scaleY:0,transformOrigin:'50% 100%'}});
gsap.set(['#fld0','#fld1','#fld2','#fld3','#fld4','#dl0','#dl1','#dl2','#dl3','#dl4','#dl5','#dl6'],{{scaleX:0,transformOrigin:'0% 50%'}});
{sets_js}
Object.entries(SETS).forEach(([id,wins])=>{{gsap.set(id,{{opacity:id==='#setA'?1:0}});wins.forEach(([a,b])=>{{tl.set(id,{{opacity:1}},a);if(b<{DUR})tl.set(id,{{opacity:0}},b);}});}});
// ---- S1/S2 pipeline → the Cadence office: a two-storey office-warehouse, side-on (round 7)
F('#tiles',{{x:120}},{{x:-260}},0,{T(4) + 1.6:.2f},'none');
HG.reveal(tl,'#bnStamp',{{at:{ev['ev-1bn'] - 0.05:.3f},duration:.2}});
HG.counter(tl,'#bnCount',{{at:{W('ev-1bn')},duration:1.1,from:0,to:1000,format:v=>v>=999.5?'$1bn':'$'+Math.round(v)+'m'}});
F('#bnStamp',{{scale:1,transformOrigin:'50% 50%'}},{{scale:1.06}},{W('ev-1bn-land')},.12,'power2.out');F('#bnStamp',{{scale:1.06,transformOrigin:'50% 50%'}},{{scale:1}},{ev['ev-1bn-land'] + 0.12:.3f},.25,'power2.inOut');
F('#tiles',{{opacity:1}},{{opacity:0}},{ev['ev-office'] + 0.5:.3f},.6,'none');
F(['#facade','#roof'],{{opacity:0,y:70}},{{opacity:1,y:0}},{W('ev-office')},.7,'power2.out');
F('#bnStamp',{{opacity:1}},{{opacity:0}},{ev['ev-inside'] - 0.25:.3f},.3,'none');
// the brick front lifts away like a cut-away: two floors of people working, with depth (back benches, pods, a meeting table)
F('#facade',{{scale:1,opacity:1,transformOrigin:'50% 50%'}},{{scale:1.12,opacity:0}},{ev['ev-inside'] - 0.12:.3f},.6,'power2.in');
F('#office',{{opacity:0,scale:.96,transformOrigin:'50% 60%'}},{{opacity:1,scale:1}},{ev['ev-inside'] - 0.05:.3f},.6,'power2.out');
HG.reveal(tl,'#officeTag',{{at:{ev['ev-inside'] + 0.35:.3f},duration:.3}});
const LIT=(list,at,until)=>list.forEach(([rc,d],k)=>{{const a=at+d;F('#mon'+rc,{{fill:'#1a2723'}},{{fill:'{GRN}'}},a,.25,'power1.out');F(['#head'+rc,'#body'+rc],{{fill:'{SKIN}'}},{{fill:'{SKIN_LIT}'}},a,.3,'power1.out');F('#arm'+rc,{{stroke:'{SKIN}'}},{{stroke:'{SKIN_LIT}'}},a,.3,'power1.out');F('#glow'+rc,{{opacity:0}},{{opacity:.32}},a,.35,'power1.out');
  const n=Math.max(0,Math.floor((until-a-.4)/.3));if(n>0)tl.fromTo('#arm'+rc,{{rotation:0,transformOrigin:'0% 0%'}},{{rotation:-6,transformOrigin:'0% 0%',duration:.15,ease:'sine.inOut',repeat:n,yoyo:true,immediateRender:false}},a+.4+(k%5)*.04);}});
LIT({LIT5_JS},{W('ev-five-lit')},{ev['ev-before']:.3f});
HG.counter(tl,'#fiveCount',{{at:{W('ev-five-lit')},duration:.9,from:0,to:5,format:v=>Math.min(5,Math.floor(v+.2))+' USING AI'}});
LIT({FLOOD_JS},{W('ev-flood')},{ev['ev-before']:.3f});
F('#officeTag',{{opacity:1}},{{opacity:0}},{ev['ev-flood'] - 0.1:.3f},.2,'none');tl.set('#officeTag2',{{opacity:1}},{W('ev-flood')});
[0,1,2,3,4,5,6,7].forEach(k=>HG.stamp(tl,'#tool'+k,{{at:{W('ev-tools')}+k*.08,duration:.2}}));
F('#officeTag2',{{opacity:1}},{{opacity:0}},{ev['ev-steps-preview'] - 0.2:.3f},.2,'none');
HG.reveal(tl,'#stepsRow',{{at:{W('ev-steps-preview')},duration:.4,from:{{y:12}},to:{{y:0}}}});
// ---- S3: the same person icon, close, at a normal desk. Work lands on the desk; they use the AI like a search box; tabs pile up; the books bury the screen
const DROP=(sel,a,st)=>{{gsap.set(sel,{{opacity:0,y:-46}});F(sel,{{opacity:0,y:-46}},{{opacity:1,y:0,stagger:st||.05}},a,.22,'power2.in');}};
F('#glowW',{{opacity:0}},{{opacity:1}},{ev['ev-before'] + 0.1:.3f},.4,'none');
tl.fromTo('#armW',{{rotation:0,transformOrigin:'0% 0%'}},{{rotation:-5,transformOrigin:'0% 0%',duration:.14,ease:'sine.inOut',repeat:{TYPE1_N},yoyo:true,immediateRender:false}},{ev['ev-before'] + 0.35:.3f});
DROP('#stack2 .bk-stack2-0',{T(46):.3f});HG.reveal(tl,'#lab0',{{at:{T(46) + 0.3:.3f},duration:.25}});
DROP('#pile1 .fp',{T(47):.3f},.03);HG.reveal(tl,'#lab1',{{at:{T(47) + 0.3:.3f},duration:.25}});
DROP('#stack0 .bk-stack0-1, #stack1 .bk-stack1-1',{T(49):.3f});HG.reveal(tl,'#lab2',{{at:{T(49) + 0.25:.3f},duration:.25}});F('#phText',{{opacity:1}},{{opacity:0}},{T(49) + 0.1:.3f},.15,'none');F('#phText',{{opacity:0}},{{opacity:1}},{ev['ev-push'] + 0.2:.3f},.12,'none');
F(['#lab0','#lab1','#lab2'],{{opacity:1}},{{opacity:0}},{ev['ev-push'] - 0.05:.3f},.2,'none');
for(let n=0;n<5;n++){{F('#cursor',{{opacity:1}},{{opacity:0}},{ev['ev-before'] + 0.3:.3f}+n*.6,.05,'none');F('#cursor',{{opacity:0}},{{opacity:1}},{ev['ev-before'] + 0.6:.3f}+n*.6,.05,'none');}}
// in at the screen: they type a search-style question into the AI chat
F('#phText',{{opacity:1}},{{opacity:0}},{ev['ev-typing'] - 0.1:.3f},.1,'none');
tl.set('#typed',{{opacity:1}},{W('ev-typing')});
F('#typeCover',{{scaleX:1,transformOrigin:'100% 50%'}},{{scaleX:0}},{W('ev-typing')},.6,'steps(24)');
F('#cursor',{{x:0}},{{x:124}},{W('ev-typing')},.6,'steps(24)');
// sent: the question jumps up into the chat; the answer is a list of links; then tab after tab opens over it
F(['#typed','#cursor'],{{opacity:1}},{{opacity:0}},{ev['ev-results'] - 0.3:.3f},.1,'none');
F('#phText',{{opacity:0}},{{opacity:1}},{ev['ev-results'] - 0.2:.3f},.15,'none');
F('#qBubble',{{opacity:0,y:60}},{{opacity:1,y:0}},{ev['ev-results'] - 0.3:.3f},.3,'power2.out');
F('#replyHead',{{opacity:0}},{{opacity:1}},{W('ev-results')},.2,'none');
[0,1,2].forEach(k=>F('#res'+k,{{opacity:0,x:-6}},{{opacity:1,x:0}},{W('ev-results')}+.12+k*.12,.22,'power2.out'));
[1,2,3,4,5,6].forEach(k=>F('#tab'+k,{{opacity:0,scaleX:.3,transformOrigin:'0% 50%'}},{{opacity:1,scaleX:1}},{W('ev-tabs')}+(k-1)*.1,.14,'back.out(2)'));
[0,1,2,3].forEach(k=>F('#win'+k,{{opacity:0,scale:.82,transformOrigin:'0% 0%'}},{{opacity:1,scale:1}},{W('ev-tabs')}+.06+k*.18,.18,'back.out(1.8)'));
F('#pile1',{{opacity:1}},{{opacity:0}},{W('ev-push')},.3,'none');F('#pile1',{{opacity:0}},{{opacity:1}},{ev['ev-pullback'] + 0.6:.3f},.3,'none');
// back out: more work lands; the team's own words
DROP('#stack0 .bk-stack0-2, #stack1 .bk-stack1-2, #stack2 .bk-stack2-2',{ev['ev-search'] + 0.3:.3f},.06);
F('#googleQuote',{{opacity:0,scale:.94,transformOrigin:'8% 100%'}},{{opacity:1,scale:1}},{ev['ev-search'] + 0.02:.3f},.4,'back.out(1.6)');
tl.fromTo('#armW',{{rotation:0,transformOrigin:'0% 0%'}},{{rotation:-5,transformOrigin:'0% 0%',duration:.14,ease:'sine.inOut',repeat:{TYPE2_N},yoyo:true,immediateRender:false}},{ev['ev-search'] + 0.5:.3f});
// "As their operations manager put it": the books cover the screen; they slump
DROP('#stack0 .bk-stack0-3, #stack1 .bk-stack1-3, #stack2 .bk-stack2-3',{W('ev-bury')},.07);
F('#glowW',{{opacity:1}},{{opacity:.25}},{ev['ev-bury'] + 0.5:.3f},.6,'none');
F('#googleQuote',{{opacity:1}},{{opacity:0}},{ev['ev-not-engineers'] - 0.2:.3f},.2,'none');
F('#upW',{{rotation:0,transformOrigin:'25% 100%'}},{{rotation:11,transformOrigin:'25% 100%'}},{ev['ev-not-engineers'] - 0.1:.3f},.7,'power2.inOut');
F('#engQuote',{{opacity:0,scale:.96,transformOrigin:'50% 100%'}},{{opacity:1,scale:1}},{W('ev-not-engineers')},.35,'back.out(1.6)');
// ---- S4 step 1: emails arrive, labels learn; then one draft, a person sends; then the week's figure
[0,1,2,3,4].forEach(k=>{{gsap.set('#row'+k,{{opacity:0,x:60}});F('#row'+k,{{opacity:0,x:60}},{{opacity:1,x:0}},{W('ev-inbox-fill')}+k*.15,.35,'power3.out');}});
[0,1,2,3,4].forEach(k=>F('#lblW'+k,{{opacity:0,y:-18}},{{opacity:1,y:0}},{W('ev-labels-wrong')}+k*.1,.22,'back.out(2)'));
[0,1,2,3,4].forEach(k=>{{F('#lblW'+k,{{x:0}},{{x:-8}},{ev['ev-labels-wrong'] + 0.6:.3f}+k*.05,.06,'none');F('#lblW'+k,{{x:-8}},{{x:0}},{ev['ev-labels-wrong'] + 0.66:.3f}+k*.05,.06,'none');}});
[0,1,2,3,4].forEach(k=>{{F('#lblW'+k,{{scaleY:1,transformOrigin:'50% 50%'}},{{scaleY:0}},{W('ev-label-corrected')}+k*.08,.1,'power1.in');F('#lblR'+k,{{opacity:0,scaleY:0,transformOrigin:'50% 50%'}},{{opacity:1,scaleY:1}},{W('ev-label-corrected')}+k*.08+.1,.14,'power1.out');}});
F('#rowsAll',{{opacity:1,y:0}},{{opacity:0,y:-30}},{ev['ev-draft-reply'] - 0.25:.3f},.3,'power2.in');
F('#compose',{{opacity:0,y:40}},{{opacity:1,y:0}},{W('ev-draft-reply')},.35,'power2.out');
[0,1,2,3,4].forEach(k=>F('#dr'+k,{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1}},{W('ev-draft-reply')}+.25+k*.12,.2,'none'));
F('#aiChip',{{opacity:0}},{{opacity:1}},{ev['ev-draft-reply'] + 0.9:.3f},.25,'none');
F('#ptr',{{opacity:0,x:0,y:0}},{{opacity:1,x:0,y:0}},{ev['ev-lock'] - 0.9:.3f},.15,'none');
F('#ptr',{{x:0,y:0}},{{x:258,y:118}},{ev['ev-lock'] - 0.75:.3f},.7,'power2.inOut');
F('#sendBtn',{{scale:1,transformOrigin:'50% 50%'}},{{scale:.92}},{W('ev-lock')},.08,'power1.in');F('#sendBtn',{{scale:.92,transformOrigin:'50% 50%'}},{{scale:1}},{ev['ev-lock'] + 0.08:.3f},.15,'power1.out');
F('#sendRect',{{fill:'#2a3b35',stroke:'{MUT}'}},{{fill:'#0d3a2e',stroke:'{GRN}'}},{W('ev-lock')},.2,'power1.out');
F('#lockBadge',{{opacity:0,y:14}},{{opacity:1,y:0}},{ev['ev-lock'] + 0.15:.3f},.3,'power2.out');
F('#compose',{{opacity:1,scale:1,transformOrigin:'50% 50%'}},{{opacity:0,scale:.97}},{ev['ev-email-count'] - 0.3:.3f},.3,'power2.in');
F('#heroCount',{{opacity:0,scale:.92,transformOrigin:'50% 50%'}},{{opacity:1,scale:1}},{ev['ev-email-count'] - 0.05:.3f},.35,'power2.out');
HG.counter(tl,'#emailCount',{{at:{W('ev-email-count')},duration:1.4,from:0,to:3686,format:v=>Math.round(v).toLocaleString('en-AU')}});
// ---- S5 step 2
HG.drawLine(tl,'#lnSP',{{at:{W('ev-sharepoint')},duration:.45}});HG.reveal(tl,'#nSP',{{at:{ev['ev-sharepoint'] + 0.25:.3f},duration:.3}});
HG.drawLine(tl,'#lnEM',{{at:{W('ev-email-link')},duration:.45}});HG.reveal(tl,'#nEM',{{at:{ev['ev-email-link'] + 0.25:.3f},duration:.3}});
HG.reveal(tl,'#vault',{{at:{ev['ev-backup'] - 0.2:.3f},duration:.3}});
HG.drawLine(tl,'#lnGH',{{at:{W('ev-backup')},duration:.4}});
tl.set('#copyDoc',{{opacity:1}},{W('ev-backup')});F('#copyDoc',{{y:0}},{{y:120}},{W('ev-backup')},.8,'power2.in');tl.set('#copyDoc',{{opacity:0}},{ev['ev-backup'] + 0.82:.3f});
// ---- S6 step 3
HG.reveal(tl,'#skSign',{{at:{ev['ev-step3'] + 0.1:.3f},duration:.3}});HG.reveal(tl,'#skDraw',{{at:{T(148) - 0.3:.3f},duration:.3}});
[0,1,2,3,4].forEach(k=>F('#fld'+k,{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1}},{T(145):.3f}+k*.12,.25,'power1.out'));
tl.set('#tick',{{opacity:1}},{W('ev-signoff-tick')});F('#tick',{{scale:.4,transformOrigin:'50% 50%'}},{{scale:1}},{W('ev-signoff-tick')},.25,'back.out(2)');
[0,1,2,3,4,5,6].forEach(k=>F('#dl'+k,{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1}},{W('ev-drawdown')}+k*.14,.22,'power1.out'));
HG.reveal(tl,'#drawTag',{{at:{ev['ev-drawdown'] + 0.9:.3f},duration:.25}});
HG.reveal(tl,'#anyoneTag',{{at:{W('ev-shared')},duration:.3}});
[0,1,2,3,4,5].forEach(k=>F('#avc'+k,{{opacity:0,y:-40}},{{opacity:1,y:0}},{W('ev-shared')}+k*.08,.3,'power2.out'));
// ---- S7 step 4
[0,1,2,3].forEach(k=>HG.stamp(tl,'#ses'+k,{{at:{W('ev-sessions')}+k*.14,duration:.2}}));
HG.reveal(tl,'#fortTag',{{at:{ev['ev-sessions'] + 0.6:.3f},duration:.3}});
[0,1,2,3,4].forEach(k=>HG.stamp(tl,'#tt'+k,{{at:{W('ev-team-tools')}+k*.08,duration:.2}}));
HG.reveal(tl,'#buildTag',{{at:{ev['ev-team-tools'] + 0.4:.3f},duration:.3}});
// ---- S8 the team builds
[0,1,2,3,4,5].forEach(k=>F('#fb'+k,{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1}},{W('ev-finance-site')}+k*.08,.35,'power2.out'));
HG.reveal(tl,'#dealRow',{{at:{T(182) - 0.1:.3f},duration:.3}});
F('#dealMail',{{x:0,y:0,scale:1,transformOrigin:'50% 50%'}},{{x:470,y:0,scale:.55}},{W('ev-deal-drag')},.5,'power2.in');
tl.to('#dealMail',{{opacity:0,duration:.1}},{ev['ev-deal-drag'] + 0.5:.3f});
F('#folders',{{opacity:0,y:10}},{{opacity:1,y:0}},{W('ev-deal-folders')},.3,'power2.out');
HG.reveal(tl,'#presRow',{{at:{T(191) - 0.1:.3f},duration:.3}});
HG.stamp(tl,'#presQuote',{{at:{W('ev-presentations')},duration:.22}});
// ---- S9 quote
HG.reveal(tl,'#qMark',{{at:{ev['ev-quote'] + 0.05:.3f},duration:.3}});
gsap.set(['#qL1','#qL2','#qL3','#qL4','#qWho'],{{opacity:.28}});
[['#qL1',{T(203):.3f}],['#qL2',{T(206):.3f}],['#qL3',{f.t(210):.3f}],['#qL4',{T(211):.3f}],['#qWho',{T(213):.3f}]].forEach(([id,a])=>F(id,{{opacity:.28}},{{opacity:1}},a,.35,'power1.out'));
// ---- S10 callback: the search box becomes the ask
HG.reveal(tl,'#stillTag',{{at:{ev['ev-callback'] + 0.15:.3f},duration:.3}});
F('#sbText',{{opacity:1}},{{opacity:0}},{ev['ev-cta-turn'] - 0.15:.3f},.15,'none');
F('#sbRect',{{fill:'#1b2c27',stroke:'{LINE}'}},{{fill:'#0d3a2e',stroke:'{GRN}'}},{W('ev-cta-turn')},.25,'power1.out');
F('#sbCta',{{opacity:0,x:-16}},{{opacity:1,x:0}},{W('ev-cta-turn')},.3,'power2.out');
// ---- S11 end card
HG.reveal(tl,'#wordmark',{{at:{ev['ev-endcard'] + 0.1:.3f},duration:.5}});
HG.reveal(tl,'#offer',{{at:{ev['ev-endcard'] + 0.5:.3f},duration:.5,from:{{y:12}},to:{{y:0}}}});
HG.reveal(tl,'#credits',{{at:{ev['ev-endcard'] + 1.2:.3f},duration:.4}});
{rail_js}
{ATM_JS}
{f.caption_js()}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines.film=tl;
"""

extra_css = ATM_CSS + ".rail{left:86px;top:1350px;font:22px/1.3 Plex,monospace;color:#a3b5ab;letter-spacing:.3px;width:840px;opacity:0}"
out = HEAD.format(title="Cadence · revision 2", bg=BG, ww=6600, wh=7400, extra_css=extra_css)
out += f'''<div id="root" data-composition-id="film" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{vo}
{music}
{sfx}
<div id="stage" class="clip abs" style="inset:0" data-start="0" data-duration="{DUR}">
 {ATM_BACK}
 <div id="picture"><div id="world" data-hg-layer="scenery">
{svg}
 </div></div>
 {ATM_FRONT}
 <div id="band" data-hg-layer="scenery"></div>
{rail_html}
{f.caption_html()}
</div>
</div>
<script>{JS}</script>
</body></html>
'''
open(os.path.join(f.dir, "index.html"), "w").write(out)
f.write_records(DUR, records.shots_json(P), "Narration placed whole.")
f.write_ledger({"source": "Scott Buckley, 'Life in Silico', www.scottbuckley.com.au; level-evened derivative made locally with ffmpeg dynaudnorm (f=500, g=15, p=0.9, m=6) so one continuous bed sits evenly under the voice, plus (round 5) a smooth +2.5 dB lift over the track's quiet first 10 s easing back to unity by 16 s (CC-BY 4.0 permits adaptation; credited)", "credit": P.MUSIC["credit_required"]},
               "Code-drawn pipeline, office, inbox, brain, skills, calendar, team tools, quote and end card (HTML/SVG/GSAP).",
               policy="All picture is original code illustration. No Cadence logo, staff faces or screenshots.", paid_calls=2)
print(json.dumps({"duration": DUR, "speech_end": round(t_speech_end, 2), "events": len(f.events), "captions": len(f.caps)}))
