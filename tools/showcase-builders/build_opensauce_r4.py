import sys, os, json, html
sys.path.insert(0, os.path.dirname(__file__))
from filmlib import Film, HEAD, allow_overlap, atmosphere
import plan_opensauce_r4 as P
import records

f = Film(P.SLUG, offset=0.15)
MUSIC_GAIN = float(os.environ.get("HG_MUSIC_GAIN", "0.095"))
T = f.t
E = f.e
N = len(f.words)
t_speech_end = E(N - 1)
DUR = round(t_speech_end + 3.4, 2)

ev = {}
def EV(id, time, desc):
    ev[id] = round(time, 3); f.ev(id, time, desc)
EV("ev-open", 0.0, "The skill cards the company runs on light up in a ripple from frame one")
EV("ev-thousands", T(3), "$X,XXX price tags slap onto the cards (word: thousands)")
EV("ev-now", T(14), "The price tags start to lift and tremble (word: Now)")
EV("ev-tags-off", T(18), "The price tags tear away (word: away)")
EV("ev-free-stamp", T(20), "FREE slams across the stack and the cards turn green (word: free)")
EV("ev-learned", T(21), "Cut: industry chips stream in around the stack (words: It's what we've learned)")
EV("ev-twenty", T(30), "The chips pour into the stack; '20+ companies' counts up (word: twenty)")
EV("ev-team", T(35), "The stack drops into the team's AI window (word: team)")
EV("ev-no-eng", T(40), "NO ENGINEERS NEEDED stamps onto the window (word: no)")
EV("ev-why", T(42), "Cut: a chat full of typed instructions (words: Here's why)")
EV("ev-new-chat", T(46), "The New chat button is pressed (words: Every new chat)")
EV("ev-scratch", T(50), "The chat wipes back to blank (word: starts)")
EV("ev-retype", T(52), "The instructions are typed again (word: scratch)")
EV("ev-skill-replaces", T(53), "One skill card slides over the chat (words: A skill)")
EV("ev-every-time", T(68), "Tag: your way, every time (words: every time)")
EV("ev-eleven", T(70), "Cut: eleven named skill cards arrive in order (words: There are eleven)")
EV("ev-playbooks", T(73), "Playbooks slide onto the shelf (words: plus step-by-step playbooks)")
EV("ev-more", T(76), "Empty slots: more on the way (words: with more)")
EV("ev-three", T(81), "Three skills light as 1, 2, 3 (words: Here are three)")
EV("ev-ex1", T(84), "Cut: 1, an AI-drafted email (words: The first)")
EV("ev-tells-struck", T(101), "The AI giveaways strike out (word: strips)")
EV("ev-human-version", T(107), "A plain human version settles (word: reads)")
EV("ev-ex2", T(116), "Cut: 2, a competitor's website card (words: The second)")
EV("ev-funnel-draw", T(128), "The path draws from the site to the ad (word: maps)")
EV("ev-node1", T(131), "PAGE joins the path (word: turn)")
EV("ev-node2", T(134), "CALL joins the path (word: into)")
EV("ev-node3", T(137), "DEAL joins the path (word: from)")
EV("ev-copy-tags", T(148), "'Worth copying' tags land (words: what's worth copying)")
EV("ev-ex3", T(151), "Cut: 3, scattered steps of a weekly report (words: And the third)")
EV("ev-report-fold", T(168), "The steps fold into one 'Weekly report' skill card (words: into a skill)")
EV("ev-three-runs", T(178), "Three teammates run it and get matching reports (words: same way)")
EV("ev-shelf", T(185), "Cut: the team's skills shelf (word: Start)")
EV("ev-shelf-stack", T(187), "Skills stack onto the shelf one at a time (word: one job)")
EV("ev-ai-native", T(197), "Label: AI-native (word: AI-native)")
EV("ev-setup", T(198), "Cut: how to get them (word: They)")
EV("ev-fact0", T(201), "Claude or ChatGPT lights (word: Claude)")
EV("ev-fact1", T(206), "About 2 minutes lights (word: two)")
EV("ev-fact2", T(210), "Free with a work email lights (word: free)")
EV("ev-endcard", T(215), "End card: the question and the address (words: Which job)")

breaks = [4, 10, 14, 19, 21, 25, 32, 39, 42, 46, 49, 53, 58, 61, 66, 70, 73, 76, 81, 84, 88, 94, 100, 105, 113, 116, 121, 126, 132, 137, 141, 145,
          151, 154, 157, 162, 165, 168, 174, 182, 185, 189, 192, 196, 198, 204, 208, 215, 220, 224, 227, 231]
f.captions(breaks)

CAM = {
    "S1": ("cut", (1100, 840), 1.0, "ev-open", 0),
    "S1b": ("cut", (5500, 2730), 1.0, "ev-learned", 0),
    "S2": ("cut", (3300, 740), 1.0, "ev-why", 0),
    "S3": ("cut", (1100, 2700), 1.0, "ev-eleven", 0),
    "S4": ("cut", (3300, 2700), 1.0, "ev-ex1", 0),
    "S5": ("cut", (1100, 4620), 1.0, "ev-ex2", 0),
    "S6": ("cut", (3300, 4620), 1.0, "ev-ex3", 0),
    "S7": ("cut", (1100, 6520), 1.0, "ev-shelf", 0),
    "S8": ("cut", (3300, 6520), 1.0, "ev-setup", 0),
    "S9": ("cut", (5500, 800), 1.0, "ev-endcard", 0),
}
CENTRES = {1100, 3300, 5500}  # frame balance: content [c-450, c+390] sits centred at x 120..960
CAM = {k: (v[0], ((v[1][0] - 30) if v[1][0] in CENTRES else v[1][0], v[1][1]), *v[2:]) for k, v in CAM.items()}
FOCUS_X = {'S1': 1070, 'S2': 3245, 'S3': 1090, 'S4': 3245, 'S5': 1090, 'S6': 3218, 'S7': 1092, 'S8': 3245}  # later-shot margins are pinned by the left-aligned captions, not the picture  # per-shot horizontal balance from the measured frame margins
CAM = {k: (v[0], (FOCUS_X.get(k, v[1][0]), v[1][1]), *v[2:]) for k, v in CAM.items()}
for s in P.SHOTS:
    typ, focus, scale, e, dur = CAM[s["id"]]
    s["camera"] = (typ, focus, scale, e)

BG = "#0b1512"; CREAM = "#f7f6f2"; MUT = "#a3b5ab"; GRN = "#10A37F"; GRN2 = "#5fd3ae"; AMB = "#E0A43A"; RED = "#E5484D"
PANEL = "#13241f"; LINE = "#2f4a42"; DARK = "#0f1d19"; PAPER = "#f1ece2"; INK = "#1b211f"; INK2 = "#4d5753"

def tx(x, y, s, size, fill=CREAM, cls="sans", anchor="start", ess=True, id=None, weight=None, extra=""):
    a = f' id="{id}"' if id else ""
    w = f' font-weight="{weight}"' if weight else ""
    e = " data-hg-essential" if ess else ""
    return f'<text{a}{e} x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w} {extra}>{html.escape(s)}</text>'

# ---------- SET A: the hook (1100, 800): the skills the company runs on, priced, then FREE
HOOK = ["Sound less like AI", "Funnel teardown", "Skill maker", "Interview me", "Eval gates", "Board review"]
hc, tags = [], []
for k, nm in enumerate(HOOK):
    col, row = k % 2, k // 2
    x, y = 650 + col * 440, 440 + row * 240
    hc.append(f'<g id="cd{k}"><rect x="{x}" y="{y}" width="400" height="200" rx="24" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>'
              f'<rect id="cg{k}" x="{x}" y="{y}" width="400" height="200" rx="24" fill="rgba(16,163,127,.16)" stroke="{GRN2}" stroke-width="5"/>'
              f'{tx(x + 28, y + 62, "SKILL", 28, MUT, "mono")}{tx(x + 28, y + 140, nm, 38, CREAM, weight=600)}</g>')
    tags.append(f'<g id="tg{k}" data-layout-allow-overflow="price tags fly off the frame as they tear away"><g transform="rotate({-7 if k % 2 == 0 else 6} {x + 270} {y + 22})"><rect x="{x + 166}" y="{y - 12}" width="200" height="70" rx="16" fill="{AMB}"/>'
                f'{tx(x + 266, y + 36, "$X,XXX", 40, "#1a1206", "mono", "middle", weight=700)}</g></g>')
setA = f'''
<g id="setA"><g id="setAin">
 <rect id="flash" x="600" y="340" width="940" height="900" rx="30" fill="{GRN2}"/>
 {tx(1070, 400, "THE AI SKILLS OUR COMPANY RUNS ON", 32, GRN2, "mono", "middle")}
 {"".join(hc)}
 {"".join(tags)}
 <g id="freeStamp"><g transform="rotate(-9 1070 780)"><rect x="700" y="640" width="740" height="280" rx="34" fill="rgba(8,30,24,.92)" stroke="{GRN2}" stroke-width="14"/>
  {tx(1070, 860, "FREE", 230, GRN2, "serif", "middle")}</g></g>
 <g id="osTag">{tx(1070, 1190, "AI Open Sauce", 62, CREAM, "serif", "middle")}</g>
</g></g>'''

# ---------- SET J: what 20+ companies taught us, ready for your team (5500, 2700)
CHIPS = [["Drinks", "Venture capital", "Recruitment"], ["Property", "Wellness", "Manufacturing"], ["MMA gym", "Sport", "Health", "Non-profit"]]
chips, conv = [], []
k = 0
for r, row in enumerate(CHIPS):
    ws = [len(t) * 18 + 48 for t in row]
    x = 5470 - (sum(ws) + 14 * (len(row) - 1)) / 2
    y = 2550 + r * 68
    for t, wdt in zip(row, ws):
        chips.append(f'<g id="ch{k}"><rect x="{x:.0f}" y="{y}" width="{wdt}" height="58" rx="29" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>{tx(round(x + wdt / 2), y + 40, t, 32, CREAM, "sans", "middle")}</g>')
        conv.append((round(5480 - (x + wdt / 2)), round(2816 - (y + 29))))
        x += wdt + 14; k += 1
stack = "".join(f'<rect x="{5256 + i * 14}" y="{2760 + i * 16}" width="420" height="80" rx="18" fill="#0d3a2e" stroke="{GRN}" stroke-width="3"/>' for i in range(3))
setJ = f'''
<g id="setJ">
 <g id="lrnHead">{tx(5470, 2290, "WHAT WE'VE LEARNED", 30, GRN2, "mono", "middle")}</g>
 <g id="cnt"><text id="twentyNum" data-hg-essential data-hg-claims="C03" x="5470" y="2440" class="serif" font-size="150" fill="{CREAM}" text-anchor="middle">20+</text>
  {tx(5470, 2522, "COMPANIES, MANY INDUSTRIES", 30, MUT, "mono", "middle")}</g>
 {"".join(chips)}
 <g id="stack">{stack}{tx(5480, 2856, "SKILLS", 32, GRN2, "mono", "middle")}</g>
 <g id="aiwin"><rect id="aiwinR" x="5070" y="2900" width="800" height="320" rx="28" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  {tx(5106, 2956, "YOUR TEAM'S AI", 30, MUT, "mono")}
  <g id="added">{tx(5106, 3046, "✓ Skills added", 52, GRN2, weight=700)}</g></g>
 <g id="noEng"><g transform="rotate(-4 5470 3158)"><rect x="5200" y="3118" width="540" height="80" rx="20" fill="{AMB}"/>{tx(5470, 3171, "NO ENGINEERS NEEDED", 36, "#1a1206", "mono", "middle", weight=700)}</g></g>
</g>'''

# ---------- SET B: why it matters (3300, 800): a new chat starts from scratch
INSTR = ["Use our tone. Client's name first.", "Under 200 words. End with next steps.", "Use the template in the brief."]
setB = f'''
<g id="setB">
 <g id="chat"><rect x="2830" y="300" width="830" height="680" rx="28" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  <rect x="2830" y="300" width="830" height="80" rx="28" fill="#16302a"/>
  {tx(2864, 352, "AI CHAT", 30, MUT, "mono")}
  <g id="chatNo1">{tx(3626, 352, "CHAT 1", 30, MUT, "mono", "end")}</g><g id="chatNo2">{tx(3626, 352, "NEW CHAT", 30, AMB, "mono", "end")}</g>
  {tx(2864, 440, "YOU", 28, AMB, "mono")}
  <clipPath id="chc"><rect id="chr" x="2860" y="456" width="780" height="180"/></clipPath>
  <g clip-path="url(#chc)">{tx(2864, 500, INSTR[0], 38, CREAM)}{tx(2864, 558, INSTR[1], 38, CREAM)}{tx(2864, 616, INSTR[2], 38, CREAM)}</g>
  <g id="reply">{tx(2864, 700, "AI", 28, GRN2, "mono")}<rect x="2864" y="724" width="600" height="24" rx="12" fill="#2a3b35"/><rect x="2864" y="766" width="480" height="24" rx="12" fill="#2a3b35"/></g>
  <g id="newBtn"><rect x="3376" y="880" width="254" height="68" rx="34" fill="#16302a" stroke="{GRN2}" stroke-width="3"/>{tx(3503, 925, "+ New chat", 32, CREAM, "sans", "middle")}</g></g>
 <g id="scratchTag"><rect x="2830" y="1012" width="500" height="70" rx="18" fill="{AMB}"/>{tx(3080, 1059, "STARTS FROM SCRATCH", 32, "#1a1206", "mono", "middle", weight=700)}</g>
 <g id="skillCard"><rect x="2880" y="470" width="730" height="420" rx="30" fill="#0d3a2e" stroke="{GRN}" stroke-width="5"/>
  {tx(2924, 548, "SKILL", 34, GRN2, "mono")}
  {tx(2924, 630, "Client update", 62, CREAM, weight=700)}
  <rect id="skl0" x="2924" y="668" width="600" height="14" rx="7" fill="#2f6b5a"/><rect id="skl1" x="2924" y="702" width="500" height="14" rx="7" fill="#2f6b5a"/><rect id="skl2" x="2924" y="736" width="420" height="14" rx="7" fill="#2f6b5a"/>
  <g id="everyTag">{tx(2924, 830, "Your way, every time", 48, GRN2, "serif")}</g></g>
</g>'''

def hdr(x, y, num, title):
    return f'<g id="hdr{num}">{tx(x, y + 92, num, 120, GRN2, "serif")}{tx(x + 92, y + 70, title, 46, CREAM, weight=700)}{tx(x + 94, y + 106, "SKILL " + num + " OF 3 SHOWN", 27, MUT, "mono")}</g>'

# ---------- SET C: eleven skills, playbooks, more on the way; three chosen (1100, 2700)
NAMES = ["Funnel teardown", "Interview me", "Sound less like AI", "Quick-fire questions", "Board review panel", "Skill maker",
         "Consume", "Tutor", "Eval gates", "Skills usage", "Getting started tour"]
ORDER = {"Sound less like AI": "1", "Funnel teardown": "2", "Skill maker": "3"}
cards, badges = [], []
for k, nm in enumerate(NAMES):
    col, row = k % 2, k // 2
    x, y = 690 + col * 410, 2380 + row * 96
    cards.append(f'<g id="sc{k}"><rect x="{x}" y="{y}" width="390" height="80" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>{tx(x + 24, y + 52, nm, 32, CREAM)}</g>')
    if nm in ORDER:
        n = ORDER[nm]
        badges.append(f'<g id="bd{n}"><rect x="{x}" y="{y}" width="390" height="80" rx="16" fill="rgba(16,163,127,.18)" stroke="{GRN2}" stroke-width="4"/><circle cx="{x + 352}" cy="{y + 40}" r="27" fill="{GRN2}"/>{tx(x + 352, y + 52, n, 34, "#06221a", "sans", "middle", weight=800)}</g>')
books = "".join(f'<rect x="{690 + i * 44}" y="3014" width="36" height="66" rx="6" fill="{c}"/>' for i, c in enumerate([GRN, AMB, "#3d6f9e", GRN2]))
slots = "".join(f'<rect x="{690 + i * 130}" y="3112" width="114" height="54" rx="12" fill="none" stroke="{MUT}" stroke-width="3" stroke-dasharray="10 8"/>' for i in range(3))
setC = f'''
<g id="setC">
 <g id="hub"><rect x="900" y="2240" width="400" height="96" rx="48" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>{tx(1100, 2302, "HOURGLASS", 40, CREAM, "mono", "middle")}</g>
 {"".join(cards)}
 {"".join(badges)}
 <g id="elevenTag"><text id="elevenNum" data-hg-essential data-hg-claims="C02" x="690" y="2990" class="mono" font-size="30" fill="{GRN2}">11 SKILLS</text>{tx(890, 2990, "· AS LISTED 10 NOV 2026", 30, MUT, "mono")}</g>
 <g id="pbk">{books}{tx(880, 3062, "+ step-by-step playbooks", 40, GRN2, "serif")}</g>
 <g id="more">{slots}{tx(1090, 3150, "MORE ON THE WAY", 27, MUT, "mono")}</g>
</g>'''

# ---------- SET D: example 1, AI draft → human (3300, 2700)
DRAFT = [("I hope this message finds you well.", True), ("I'm thrilled to share that we have", True), ("made significant strides. Furthermore,", True),
         ("the report will be delivered Friday.", False), ("Please don't hesitate to reach out!", True)]
dl = []
for k, (line, tell) in enumerate(DRAFT):
    y = 2490 + k * 62
    hl = f'<rect id="hl{k}" x="2856" y="{y - 40}" width="{len(line) * 17.2:.0f}" height="52" rx="8" fill="{AMB}" opacity=".35"/>' if tell else ""
    st = f'<path id="st{k}" d="M2858 {y - 13} H{2858 + len(line) * 17.2:.0f}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>' if tell else ""
    dl.append(f'{hl}{tx(2860, y, line, 34, CREAM)}{st}')
setD = f'''
<g id="setD">
 {hdr(2830, 2205, "1", "Sound less like AI")}
 <rect x="2830" y="2350" width="830" height="440" rx="24" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
 {tx(2860, 2410, "AI DRAFT", 30, MUT, "mono")}
 {"".join(dl)}
 <g id="human"><rect x="2830" y="2815" width="830" height="300" rx="24" fill="{PAPER}"/>
  {tx(2864, 2875, "SOUNDS LIKE A PERSON", 28, "#2f6b5a", "mono")}
  {tx(2864, 2945, "Quick update: the report", 44, INK, weight=600)}
  {tx(2864, 3005, "lands Friday. Shout if", 44, INK, weight=600)}
  {tx(2864, 3065, "you need it sooner.", 44, INK, weight=600)}</g>
</g>'''

# ---------- SET E: example 2, competitor path (1100, 4600): built step by step
STEPS = [("AD", "Free audit offer", True), ("PAGE", "One short form", False), ("CALL", "Booked within a day", True), ("DEAL", "Signed on the call", False)]
nodes, segs = [], []
for k, (n, note, copy) in enumerate(STEPS):
    y = 4540 + k * 130
    tag = f'<g id="cp{k}"><rect x="1020" y="{y + 52}" width="270" height="54" rx="27" fill="{AMB}"/>{tx(1155, y + 89, "WORTH COPYING", 28, "#1a1206", "mono", "middle")}</g>' if copy else ""
    nodes.append(f'''<g id="row{k}"><g id="nd{k}"><rect x="700" y="{y}" width="280" height="96" rx="48" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>{tx(840, y + 62, n, 40, CREAM, "mono", "middle")}</g>
 <g id="nt{k}">{tx(1020, y + 42, note, 34, CREAM)}</g>{tag}</g>''')
    if k: segs.append(f'<path id="seg{k}" d="M840 {y - 34} V{y}" stroke="{GRN2}" stroke-width="8" fill="none"/>')
setE = f'''
<g id="setE">
 {hdr(690, 4140, "2", "Funnel teardown")}
 <g id="site"><rect x="690" y="4280" width="800" height="190" rx="22" fill="{PAPER}"/>
  <rect x="690" y="4280" width="800" height="52" rx="22" fill="#d9d2c4"/><circle cx="726" cy="4306" r="9" fill="#b9b2a5"/><circle cx="756" cy="4306" r="9" fill="#b9b2a5"/>
  {tx(800, 4317, "competitor.com.au", 30, INK2, "mono")}
  <rect x="730" y="4355" width="360" height="30" rx="8" fill="#cfc8bb"/><rect x="730" y="4403" width="260" height="22" rx="8" fill="#cfc8bb"/><rect x="1270" y="4355" width="180" height="80" rx="12" fill="#cfc8bb"/></g>
 <path id="seg0" d="M840 4470 V4540" stroke="{GRN2}" stroke-width="8" fill="none"/>
 {"".join(segs)}
 {"".join(nodes)}
</g>'''

# ---------- SET F: example 3, skill maker (3300, 4600)
SCAT = [("Pull last week's numbers", 2850, 4290, -3), ("Paste into the template", 3175, 4382, 3), ("Write the summary", 2880, 4474, 2),
        ("Check the tone", 3250, 4566, -2), ("Send it to the team", 2930, 4658, -2)]
sc = "".join(f'<g id="sp{k}" transform="rotate({r} {x + 170} {y + 35})"><rect x="{x}" y="{y}" width="{len(t) * 17 + 40}" height="70" rx="14" fill="{PAPER}"/>{tx(x + 20, y + 47, t, 32, INK)}</g>' for k, (t, x, y, r) in enumerate(SCAT))
def report(x, y, id):
    return f'<g id="{id}"><rect x="{x}" y="{y}" width="180" height="220" rx="14" fill="{PAPER}"/><rect x="{x + 22}" y="{y + 26}" width="120" height="16" rx="6" fill="{INK2}"/>' + "".join(f'<rect x="{x + 26 + i * 32}" y="{y + 160 - h}" width="22" height="{h}" rx="4" fill="{GRN}"/>' for i, h in enumerate([40, 70, 55, 90])) + f'<rect x="{x + 22}" y="{y + 178}" width="136" height="12" rx="6" fill="#cfc8bb"/></g>'
setF = f'''
<g id="setF">
 {hdr(2830, 4140, "3", "Skill maker")}
 {sc}
 <g id="wrCard"><rect x="2900" y="4330" width="700" height="240" rx="28" fill="#0d3a2e" stroke="{GRN}" stroke-width="5"/>
  {tx(2940, 4396, "SKILL", 32, GRN2, "mono")}{tx(2940, 4468, "Weekly report", 60, CREAM, weight=700)}
  {tx(2940, 4530, "5 steps · same every time", 32, GRN2)}</g>
 <g id="team">{"".join(f'<g><circle cx="{2980 + k * 260}" cy="4660" r="40" fill="#2a3b35"/><path d="M{2940 + k * 260} 4750 q40 -50 80 0" fill="#2a3b35"/></g>' for k in range(3))}</g>
 {report(2890, 4780, "rp0")}{report(3150, 4780, "rp1")}{report(3410, 4780, "rp2")}
 <g id="sameTag">{tx(3630, 5060, "SAME EVERY TIME", 30, GRN2, "mono", "end")}</g>
</g>'''

# ---------- SET G: skills building into a tower (1100, 6500)
SH = ["Client update", "Weekly report", "Proposal check", "Onboarding email", "Board summary", "Invoice chase"]
blocks = "".join(f'<g id="sk{k}"><rect x="770" y="{6880 - (k + 1) * 104 + 8}" width="580" height="96" rx="16" fill="#0d3a2e" stroke="{GRN}" stroke-width="3"/>{tx(800, 6880 - (k + 1) * 104 + 66, "SKILL", 27, GRN2, "mono")}{tx(910, 6880 - (k + 1) * 104 + 68, nm, 36, CREAM, weight=600)}</g>' for k, nm in enumerate(SH))
setG = f'''
<g id="setG">
 <rect x="740" y="6880" width="640" height="14" rx="7" fill="#3b2f22"/>
 {blocks}
 <rect x="1400" y="6256" width="30" height="624" rx="15" fill="#16241f"/>
 <rect id="meter" x="1400" y="6256" width="30" height="624" rx="15" fill="{GRN2}"/>
 {tx(1415, 6925, "VALUE", 27, MUT, "mono", "middle")}
 <g id="nativeTag"><rect x="830" y="6100" width="460" height="110" rx="20" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>{tx(1060, 6176, "AI-native", 64, GRN2, "serif", "middle")}</g>
</g>'''

# ---------- SET H: setup facts (3300, 6500)
FACTS = [("Claude or ChatGPT", "ADD THEM ONCE"), ("About 2 minutes", "TO SET UP"), ("Free with a work email", "GOOGLE OR MICROSOFT")]
LOGOS = '<image href="assets/media/claude-symbol.svg" x="3470" y="6168" width="76" height="76"/><image href="assets/media/chatgpt-logo.svg" x="3565" y="6168" width="76" height="76"/>'
fa = "".join(f'<g id="fa{k}"><rect x="2830" y="{6130 + k * 200}" width="830" height="170" rx="24" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>{tx(2870, 6130 + k * 200 + 80, a, 52, CREAM, weight=700)}{tx(2870, 6130 + k * 200 + 130, b, 28, GRN2, "mono")}{LOGOS if k == 0 else ""}</g>' for k, (a, b) in enumerate(FACTS))
setH = f'<g id="setH">{fa}</g>'

# ---------- SET I: end card (5500, 800)
setI = f"""
<g id="setI">
 <text id="wordmark" x="5470" y="470" text-anchor="middle" class="serif" font-size="124" fill="{CREAM}">hourglass ai</text>
 <g id="question">{tx(5470, 610, "Which job would you turn", 54, CREAM, "serif", "middle")}{tx(5470, 676, "into a skill first?", 54, CREAM, "serif", "middle")}
  {tx(5470, 734, "Tell us below.", 36, GRN2, "sans", "middle")}</g>
 <g id="resource"><rect x="5100" y="790" width="740" height="140" rx="26" fill="#0d3a2e" stroke="{GRN}" stroke-width="4"/>
  {tx(5470, 852, "AI Open Sauce · free", 48, CREAM, "sans", "middle", weight=700)}{tx(5470, 902, "THEHOURGLASS.AI/OPEN-SAUCE", 30, GRN2, "mono", "middle")}</g>
 <g id="credits">
  {tx(5470, 1000, "Source: thehourglass.ai/open-sauce and /skills, Nov 2026.", 27, MUT, "sans", "middle")}
  {tx(5470, 1036, "Prices shown as $X,XXX. Examples are illustrations.", 27, MUT, "sans", "middle")}
  {tx(5470, 1072, "Music: ‘Machina’ · Scott Buckley · CC-BY 4.0", 27, MUT, "sans", "middle")}
  {tx(5470, 1108, "Claude and ChatGPT marks identify the products; not affiliated.", 27, MUT, "sans", "middle")}
 </g>
</g>"""

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="6600" height="7400" viewBox="0 0 6600 7400">
<!-- SET A --> {setA}
<!-- SET J --> {setJ}
<!-- SET B --> {setB}
<!-- SET C --> {setC}
<!-- SET D --> {setD}
<!-- SET E --> {setE}
<!-- SET F --> {setF}
<!-- SET G --> {setG}
<!-- SET H --> {setH}
<!-- SET I --> {setI}
</svg>"""

svg = allow_overlap(svg, ['tg0', 'tg1', 'tg2', 'tg3', 'tg4', 'tg5', 'cd0', 'cd1', 'cd2', 'cd3', 'cd4', 'cd5', 'freeStamp'], 'price tags and FREE are stamped across the skill cards')
svg = allow_overlap(svg, ['chat', 'skillCard'], 'the skill card replaces the chat')
svg = allow_overlap(svg, ['aiwin', 'noEng'], 'the stamp lands on the window')
svg = allow_overlap(svg, ['sc0', 'sc2', 'sc5', 'bd1', 'bd2', 'bd3'], 'number badges highlight the chosen cards')
RAILS = [
    (0, T(21), "OFFER: THEHOURGLASS.AI/OPEN-SAUCE"),
    (T(21), T(42), "SECTORS AS LISTED ON THEHOURGLASS.AI/OPEN-SAUCE"),
    (T(70), T(84), "AS LISTED ON THEHOURGLASS.AI/SKILLS, 10 NOV 2026"),
    (T(198), T(215), "THEHOURGLASS.AI/SKILLS, NOV 2026"),
]
rail_html = "\n".join(f'<div class="rail abs" id="rail-{i}">{html.escape(t)}</div>' for i, (_, _, t) in enumerate(RAILS))
rail_js = "\n".join(f"HG.reveal(tl,'#rail-{i}',{{at:{max(0.001, a) + 0.05:.3f},duration:.2}});tl.to('#rail-{i}',{{opacity:0,duration:.12}},{b - 0.14:.3f});" for i, (a, b, _) in enumerate(RAILS))

f.events.sort(key=lambda e: e["visual_time_sec"])
vo = f.vo_node()
# One continuous bed at a constant level (owner review 16 Nov: music must not drop out and come back).
music = f.music_node("machina-even", DUR, MUSIC_GAIN, segments=[(0, DUR, 0.25, 2.4, MUSIC_GAIN)], track_offset=115.0)
sfx = f.sfx_nodes()

cam_js = []
for i, s in enumerate(P.SHOTS):
    typ, focus, scale, e = s["camera"][:4]
    if i == 0:
        cam_js.append(f"HG.world(tl,'#world',{{focus:[{focus[0]},{focus[1]}],scale:{scale}}});")
    else:
        cam_js.append(f"HG.camera(tl,'#world',{{at:{ev[e]:.3f},duration:0,focus:[{focus[0]},{focus[1]}],scale:{scale}}}); // {s['id']}")
W = lambda k: f"{ev[k]:.3f}"
SETS = {"#setA": [[0, T(21)]], "#setJ": [[T(21), T(42)]], "#setB": [[T(42), T(70)]], "#setC": [[T(70), T(84)]], "#setD": [[T(84), T(116)]],
        "#setE": [[T(116), T(151)]], "#setF": [[T(151), T(185)]], "#setG": [[T(185), T(198)]], "#setH": [[T(198), T(215)]], "#setI": [[T(215), DUR]]}
sets_js = "const SETS=" + json.dumps({k: [[round(a, 3), round(b, 3)] for a, b in v] for k, v in SETS.items()}) + ";"
CONV = json.dumps(conv)
TAGFLY = json.dumps([[-520, 60, -38], [520, 80, 34], [-540, 40, -26], [540, 60, 30], [-520, 120, -22], [520, 140, 28]])

ATM_BACK, ATM_FRONT, ATM_CSS, ATM_JS = atmosphere(DUR, seed=41)
JS = f"""
const tl=gsap.timeline({{paused:true}});
const F=(t,from,to,at,dur,ease='power2.inOut')=>tl.fromTo(t,from,{{...to,duration:dur,ease,immediateRender:false}},at);
{chr(10).join(cam_js)}
{sets_js}
gsap.set(['#hl0','#hl1','#hl2','#hl4','#flash'],{{opacity:0}});
Object.entries(SETS).forEach(([id,wins])=>{{gsap.set(id,{{opacity:id==='#setA'?1:0}});wins.forEach(([a,b])=>{{tl.set(id,{{opacity:1}},a);if(b<{DUR})tl.set(id,{{opacity:0}},b);}});}});
// ---- S1 hook: lit cards from frame one, price tags on 'thousands', tags tear on 'away', FREE on 'free'
F('#setAin',{{scale:1,svgOrigin:'1070 780'}},{{scale:1.045,svgOrigin:'1070 780'}},0,{ev['ev-free-stamp']:.3f},'none');
for(let k=0;k<6;k++){{gsap.set('#cd'+k,{{opacity:.42}});gsap.set('#cg'+k,{{opacity:0}});
 F('#cd'+k,{{opacity:.42,y:14}},{{opacity:1,y:0}},.02+k*.09,.28,'back.out(2)');
 F('#cg'+k,{{opacity:0}},{{opacity:1}},.02+k*.09,.1,'none');F('#cg'+k,{{opacity:1}},{{opacity:0}},.14+k*.09,.35,'power1.out');}}
for(let k=0;k<6;k++)HG.stamp(tl,'#tg'+k,{{at:{W('ev-thousands')}+k*.07,duration:.16}});
const TF={TAGFLY};
for(let k=0;k<6;k++){{tl.to('#tg'+k,{{y:-5,rotation:k%2?3:-3,transformOrigin:'50% 50%',duration:.07,repeat:9,yoyo:true,ease:'none'}},{W('ev-now')}+k*.02);
 F('#tg'+k,{{x:0,y:0,rotation:0,opacity:1,transformOrigin:'50% 50%'}},{{x:TF[k][0],y:TF[k][1],rotation:TF[k][2],opacity:0}},{W('ev-tags-off')}+k*.04,.42,'power2.in');}}
HG.stamp(tl,'#freeStamp',{{at:{W('ev-free-stamp')},duration:.18}});
for(let k=0;k<6;k++)F('#cg'+k,{{opacity:0}},{{opacity:1}},{W('ev-free-stamp')}+.05+k*.03,.2,'power1.out');
F('#flash',{{opacity:0}},{{opacity:.22}},{W('ev-free-stamp')},.06,'none');F('#flash',{{opacity:.22}},{{opacity:0}},{ev['ev-free-stamp'] + 0.06:.3f},.4,'power1.out');
tl.to('#setA',{{keyframes:[{{x:-10}},{{x:9}},{{x:-6}},{{x:4}},{{x:0}}],duration:.3}},{W('ev-free-stamp')});
HG.reveal(tl,'#osTag',{{at:{ev['ev-free-stamp'] + 0.4:.3f},duration:.3,from:{{y:14}},to:{{y:0}}}});
// ---- S1b what we've learned: industries pour into the stack, 20+ companies, into your team's AI
HG.reveal(tl,'#lrnHead',{{at:{ev['ev-learned'] + 0.02:.3f},duration:.25}});
HG.reveal(tl,'#cnt',{{at:{ev['ev-learned'] + 0.1:.3f},duration:.3}});
HG.counter(tl,'#twentyNum',{{at:{ev['ev-learned'] + 0.1:.3f},duration:{ev['ev-twenty'] - ev['ev-learned'] + 0.3:.2f},from:0,to:20,format:v=>Math.min(20,Math.round(v))+(v>19.5?'+':'')}});
const CV={CONV};
for(let k=0;k<10;k++){{HG.reveal(tl,'#ch'+k,{{at:{ev['ev-learned'] + 0.15:.3f}+k*.13,duration:.26,from:{{x:k%2?60:-60,scale:.8,transformOrigin:'50% 50%'}},to:{{x:0,scale:1}}}});
 F('#ch'+k,{{x:0,y:0,scale:1,opacity:1,transformOrigin:'50% 50%'}},{{x:CV[k][0],y:CV[k][1],scale:.3,opacity:0}},{W('ev-twenty')}+k*.05,.42,'power2.in');}}
HG.reveal(tl,'#stack',{{at:{ev['ev-twenty'] + 0.35:.3f},duration:.3,from:{{scale:.85,transformOrigin:'50% 50%'}},to:{{scale:1}}}});
HG.reveal(tl,'#aiwin',{{at:{ev['ev-twenty'] + 0.6:.3f},duration:.3,from:{{y:20}},to:{{y:0}}}});
gsap.set('#added',{{opacity:0}});
F('#stack',{{y:0,scale:1,opacity:1,transformOrigin:'50% 50%'}},{{y:230,scale:.55,opacity:0}},{W('ev-team')},.36,'power2.in');
F('#added',{{opacity:0,y:10}},{{opacity:1,y:0}},{ev['ev-team'] + 0.3:.3f},.25,'power2.out');
HG.stamp(tl,'#noEng',{{at:{W('ev-no-eng')},duration:.18}});
// ---- S2 why it matters: a new chat starts from scratch; a skill keeps it
HG.reveal(tl,'#chat',{{at:{ev['ev-why'] + 0.02:.3f},duration:.3,from:{{y:20}},to:{{y:0}}}});
gsap.set('#chatNo2',{{opacity:0}});
F('#newBtn',{{scale:1,transformOrigin:'50% 50%'}},{{scale:.9}},{W('ev-new-chat')},.1,'power2.out');F('#newBtn',{{scale:.9,transformOrigin:'50% 50%'}},{{scale:1}},{ev['ev-new-chat'] + 0.1:.3f},.2,'power2.out');
F('#chr',{{attr:{{width:780}}}},{{attr:{{width:0}}}},{W('ev-scratch')},.24,'power2.in');
F('#reply',{{opacity:1}},{{opacity:0}},{W('ev-scratch')},.2,'none');
F('#chatNo1',{{opacity:1}},{{opacity:0}},{W('ev-scratch')},.1,'none');F('#chatNo2',{{opacity:0}},{{opacity:1}},{W('ev-scratch')},.1,'none');
HG.stamp(tl,'#scratchTag',{{at:{ev['ev-scratch'] + 0.12:.3f},duration:.18}});
F('#chr',{{attr:{{width:0}}}},{{attr:{{width:780}}}},{W('ev-retype')},.95,'none');
F(['#chat','#scratchTag'],{{opacity:1}},{{opacity:.18}},{ev['ev-skill-replaces'] - 0.1:.3f},.3,'none');
HG.reveal(tl,'#skillCard',{{at:{W('ev-skill-replaces')},duration:.35,from:{{y:60,scale:.94,transformOrigin:'50% 50%'}},to:{{y:0,scale:1}}}});
F(['#skl0','#skl1','#skl2'],{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1}},{T(56):.3f},.5,'power2.out');
HG.reveal(tl,'#everyTag',{{at:{W('ev-every-time')},duration:.3}});
// ---- S3 eleven skills, playbooks, more on the way; three chosen
HG.reveal(tl,'#hub',{{at:{ev['ev-eleven'] + 0.02:.3f},duration:.25}});
for(let k=0;k<11;k++)HG.reveal(tl,'#sc'+k,{{at:{W('ev-eleven')}+.15+k*.08,duration:.26,from:{{y:24}},to:{{y:0}}}});
HG.reveal(tl,'#elevenTag',{{at:{ev['ev-eleven'] + 0.1:.3f},duration:.2}});
HG.counter(tl,'#elevenNum',{{at:{ev['ev-eleven'] + 0.15:.3f},duration:.9,from:0,to:11,format:v=>Math.min(11,Math.floor(v+.5))+' SKILLS'}});
HG.reveal(tl,'#pbk',{{at:{W('ev-playbooks')},duration:.32,from:{{x:-30}},to:{{x:0}}}});
HG.reveal(tl,'#more',{{at:{W('ev-more')},duration:.3}});
F(['#sc1','#sc3','#sc4','#sc6','#sc7','#sc8','#sc9','#sc10','#pbk','#more','#hub'],{{opacity:1}},{{opacity:.3}},{W('ev-three')},.3,'none');
[1,2,3].forEach((n,i)=>HG.stamp(tl,'#bd'+n,{{at:{W('ev-three')}+i*.17,duration:.16}}));
// ---- S4 example 1
HG.reveal(tl,'#hdr1',{{at:{ev['ev-ex1'] + 0.05:.3f},duration:.3,from:{{x:-16}},to:{{x:0}}}});
[0,1,2,4].forEach((k,i)=>{{F('#hl'+k,{{opacity:0}},{{opacity:.35}},{T(88):.3f}+i*.1,.15,'none');}});
[0,1,2,4].forEach((k,i)=>HG.drawLine(tl,'#st'+k,{{at:{W('ev-tells-struck')}+i*.12,duration:.28}}));
HG.reveal(tl,'#human',{{at:{W('ev-human-version')},duration:.4,from:{{y:30}},to:{{y:0}}}});
// ---- S5 example 2: the path builds step by step, then what's worth copying
HG.reveal(tl,'#hdr2',{{at:{ev['ev-ex2'] + 0.05:.3f},duration:.3,from:{{x:-16}},to:{{x:0}}}});
HG.reveal(tl,'#site',{{at:{T(121):.3f},duration:.35,from:{{y:-20}},to:{{y:0}}}});
[['ev-funnel-draw',0],['ev-node1',1],['ev-node2',2],['ev-node3',3]].forEach(([e,k])=>{{const a={{'ev-funnel-draw':{W('ev-funnel-draw')},'ev-node1':{W('ev-node1')},'ev-node2':{W('ev-node2')},'ev-node3':{W('ev-node3')}}}[e];HG.drawLine(tl,'#seg'+k,{{at:a-.2,duration:.2}});HG.reveal(tl,'#nd'+k,{{at:a,duration:.25,from:{{scale:.9,transformOrigin:'50% 50%'}},to:{{scale:1}}}});HG.reveal(tl,'#nt'+k,{{at:a+.1,duration:.25,from:{{x:-10}},to:{{x:0}}}});}});
F('#nd0',{{scale:1,transformOrigin:'50% 50%'}},{{scale:1.08}},{T(140):.3f},.15,'power2.out');F('#nd0',{{scale:1.08,transformOrigin:'50% 50%'}},{{scale:1}},{T(140) + 0.15:.3f},.25,'power2.inOut');
F('#nd3',{{scale:1,transformOrigin:'50% 50%'}},{{scale:1.08}},{T(144):.3f},.15,'power2.out');F('#nd3',{{scale:1.08,transformOrigin:'50% 50%'}},{{scale:1}},{T(144) + 0.15:.3f},.25,'power2.inOut');
F(['#row1','#row3'],{{opacity:1}},{{opacity:.3}},{W('ev-copy-tags')},.35,'power1.out');
HG.stamp(tl,'#cp0',{{at:{W('ev-copy-tags')},duration:.2}});HG.stamp(tl,'#cp2',{{at:{ev['ev-copy-tags'] + 0.18:.3f},duration:.2}});
// ---- S6 example 3
HG.reveal(tl,'#hdr3',{{at:{ev['ev-ex3'] + 0.05:.3f},duration:.3,from:{{x:-16}},to:{{x:0}}}});
[0,1,2,3,4].forEach(k=>HG.reveal(tl,'#sp'+k,{{at:{T(157):.3f}+k*.18,duration:.25}}));
[0,1,2,3,4].forEach(k=>F('#sp'+k,{{opacity:1,x:0,y:0,scale:1,transformOrigin:'50% 50%'}},{{opacity:0,x:[260,-60,240,-120,180][k],y:[150,90,-30,-90,-200][k],scale:.3}},{W('ev-report-fold')}+k*.05,.45,'power2.in'));
HG.reveal(tl,'#wrCard',{{at:{ev['ev-report-fold'] + 0.35:.3f},duration:.3,from:{{scale:.9,transformOrigin:'50% 50%'}},to:{{scale:1}}}});
HG.reveal(tl,'#team',{{at:{T(174):.3f},duration:.3}});
[0,1,2].forEach(k=>HG.reveal(tl,'#rp'+k,{{at:{W('ev-three-runs')}+k*.15,duration:.3,from:{{y:-40}},to:{{y:0}}}}));
HG.reveal(tl,'#sameTag',{{at:{T(180):.3f},duration:.3}});
// ---- S7 shelf
gsap.set('#meter',{{scaleY:0,transformOrigin:'50% 100%'}});
[0,1,2,3,4,5].forEach(k=>{{HG.reveal(tl,'#sk'+k,{{at:{W('ev-shelf-stack')}+k*.42,duration:.32,from:{{y:-140}},to:{{y:0,ease:'back.out(1.4)'}}}});F('#meter',{{scaleY:k/6,transformOrigin:'50% 100%'}},{{scaleY:(k+1)/6}},{W('ev-shelf-stack')}+k*.42+.2,.3,'power2.out');}});
HG.stamp(tl,'#nativeTag',{{at:{W('ev-ai-native')},duration:.25}});
// ---- S8 setup facts
gsap.set(['#fa0','#fa1','#fa2'],{{opacity:.28}});
[[0,{W('ev-fact0')}],[1,{W('ev-fact1')}],[2,{W('ev-fact2')}]].forEach(([k,a])=>F('#fa'+k,{{opacity:.28}},{{opacity:1}},a,.3,'power1.out'));
// ---- S9 end card
HG.reveal(tl,'#wordmark',{{at:{ev['ev-endcard'] + 0.1:.3f},duration:.5}});
HG.reveal(tl,'#question',{{at:{ev['ev-endcard'] + 0.3:.3f},duration:.5,from:{{y:12}},to:{{y:0}}}});
HG.reveal(tl,'#resource',{{at:{T(227):.3f},duration:.4,from:{{y:12}},to:{{y:0}}}});
HG.reveal(tl,'#credits',{{at:{T(233):.3f},duration:.4}});
{ATM_JS}
{rail_js}
{f.caption_js()}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines.film=tl;
"""

extra_css = ATM_CSS + ".rail{left:86px;top:1350px;font:22px/1.3 Plex,monospace;color:#a3b5ab;letter-spacing:.3px;width:840px;opacity:0}"
out = HEAD.format(title="Open Sauce skills · revision 4", bg=BG, ww=6600, wh=7400, extra_css=extra_css)
out += f"""<div id="root" data-composition-id="film" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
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
"""
open(os.path.join(f.dir, "index.html"), "w").write(out)
f.write_records(DUR, records.shots_json(P), "Narration placed whole.")
f.write_ledger({"source": "Scott Buckley, 'Machina', www.scottbuckley.com.au/library/machina/; level-evened derivative made locally with ffmpeg dynaudnorm (f=500, g=15, p=0.9, m=6) so one continuous bed sits evenly under the voice (CC-BY 4.0 permits adaptation; credited)", "credit": P.MUSIC["credit_required"]},
               "Code-drawn skill cards with placeholder price tags, industry chips, team AI window, chat, skill cards, AI draft, competitor path, report, shelf, setup facts and end card (HTML/SVG/GSAP).",
               media=[{"id": "LG1", "type": "logo", "file": "assets/media/claude-symbol.svg", "source": "Wikimedia Commons, File:Claude AI symbol.svg (credit: anthropic.com; CC0)", "usage_basis": "Editorial identification of the product named; not affiliated"},
                      {"id": "LG2", "type": "logo", "file": "assets/media/chatgpt-logo.svg", "source": "Wikimedia Commons, File:ChatGPT logo.svg (credit: OpenAI; public domain as a simple logo; trademark of OpenAI)", "usage_basis": "Editorial identification of the product named; not affiliated"}],
               policy="Code illustration plus the Claude and ChatGPT marks (editorial identification).", approved_on="2026-11-16")
print(json.dumps({"duration": DUR, "speech_end": round(t_speech_end, 2), "events": len(f.events), "captions": len(f.caps)}))
