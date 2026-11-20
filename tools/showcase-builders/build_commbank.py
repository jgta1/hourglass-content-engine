import sys, os, json, html
sys.path.insert(0, os.path.dirname(__file__))
from filmlib import Film, HEAD, allow_overlap, atmosphere
import plan_commbank as P
import records

f = Film(P.SLUG, offset=0.15)
MUSIC_GAIN = float(os.environ.get("HG_MUSIC_GAIN", "0.096"))
T = f.t
E = f.e
N = len(f.words)
t_speech_end = E(N - 1)
DUR = round(t_speech_end + 3.4, 2)

# ------------------------------------------------------------------ events (word indices from the real take)
ev = {}
def EV(id, time, desc):
    ev[id] = round(time, 3); f.ev(id, time, desc)
EV("ev-open", 0.0, "Live call opens: scammer side, reconstructed timer at 2:11:56, the 'victim' card")
EV("ev-hook-push", T(11), "Camera pushes in on the victim card (words: The person)")
EV("ev-hook-ai", T(20), "The victim card flips to AI · BOT ID 48213 (word: AI)")
EV("ev-fleet", T(21), "Cut: one bot handset under Apate's logo (word: It's)")
EV("ev-fleet-scale", T(26), "Handsets fill out ring by ring as the camera rises; 200,000+ lands (words: two hundred thousand)")
EV("ev-apate-sydney", T(34), "Label: Apate · Sydney (word: Sydney)")
EV("ev-first-customer", T(38), "Tag: FIRST CUSTOMER (words: first customer)")
EV("ev-cba-mark", T(41), "CommBank's mark lands beside the tag (word: Australia's biggest bank)")
EV("ev-cba-name", T(44), "Name: CommBank (word: CommBank)")
EV("ev-stakes", T(45), "Cut: a person on a phone call; scam ring pulses; plate: phone calls, biggest scam losses (word: Phone)")
EV("ev-ai-tactics", T(59), "Red glitching plate: scammers use AI to refine tactics (word: AI)")
EV("ev-question", T(64), "Call controls appear; camera pushes in (word: So why)")
EV("ev-callctl", T(64) + 1.05, "The call controls appear as the push-in lands (words: So why)")
EV("ev-hangup-away", T(69), "The hang-up button slides away and the call bar keeps stretching (word: want)")
EV("ev-kaafar", T(76), "Cut: Kaafar's press photo and the picnic memory (words: The idea)")
EV("ev-picnic", T(82), "Label: FAMILY PICNIC (word: picnic)")
EV("ev-kaafar-name", T(83), "Name strip: Prof. Dali Kaafar (word: Professor)")
EV("ev-picnic-answer", T(90), "The picnic call timer starts (word: kept)")
EV("ev-picnic-44", T(95) + 0.35, "The timer settles on 44:00 (words: forty-four minutes)")
EV("ev-scale", T(99), "Camera pulls back from the picnic (words: what if AI)")
EV("ev-scale-grid", T(105), "The picnic phone copies outward into a grid (words: at scale)")
EV("ev-personas", T(107), "Cut: three persona cards (words: So each bot)")
EV("ev-persona-number", T(117), "Each card's phone number appears (word: number)")
EV("ev-persona-personality", T(118), "Each card's personality appears (word: personality)")
EV("ev-persona-slang", T(121), "Each card's slang line appears (word: slang)")
EV("ev-junction", T(122), "Camera moves down to the junction; red scam calls head toward customers (words: CommBank says)")
EV("ev-diverted-tag", T(124), "Tag: hundreds of thousands diverted (word: hundreds)")
EV("ev-divert", T(132), "The switch flips; calls bend into the bots (word: diverted)")
EV("ev-build", T(135) - 2.2, "Diverted calls quicken and the bot branch brightens ahead of the turn")
EV("ev-turn", T(135), "Cut inside one bot conversation (word: But)")
EV("ev-waste-strike", T(142), "TIME WASTED is struck through (word: isn't)")
EV("ev-scam-message", T(145), "The scammer's payment request arrives with a link (word: While)")
EV("ev-account-message", T(147) + 0.3, "The scammer sends the account details")
EV("ev-recording", T(151), "RECORDING header pulses (word: records)")
EV("ev-link-flag", T(157), "The fake link is flagged (word: fake)")
EV("ev-account-flag", T(162), "The account is flagged: where the money lands (word: accounts)")
EV("ev-intel-wire", T(170), "The two evidence chips slide down the wire into the bank; camera follows (words: CommBank feeds)")
EV("ev-systems", T(176), "The scam systems light as the evidence arrives (word: systems)")
EV("ev-near-real-time", T(178), "Tag: near real time (words: near real time)")
EV("ev-tactics-change", T(183), "Tick: new pattern added (word: tactics)")
EV("ev-customer-warning", T(188), "A customer's phone shows a scam warning (word: warn)")
EV("ev-blocked", T(191), "BLOCKED stamps on the payment (word: block)")
EV("ev-callback", T(198), "Cut back to the opening call (words: The scammer thinks)")
EV("ev-evidence-stamp", T(211), "The call is stamped EVIDENCE · 1 LINK · 1 ACCOUNT (word: evidence)")
EV("ev-meaning", T(217), "Cut: a single ANSWER pill (word: That's)")
EV("ev-answer", T(222), "ANSWER pill lights (words: AI that doesn't just answer)")
EV("ev-learns", T(228), "The loop draws: conversation → learn (word: learns)")
EV("ev-acts", T(233), "Loop completes: act (word: acts)")
EV("ev-endcard", T(236), "End card: wordmark and the question (words: What could)")

# ------------------------------------------------------------------ captions
breaks = [11, 21, 30, 36, 41, 45, 54, 58, 64, 76, 83, 90, 97, 107, 114, 122, 130, 135, 145, 149, 156, 159, 170, 177, 181, 190, 198, 205, 210, 217, 222, 227, 236, 242]
f.captions(breaks)

# ------------------------------------------------------------------ camera (built framing = shot plan)
CAM = {  # id: (type, focus, scale, event, duration)
    "S1": ("cut", (1100, 740), 1.0, "ev-open", 0),
    "S2": ("move", (1210, 700), 1.18, "ev-hook-push", 1.6),
    "S3": ("cut", (3300, 800), 1.0, "ev-fleet", 0),
    "S4": ("move", (3300, 860), 0.85, "ev-fleet-scale", 1.6),
    "S5": ("cut", (1100, 2700), 1.0, "ev-stakes", 0),
    "S6": ("move", (1100, 2900), 1.12, "ev-question", 1.2),
    "S7": ("cut", (3300, 2700), 1.0, "ev-kaafar", 0),
    "S8": ("move", (3300, 2760), 0.85, "ev-scale", 1.4),
    "S9": ("cut", (1100, 4600), 1.0, "ev-personas", 0),
    "S10": ("move", (1100, 4740), 0.95, "ev-junction", 1.2),
    "S11": ("cut", (3300, 4600), 1.05, "ev-turn", 0),
    "S12": ("move", (3300, 6385), 1.0, "ev-intel-wire", 1.8),
    "S13": ("cut", (1100, 740), 1.05, "ev-callback", 0),
    "S14": ("cut", (1100, 6500), 1.0, "ev-meaning", 0),
    "S15": ("cut", (5500, 800), 1.0, "ev-endcard", 0),
}
CENTRES = {1100, 3300, 5500}  # frame balance: content [c-450, c+390] sits centred at x 120..960
CAM = {k: (v[0], ((v[1][0] - 30) if v[1][0] in CENTRES else v[1][0], v[1][1]), *v[2:]) for k, v in CAM.items()}
FOCUS_X = {'S1': 1110, 'S2': 1111, 'S3': 3300, 'S4': 3300, 'S7': 3256, 'S8': 3300, 'S9': 1090, 'S10': 1075, 'S11': 3240, 'S12': 3300, 'S13': 1110, 'S14': 1090, 'S15': 5465}  # per-shot horizontal balance from the measured frame margins (picture_off_centre)
CAM = {k: (v[0], (FOCUS_X.get(k, v[1][0]), v[1][1]), *v[2:]) for k, v in CAM.items()}
for s in P.SHOTS:
    typ, focus, scale, e, dur = CAM[s["id"]]
    s["camera"] = (typ, focus, scale, e, dur) if typ == "move" else (typ, focus, scale, e)

# ------------------------------------------------------------------ palette + helpers
BG = "#0a1412"; CREAM = "#f7f6f2"; MUT = "#9fb3a6"; GRN = "#10A37F"; GRN2 = "#5fd3ae"; RED = "#E5484D"; RED2 = "#ff8a8d"; AMB = "#E0A43A"
PANEL = "#13241f"; LINE = "#2f4a42"; DARK = "#0f1d19"

def tx(x, y, s, size, fill=CREAM, cls="sans", anchor="start", ess=True, id=None, weight=None, extra=""):
    a = f' id="{id}"' if id else ""
    w = f' font-weight="{weight}"' if weight else ""
    e = " data-hg-essential" if ess else ""
    return f'<text{a}{e} x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w} {extra}>{html.escape(s)}</text>'

def handset(x, y, w=26, h=46, fill="#1d3a32", stroke="#3f6b5f"):
    return f'<rect x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'

# ---------- SET A: the call (1100, 800)
bars_s = "".join(f'<rect x="{790 + i * 19}" y="880" width="11" height="60" rx="5" fill="{RED}"/>' for i in range(12))
setA = f'''
<g id="setA">
 <rect x="690" y="380" width="840" height="680" rx="34" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
 <circle id="liveDot" cx="742" cy="443" r="11" fill="{RED}"/>
 {tx(766, 455, "LIVE CALL", 32, MUT, "mono")}
 <text id="callTimer" data-hg-essential data-hg-illustrative="reconstructed clock" x="1450" y="462" class="mono" font-size="60" fill="{CREAM}" text-anchor="end">2:11:56</text>
 <g id="scammer">
  <circle cx="900" cy="690" r="72" fill="#2a1416" stroke="{RED}" stroke-width="4"/>
  <path d="M790 860 Q790 770 900 770 Q1010 770 1010 860 Z" fill="#2a1416" stroke="{RED}" stroke-width="4"/>
  <path d="M822 690 Q822 600 900 600 Q978 600 978 690" fill="none" stroke="{RED2}" stroke-width="9" stroke-linecap="round"/>
  <rect x="808" y="672" width="22" height="44" rx="8" fill="{RED2}"/><rect x="970" y="672" width="22" height="44" rx="8" fill="{RED2}"/>
  <path d="M819 712 Q840 760 880 752" fill="none" stroke="{RED2}" stroke-width="6" stroke-linecap="round"/>
 </g>
 <g id="barsS">{bars_s}</g>
 {tx(900, 1010, "SCAMMER", 32, RED2, "mono", "middle")}
 <path id="callLine" d="M1030 760 L1160 760" stroke="{MUT}" stroke-width="4" stroke-dasharray="8 10"/>
 <g id="victimCard">
  <rect x="1170" y="560" width="300" height="420" rx="26" fill="#1b2c27" stroke="{LINE}" stroke-width="3"/>
  <g id="vcFront">
   <circle cx="1320" cy="672" r="62" fill="#d8c9b4"/>
   <path d="M1268 652 Q1320 590 1372 652 Q1360 618 1320 612 Q1280 618 1268 652Z" fill="#b9b2a8"/>
   {tx(1320, 800, "Bev, 72", 46, CREAM, "sans", "middle", weight=600)}
   {tx(1320, 852, "Geelong, VIC", 32, MUT, "sans", "middle")}
   <g fill="{GRN2}">{"".join(f'<rect x="{1252 + i * 15}" y="{905 - (i % 3) * 6}" width="9" height="{18 + (i % 3) * 12}" rx="4"/>' for i in range(10))}</g>
  </g>
  <g id="vcBack" data-layout-allow-overlap>
   <rect x="1170" y="560" width="300" height="420" rx="26" fill="#0d3a2e" stroke="{GRN}" stroke-width="4"/>
   {tx(1320, 800, "AI", 170, GRN2, "serif", "middle")}
   {tx(1320, 880, "BOT · ID 48213", 30, CREAM, "mono", "middle")}
  </g>
 </g>
 <g id="evidenceStamp" data-layout-allow-overlap>
  <g transform="rotate(-8 1100 770)">
   <rect x="830" y="680" width="540" height="190" rx="14" fill="rgba(10,20,18,.82)" stroke="{GRN2}" stroke-width="7"/>
   {tx(1100, 785, "EVIDENCE", 92, GRN2, "serif", "middle")}
   {tx(1100, 840, "1 LINK · 1 ACCOUNT", 34, CREAM, "mono", "middle")}
  </g>
 </g>
</g>'''

# ---------- SET B: Apate fleet + CommBank (3300, 800)
rings = []
import math
for k in range(7):
    r = 130 + k * 92
    n = 10 + k * 7
    hs = []
    for j in range(n):
        a = 2 * math.pi * j / n + k * 0.31
        x, y = 3300 + r * math.cos(a), 860 + r * 0.72 * math.sin(a)
        hs.append(handset(x, y, 24, 42))
    rings.append(f'<g id="ring{k}">{"".join(hs)}</g>')
setB = f'''
<g id="setB">
 {"".join(rings)}
 <g id="heroHandset">{handset(3300, 860, 60, 104, "#14513f", GRN)}<circle cx="3300" cy="860" r="94" fill="none" stroke="{GRN}" stroke-width="3" opacity=".6"/></g>
 <defs><radialGradient id="apScrim" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{BG}" stop-opacity=".97"/><stop offset=".62" stop-color="{BG}" stop-opacity=".9"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient><radialGradient id="apGlowG" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{GRN}" stop-opacity=".16"/><stop offset=".55" stop-color="{GRN}" stop-opacity=".06"/><stop offset="1" stop-color="{GRN}" stop-opacity="0"/></radialGradient></defs>
 <ellipse id="apScrimTop" cx="3300" cy="560" rx="520" ry="300" fill="url(#apScrim)"/>
 <ellipse id="apScrimCba" cx="3300" cy="1105" rx="470" ry="230" fill="url(#apScrim)"/>
 <ellipse id="apGlow" cx="3300" cy="445" rx="330" ry="150" fill="url(#apGlowG)"/>
 <image id="apateLogo" href="assets/media/apate-logo.svg" x="3125" y="355" width="350" height="179"/>
 <g id="fleetPlate"><rect x="3020" y="545" width="560" height="120" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>
  {tx(3300, 630, "200,000+ bots", 76, CREAM, "serif", "middle", id="fleetBig")}</g>
 <g id="sydneyTag"><rect x="3120" y="680" width="360" height="62" rx="12" fill="{PANEL}"/>{tx(3300, 723, "APATE · SYDNEY", 34, MUT, "mono", "middle")}</g>
 <g id="cbaGroup"><rect x="2980" y="990" width="640" height="230" rx="22" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/></g>
 {tx(3300, 1046, "FIRST CUSTOMER", 36, AMB, "mono", "middle", id="firstCust")}
 <image id="cbaMark" href="assets/media/commbank-logo.svg" x="3090" y="1072" width="110" height="110"/>
 {tx(3222, 1152, "CommBank", 64, CREAM, "sans", "start", id="cbaName", weight=700)}
</g>'''

# ---------- SET C: stakes (1100, 2700)
setC = f'''
<g id="setC">
 <clipPath id="photoClip"><rect x="650" y="2250" width="840" height="490" rx="26"/></clipPath>
 <image id="phonePhoto" href="assets/media/phone-call-unsplash.jpg" x="650" y="2250" width="840" height="490" preserveAspectRatio="xMidYMid slice" clip-path="url(#photoClip)"/>
 <rect x="650" y="2250" width="840" height="490" rx="26" fill="none" stroke="{LINE}" stroke-width="3"/>
 <g id="scamRing"><circle cx="912" cy="2491" r="96" fill="none" stroke="{RED}" stroke-width="6"/><circle cx="912" cy="2491" r="132" fill="none" stroke="{RED}" stroke-width="3" opacity=".6"/></g>
 <g id="lossPlate"><rect x="650" y="2760" width="840" height="112" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>
  {tx(680, 2812, "Phone calls: the biggest scam losses", 40, CREAM, weight=600)}
  {tx(680, 2853, "NASC DATA, 2024 · VIA COMMBANK", 27, MUT, "mono")}</g>
 <g id="aiPlate">
  <rect x="650" y="2890" width="840" height="74" rx="16" fill="#2a1416" stroke="{RED}" stroke-width="3"/>
  <g id="aiGlitchR" opacity=".55">{tx(684, 2939, "Scammers use AI to refine their tactics", 36, "#ff3b5c", ess=False)}</g>
  <g id="aiGlitchC" opacity=".45">{tx(684, 2939, "Scammers use AI to refine their tactics", 36, "#3be0ff", ess=False)}</g>
  {tx(684, 2939, "Scammers use AI to refine their tactics", 36, RED2, id="aiText")}
 </g>
 <g id="callCtl">
  <rect x="650" y="3000" width="840" height="300" rx="26" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
  {tx(690, 3058, "CALL TIME", 30, MUT, "mono")}
  <text id="ctlTimer" data-hg-essential data-hg-illustrative="reconstructed clock" x="1450" y="3062" class="mono" font-size="44" fill="{CREAM}" text-anchor="end">0:47:12</text>
  <rect x="690" y="3092" width="760" height="26" rx="13" fill="#1d2f2a"/>
  <rect id="ctlBar" x="690" y="3092" width="760" height="26" rx="13" fill="{AMB}"/>
  <g id="hangup"><circle cx="1360" cy="3205" r="50" fill="{RED}"/><path d="M1330 3212 q30 -26 60 0 l-8 12 q-22 -14 -44 0z" fill="{CREAM}"/></g>
  {tx(690, 3218, "Hang up?", 44, CREAM, id="hangLabel")}
  {tx(690, 3268, "STILL TALKING", 30, AMB, "mono", id="stillTalking")}
 </g>
</g>'''

# ---------- SET D: Kaafar + picnic (3300, 2700)
grid = []
for gy in range(3):
    for gx in range(9):
        x, y = 2760 + gx * 135, 3040 + gy * 110
        grid.append(f'<g id="gp{gy}_{gx}">{handset(x, y, 40, 70, "#1b2b20", "#6b8a6a")}</g>')
checks = "".join(f'<rect x="{3320 + (i % 8) * 40}" y="{2520 + (i // 8) * 40}" width="40" height="40" fill="{"#5a2f2a" if (i + i // 8) % 2 else "#d9cfbf"}" opacity=".55"/>' for i in range(8 * 5))
setD = f'''
<g id="setD">
 <clipPath id="kaafarClip"><rect x="2830" y="2240" width="430" height="560" rx="24"/></clipPath>
 <image id="kaafarPhoto" href="assets/media/kaafar-commbank-press.jpg" x="2830" y="2240" width="430" height="560" preserveAspectRatio="xMidYMid slice" clip-path="url(#kaafarClip)"/>
 <g id="nameStrip"><rect x="2830" y="2815" width="430" height="118" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>
  {tx(2852, 2866, "Prof. Dali Kaafar", 40, CREAM, weight=600)}
  {tx(2852, 2912, "Founder, Apate", 34, MUT)}</g>
 <g id="picnicCard">
  <rect x="3280" y="2240" width="400" height="560" rx="24" fill="#16261d" stroke="#3b5a45" stroke-width="3"/>
  {tx(3305, 2298, "FAMILY PICNIC", 34, "#c9d9b8", "mono", id="picnicLabel")}
  <text id="picnicTimer" data-hg-essential data-hg-illustrative="reconstructed clock" x="3480" y="2420" class="mono" font-size="76" fill="{CREAM}" text-anchor="middle">00:00</text>
  {checks}
  <g id="picPhone">{handset(3480, 2640, 70, 120, "#0f1714", "#9fb3a6")}<circle id="picDot" cx="3480" cy="2598" r="10" fill="{AMB}"/></g>
 </g>
 <g id="phoneGrid">{"".join(grid)}</g>
</g>'''

# ---------- SET E: personas + junction (1100, 4600)
personas = [("Bev, 72", "Chatty, retired", "“No worries, love”", "04•• ••• 218", "#d8c9b4"),
            ("Dave, 45", "Tradie, busy", "“Hang on, mate”", "04•• ••• 907", "#c8a98a"),
            ("Priya, 33", "Nurse, on break", "“Too easy”", "04•• ••• 553", "#a98c74")]
pc = []
for k, (nm, pers, slang, num, skin) in enumerate(personas):
    x0 = 690 + k * 272
    cx = x0 + 128
    pc.append(f'''<g id="pcard{k}"><rect x="{x0}" y="4230" width="256" height="340" rx="22" fill="#1b2c27" stroke="{LINE}" stroke-width="3"/>
  <circle cx="{cx}" cy="4296" r="40" fill="{skin}"/>
  {tx(cx, 4378, nm, 38, CREAM, "sans", "middle", weight=600)}
  <g id="pnum{k}">{tx(cx, 4428, num, 30, MUT, "mono", "middle")}</g>
  <g id="ppers{k}">{tx(cx, 4476, pers, 30, CREAM, "sans", "middle")}</g>
  <g id="pslang{k}">{tx(cx, 4528, slang, 30, GRN2, "serif", "middle")}</g></g>''')
pulses = "".join(f'<circle id="pl{i}" cx="0" cy="0" r="13" fill="{RED}"/>' for i in range(10))
setE = f'''
<g id="setE">
 {"".join(pc)}
 <g id="junction">
  {tx(690, 4692, "SCAM CALLS", 32, RED2, "mono")}
  <path d="M700 4740 L1060 4900" stroke="{LINE}" stroke-width="16" stroke-linecap="round" fill="none"/>
  <path id="brCust" d="M1060 4900 L1380 4760" stroke="{LINE}" stroke-width="16" stroke-linecap="round" fill="none"/>
  <path id="brBots" d="M1060 4900 L1380 5040" stroke="{LINE}" stroke-width="16" stroke-linecap="round" fill="none"/>
  <g id="switch"><circle cx="1060" cy="4900" r="30" fill="{PANEL}" stroke="{MUT}" stroke-width="4"/><path id="switchArm" d="M1060 4900 L1110 4878" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/></g>
  <g>{"".join(f'<circle cx="{1400 + i * 26}" cy="4760" r="11" fill="#d8c9b4"/>' for i in range(3))}</g>
  {tx(1260, 4725, "CUSTOMERS", 32, MUT, "mono", "start")}
  <g id="botNode">{handset(1405, 5040, 30, 52, "#14513f", GRN)}{handset(1445, 5040, 30, 52, "#14513f", GRN)}</g>
  {tx(1240, 5112, "APATE BOTS", 32, GRN2, "mono", "start")}
  {pulses}
  <g id="divTag"><rect x="660" y="5140" width="560" height="104" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>
   {tx(684, 5186, "Hundreds of thousands diverted", 36, CREAM, weight=600)}
   {tx(684, 5228, "COMMBANK, JUNE 2025", 30, MUT, "mono")}</g>
 </g>
</g>'''

# ---------- SET F: conversation → bank → customer (3300, 4600 / 6420)
def bubble(id, x, y, w, h, fill, lines, color=CREAM, size=34, right=None):
    w = round(max(len(l) for l in lines) * size * 0.53 + 56)  # sized to the text, not a fixed width
    if right is not None:
        x = right - w
    t = "".join(tx(x + 26, y + 48 + i * 44, l, size, color) for i, l in enumerate(lines))
    return f'<g id="{id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{fill}"/>{t}</g>'
setF = f'''
<g id="setF">
 <rect x="2830" y="4150" width="820" height="910" rx="30" fill="{DARK}" stroke="{LINE}" stroke-width="3"/>
 <circle id="recDot" cx="2870" cy="4196" r="10" fill="{RED}"/>
 {tx(2892, 4206, "BOT CONVERSATION", 28, MUT, "mono")}
 <g id="recTag">{tx(3620, 4206, "● RECORDING", 28, RED2, "mono", "end")}</g>
 {bubble("b1", 2860, 4240, 560, 80, "#3a1a1c", ["Your account's been compromised."])}
 {bubble("b2", 3150, 4340, 470, 80, "#1d3a32", ["Oh no. What do I do, love?"], right=3620)}
 <g id="b3"><rect x="2860" y="4440" width="640" height="150" rx="22" fill="#3a1a1c"/>{tx(2886, 4488, "Pay the release fee here:", 34)}
  <g id="chipLink"><rect id="chipLinkBox" x="2886" y="4510" width="470" height="56" rx="12" fill="#22110f" stroke="#7a3a3a" stroke-width="3"/>{tx(2906, 4548, "secure-verify[.]help/█████", 28, "#ffb3a8", "mono")}</g></g>
 <g id="b4"><rect x="2860" y="4610" width="640" height="150" rx="22" fill="#3a1a1c"/>{tx(2886, 4658, "Then move your savings to:", 34)}
  <g id="chipAcct"><rect id="chipAcctBox" x="2886" y="4680" width="470" height="56" rx="12" fill="#22110f" stroke="#7a3a3a" stroke-width="3"/>{tx(2906, 4718, "BSB 06•-••• ACC ••••4471", 28, "#ffb3a8", "mono")}</g></g>
 <g id="flagLink"><rect x="3370" y="4510" width="250" height="56" rx="12" fill="{AMB}"/>{tx(3495, 4548, "FAKE LINK", 28, "#1a1206", "mono", "middle")}</g>
 <g id="flagAcct"><rect x="3370" y="4680" width="250" height="56" rx="12" fill="{AMB}"/>{tx(3495, 4718, "MONEY LANDS", 28, "#1a1206", "mono", "middle")}</g>
 <g id="wastePill"><rect x="2960" y="4795" width="560" height="72" rx="36" fill="#1d2f2a" stroke="{MUT}" stroke-width="3"/>{tx(3240, 4842, "TIME WASTED  2:12:00", 32, CREAM, "mono", "middle")}<path id="wasteStrike" d="M2975 4831 L3505 4831" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g>
 {tx(2860, 4850, "EVIDENCE", 32, AMB, "mono", id="evLabel")}
 <path id="wire" d="M3300 4880 L3300 5960" stroke="{GRN}" stroke-width="6" fill="none"/>
 <g id="travelL" data-layout-allow-overlap><rect x="3030" y="4880" width="250" height="50" rx="12" fill="#22110f" stroke="{AMB}" stroke-width="3"/>{tx(3155, 4914, "FAKE LINK", 27, AMB, "mono", "middle")}</g>
 <g id="travelA" data-layout-allow-overlap><rect x="3320" y="4880" width="250" height="50" rx="12" fill="#22110f" stroke="{AMB}" stroke-width="3"/>{tx(3445, 4914, "ACCOUNT", 27, AMB, "mono", "middle")}</g>
 <g id="systems"><rect id="sysBox" x="2980" y="5960" width="640" height="200" rx="24" fill="{PANEL}" stroke="{LINE}" stroke-width="4"/>
  <image href="assets/media/commbank-logo.svg" x="3010" y="5995" width="74" height="74"/>
  {tx(3104, 6048, "CommBank scam systems", 40, CREAM, weight=600)}</g>
 <g id="nrtTag">{tx(3104, 6094, "NEAR REAL TIME", 27, GRN2, "mono")}</g>
 <g id="patternTag">{tx(3104, 6136, "✓ NEW PATTERN ADDED", 27, GRN2, "mono")}</g>
 {tx(3300, 6222, "A CUSTOMER'S PHONE", 28, MUT, "mono", "middle", id="custLabel")}
 <g id="custPhone"><rect x="3110" y="6245" width="380" height="640" rx="44" fill="#0c1513" stroke="#4a6a60" stroke-width="5"/>
  <rect x="3134" y="6300" width="332" height="128" rx="20" fill="#1d2f2a"/>
  {tx(3152, 6344, "Account locked. Verify:", 27)}
  {tx(3152, 6390, "verify-acct[.]help", 27, "#ffb3a8", "mono")}</g>
 <g id="warnCard"><rect x="3134" y="6448" width="332" height="150" rx="20" fill="#3a2a10" stroke="{AMB}" stroke-width="4"/>
  {tx(3156, 6500, "⚠ Likely scam", 38, AMB, weight=700)}
  {tx(3156, 6546, "Don't tap this link.", 28, CREAM)}
  {tx(3156, 6582, "Reported scam site", 27, MUT)}</g>
 <g id="payRow" data-layout-allow-overlap><rect x="3134" y="6620" width="332" height="96" rx="18" fill="#1d2f2a"/>
  {tx(3156, 6662, "Payment to", 27, MUT)}{tx(3156, 6700, "••••4471", 32, CREAM, "mono")}</g>
 <g id="blockedStamp" data-layout-allow-overlap><g transform="rotate(-10 3300 6690)"><rect x="3150" y="6640" width="300" height="100" rx="12" fill="rgba(12,21,19,.85)" stroke="{RED}" stroke-width="7"/>
  {tx(3300, 6712, "BLOCKED", 62, RED2, "serif", "middle")}</g></g>
</g>'''

# ---------- SET G: meaning loop (1100, 6500)
setG = f'''
<g id="setG">
 <g id="answerPill"><rect x="910" y="6370" width="380" height="110" rx="55" fill="{PANEL}" stroke="{MUT}" stroke-width="4"/>{tx(1100, 6440, "ANSWER", 42, CREAM, "mono", "middle")}</g>
 <g id="loopNodes">
  <g id="nConv"><rect x="860" y="6110" width="480" height="116" rx="58" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>{tx(1100, 6183, "CONVERSATION", 42, CREAM, "mono", "middle")}</g>
  <g id="nLearn"><rect x="1100" y="6640" width="380" height="116" rx="58" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>{tx(1290, 6713, "LEARN", 42, CREAM, "mono", "middle")}</g>
  <g id="nAct"><rect x="700" y="6640" width="360" height="116" rx="58" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>{tx(880, 6713, "ACT", 42, CREAM, "mono", "middle")}</g>
 </g>
 <path id="arc1" d="M1300 6240 Q1440 6430 1320 6626" stroke="{GRN2}" stroke-width="7" fill="none" stroke-linecap="round"/>
 <path id="arc2" d="M1090 6698 L1070 6698" stroke="{GRN2}" stroke-width="7" fill="none" stroke-linecap="round"/>
 <path id="arc3" d="M860 6626 Q760 6430 900 6240" stroke="{GRN2}" stroke-width="7" fill="none" stroke-linecap="round"/>
</g>'''

# ---------- SET H: end card (5500, 800)
setH = f'''
<g id="setH">
 <text id="wordmark" x="5470" y="560" text-anchor="middle" class="serif" font-size="124" fill="{CREAM}">hourglass ai</text>
 <g id="prompt">{tx(5470, 720, "Would you keep a", 60, CREAM, "serif", "middle")}{tx(5470, 790, "scammer talking?", 60, CREAM, "serif", "middle")}
  {tx(5470, 852, "Tell us below.", 36, GRN2, "sans", "middle")}</g>
 <g id="credits">
  {tx(5470, 960, "Sources: Forbes Australia, 19 Oct 2026;", 27, MUT, "sans", "middle")}
  {tx(5470, 996, "CommBank Newsroom, 27 Jun 2025; InDaily, Feb 2026.", 27, MUT, "sans", "middle")}
  {tx(5470, 1032, "Photo: CommBank. Logos identify the companies;", 27, MUT, "sans", "middle")}
  {tx(5470, 1068, "Hourglass is not affiliated with CommBank or Apate.", 27, MUT, "sans", "middle")}
  {tx(5470, 1104, "Music: ‘Nightfall’ · Scott Buckley · CC-BY 4.0", 27, MUT, "sans", "middle")}
  {tx(5470, 1140, "Phone photo: Unsplash. Call, chat and screens are reconstructions.", 27, MUT, "sans", "middle")}
 </g>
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
</svg>'''

svg = allow_overlap(svg, ['travelL', 'travelA'], 'the two evidence chips travel down the wire together')
svg = allow_overlap(svg, ['payRow', 'blockedStamp'], 'BLOCKED is stamped over the payment it blocks')
svg = allow_overlap(svg, ['vcBack', 'evidenceStamp'], 'EVIDENCE is stamped over the opening call')
# ------------------------------------------------------------------ rails (source / illustration labels)
RAILS = [
    (0, T(21), "RECONSTRUCTED · RECORD CALL: FORBES AUSTRALIA, OCT 2026"),
    (T(21), T(45), "FORBES AUSTRALIA, OCT 2026"),
    (T(45), T(76), "NASC 2024 DATA, VIA COMMBANK, JUN 2025"),
    (T(76), T(107), "FORBES AUSTRALIA, OCT 2026"),
    (T(107), T(135), "FORBES AUSTRALIA, OCT 2026 · COMMBANK, JUN 2025"),
    (T(135), T(198), "FORBES AUSTRALIA, OCT 2026 · COMMBANK, JUN 2025"),
    (T(198), T(236), "HOURGLASS'S VIEW"),
]
rail_html = "\n".join(f'<div class="rail abs" id="rail-{i}">{html.escape(txt)}</div>' for i, (_, _, txt) in enumerate(RAILS))
rail_js = "\n".join(f"HG.reveal(tl,'#rail-{i}',{{at:{max(0.001, a) + 0.05:.3f},duration:.2}});tl.to('#rail-{i}',{{opacity:0,duration:.12}},{b - 0.14:.3f});" for i, (a, b, _) in enumerate(RAILS))

# ------------------------------------------------------------------ audio
f.events.sort(key=lambda e: e["visual_time_sec"])
vo = f.vo_node()
# One continuous bed at a constant level (owner review 16 Nov: the music came in and cut out).
music = f.music_node("nightfall-even", DUR, MUSIC_GAIN, segments=[(0, DUR, 0.3, 2.4, MUSIC_GAIN)], track_offset=100.0)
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
SETS = {"#setA": [[0, T(21)], [T(198), T(217)]], "#setB": [[T(21), T(45)]], "#setC": [[T(45), T(76)]], "#setD": [[T(76), T(107)]],
        "#setE": [[T(107), T(135)]], "#setF": [[T(135), T(198)]], "#setG": [[T(217), T(236)]], "#setH": [[T(236), DUR]]}
sets_js = "const SETS=" + json.dumps({k: [[round(a, 3), round(b, 3)] for a, b in v] for k, v in SETS.items()}) + ";"

ATM_BACK, ATM_FRONT, ATM_CSS, ATM_JS = atmosphere(DUR, seed=23)
JS = f"""
const tl=gsap.timeline({{paused:true}});
const F=(t,from,to,at,dur,ease='power2.inOut')=>tl.fromTo(t,from,{{...to,duration:dur,ease,immediateRender:false}},at);
{chr(10).join(cam_js)}
const hms=v=>Math.floor(v/3600)+':'+String(Math.floor(v%3600/60)).padStart(2,'0')+':'+String(Math.floor(v%60)).padStart(2,'0');
const ms=v=>String(Math.floor(v/60)).padStart(2,'0')+':'+String(Math.floor(v%60)).padStart(2,'0');
gsap.set(['#vcBack','#evidenceStamp','#heroHandset','#ring0','#ring1','#ring2','#ring3','#ring4','#ring5','#ring6','#sydneyTag','#cbaGroup','#apScrimCba','#aiGlitchR','#aiGlitchC','#phoneGrid','#travelL','#travelA','#loopNodes','#arc1','#arc2','#arc3'],{{opacity:0}});
gsap.set(['#barsS rect'],{{scaleY:.3,transformOrigin:'50% 50%'}});
gsap.set('#ctlBar',{{attr:{{width:300}}}});gsap.set('#scamRing',{{opacity:.2}});gsap.set(['#nConv','#nLearn','#nAct'],{{opacity:0}});
{sets_js}
Object.entries(SETS).forEach(([id,wins])=>{{gsap.set(id,{{opacity:id==='#setA'?1:0}});wins.forEach(([a,b])=>{{tl.set(id,{{opacity:1}},a);if(b<{DUR})tl.set(id,{{opacity:0}},b);}});}});
// ---- S1/S2 the live call
HG.counter(tl,'#callTimer',{{at:0,duration:{T(10):.2f},from:7916,to:7920,format:v=>hms(Math.floor(v))}});
for(let k=0;k<7;k++){{const a=.1+k*.85;F('#barsS rect',{{scaleY:.3}},{{scaleY:1,stagger:{{each:.025,from:'center'}}}},a,.2,'power1.out');F('#barsS rect',{{scaleY:1}},{{scaleY:.3}},a+.35,.25,'power1.in');}}
F('#liveDot',{{opacity:1}},{{opacity:.25}},.5,.5,'none');F('#liveDot',{{opacity:.25}},{{opacity:1}},1.0,.5,'none');F('#liveDot',{{opacity:1}},{{opacity:.25}},1.5,.5,'none');
F('#victimCard',{{scaleX:1,svgOrigin:'1320 770'}},{{scaleX:0}},{ev['ev-hook-ai'] - 0.16:.3f},.16,'power2.in');
tl.set('#vcFront',{{opacity:0}},{W('ev-hook-ai')});tl.set('#vcBack',{{opacity:1}},{W('ev-hook-ai')});
F('#victimCard',{{scaleX:0,svgOrigin:'1320 770'}},{{scaleX:1}},{W('ev-hook-ai')},.22,'power2.out');
// ---- S3/S4 the fleet
HG.reveal(tl,'#apateLogo',{{at:{ev['ev-fleet'] + 0.02:.3f},duration:.35,from:{{y:10}},to:{{y:0}}}});
HG.reveal(tl,'#heroHandset',{{at:{ev['ev-fleet'] + 0.05:.3f},duration:.3,from:{{scale:.6,transformOrigin:'50% 50%'}},to:{{scale:1}}}});
for(let k=0;k<7;k++)F('#ring'+k,{{opacity:0}},{{opacity:1}},{W('ev-fleet-scale')}+k*.2,.35,'power1.out');
HG.reveal(tl,'#fleetPlate',{{at:{ev['ev-fleet-scale'] + 0.5:.3f},duration:.35,from:{{y:16}},to:{{y:0}}}});
HG.reveal(tl,'#sydneyTag',{{at:{W('ev-apate-sydney')},duration:.3}});
F('#apScrimCba',{{opacity:0}},{{opacity:1}},{ev['ev-first-customer'] - 0.3:.3f},.4,'power1.out');
HG.reveal(tl,'#cbaGroup',{{at:{ev['ev-first-customer'] - 0.15:.3f},duration:.25}});
HG.reveal(tl,'#firstCust',{{at:{W('ev-first-customer')},duration:.3}});
HG.stamp(tl,'#cbaMark',{{at:{W('ev-cba-mark')},duration:.25}});
HG.reveal(tl,'#cbaName',{{at:{W('ev-cba-name')},duration:.3,from:{{x:-12}},to:{{x:0}}}});
// ---- S5/S6 stakes and the question
F('#scamRing',{{opacity:.2,scale:.9,transformOrigin:'50% 50%'}},{{opacity:1,scale:1.05}},{ev['ev-stakes'] + 0.3:.3f},.6,'power1.inOut');
F('#scamRing',{{opacity:1,scale:1.05,transformOrigin:'50% 50%'}},{{opacity:.35,scale:.95}},{ev['ev-stakes'] + 0.9:.3f},.6,'power1.inOut');
HG.reveal(tl,'#lossPlate',{{at:{T(49):.3f},duration:.35,from:{{y:14}},to:{{y:0}}}});
HG.reveal(tl,'#aiPlate',{{at:{W('ev-ai-tactics')},duration:.2}});
tl.set(['#aiGlitchR','#aiGlitchC'],{{opacity:.55}},{W('ev-ai-tactics')});
[[6,-3],[-5,2],[3,4],[-2,-2],[0,0]].forEach(([dx,dy],k)=>{{tl.set('#aiGlitchR',{{x:dx,y:dy}},{ev['ev-ai-tactics']:.3f}+k*.07);tl.set('#aiGlitchC',{{x:-dx,y:-dy}},{ev['ev-ai-tactics']:.3f}+k*.07);}});
tl.set(['#aiGlitchR','#aiGlitchC'],{{opacity:0}},{ev['ev-ai-tactics'] + 0.4:.3f});
HG.reveal(tl,'#callCtl',{{at:{ev['ev-question'] + 1.05:.3f},duration:.3,from:{{y:20}},to:{{y:0}}}});
HG.counter(tl,'#ctlTimer',{{at:{ev['ev-question'] + 0.1:.3f},duration:{T(76) - ev['ev-question'] - 0.4:.2f},from:2832,to:2849,format:v=>hms(Math.floor(v))}});
F('#ctlBar',{{attr:{{width:300}}}},{{attr:{{width:760}}}},{W('ev-hangup-away')},{T(75) - ev['ev-hangup-away'] + 0.6:.2f},'power1.inOut');
F('#hangup',{{x:0,opacity:1}},{{x:160,opacity:0}},{W('ev-hangup-away')},.5,'power2.in');
F('#hangLabel',{{opacity:1}},{{opacity:.25}},{W('ev-hangup-away')},.4,'none');
HG.reveal(tl,'#stillTalking',{{at:{ev['ev-hangup-away'] + 0.4:.3f},duration:.3}});
// ---- S7/S8 Kaafar and the picnic
HG.reveal(tl,'#kaafarPhoto',{{at:{ev['ev-kaafar'] + 0.02:.3f},duration:.4}});
HG.reveal(tl,'#picnicLabel',{{at:{W('ev-picnic')},duration:.3}});
HG.reveal(tl,'#nameStrip',{{at:{W('ev-kaafar-name')},duration:.35,from:{{y:12}},to:{{y:0}}}});
for(let n=0;n<3;n++){{F('#picDot',{{opacity:1}},{{opacity:.2}},{T(86):.3f}+n*.4,.2,'none');F('#picDot',{{opacity:.2}},{{opacity:1}},{T(86) + 0.2:.3f}+n*.4,.2,'none');}}
F('#picDot',{{fill:'{AMB}'}},{{fill:'{GRN}'}},{W('ev-picnic-answer')},.15,'none');
HG.counter(tl,'#picnicTimer',{{at:{W('ev-picnic-answer')},duration:{ev['ev-picnic-44'] - ev['ev-picnic-answer']:.2f},from:0,to:2640,format:v=>ms(Math.round(v))}});
tl.set('#phoneGrid',{{opacity:1}},{W('ev-scale-grid')});
const gpIds=[];for(let y=0;y<3;y++)for(let x=0;x<9;x++)gpIds.push(['#gp'+y+'_'+x,Math.abs(x-4)+y]);
gpIds.forEach(([id,d])=>F(id,{{opacity:0,y:-30}},{{opacity:1,y:0}},{W('ev-scale-grid')}+d*.07,.3,'power2.out'));
// ---- S9/S10 personas and the junction
[0,1,2].forEach(k=>HG.reveal(tl,'#pcard'+k,{{at:{ev['ev-personas'] + 0.05:.3f}+k*.18,duration:.35,from:{{y:30}},to:{{y:0}}}}));
[0,1,2].forEach(k=>{{HG.reveal(tl,'#pnum'+k,{{at:{W('ev-persona-number')}+k*.06,duration:.2}});HG.reveal(tl,'#ppers'+k,{{at:{W('ev-persona-personality')}+k*.06,duration:.2}});HG.stamp(tl,'#pslang'+k,{{at:{W('ev-persona-slang')}+k*.08,duration:.2}});}});
const P=(id,at,toBots,spd=.7)=>{{const end=toBots?[1380,5040]:[1380,4760];tl.set(id,{{opacity:1,x:700,y:4740}},at);F(id,{{x:700,y:4740}},{{x:1060,y:4900}},at,spd,'none');F(id,{{x:1060,y:4900}},{{x:end[0],y:end[1]}},at+spd,spd,'none');tl.set(id,{{opacity:0}},at+2*spd+.02);}};
gsap.set(['#pl0','#pl1','#pl2','#pl3','#pl4','#pl5','#pl6','#pl7','#pl8','#pl9'],{{opacity:0}});
HG.reveal(tl,'#junction',{{at:{ev['ev-junction'] + 1.05:.3f},duration:.3}});
P('#pl0',{ev['ev-junction'] + 1.2:.3f},false);P('#pl1',{ev['ev-junction'] + 1.4:.3f},false);P('#pl2',{ev['ev-junction'] + 2.2:.3f},false);
F('#switchArm',{{rotation:0,svgOrigin:'1060 4900'}},{{rotation:46,svgOrigin:'1060 4900'}},{ev['ev-divert'] - 0.05:.3f},.22,'back.out(2)');
F('#brCust',{{stroke:'{LINE}'}},{{stroke:'#1a2723'}},{W('ev-divert')},.2,'none');F('#brBots',{{stroke:'{LINE}'}},{{stroke:'#3f6b5f'}},{W('ev-divert')},.2,'none');
P('#pl3',{ev['ev-divert'] + 0.1:.3f},true);P('#pl4',{ev['ev-divert'] + 0.7:.3f},true);
P('#pl5',{W('ev-build')},true,.5);P('#pl6',{ev['ev-build'] + 0.45:.3f},true,.42);P('#pl7',{ev['ev-build'] + 0.85:.3f},true,.36);P('#pl8',{ev['ev-build'] + 1.2:.3f},true,.3);P('#pl9',{ev['ev-build'] + 1.5:.3f},true,.26);
F('#brBots',{{stroke:'#3f6b5f'}},{{stroke:'{GRN}'}},{W('ev-build')},1.8,'power1.in');
HG.reveal(tl,'#divTag',{{at:{W('ev-diverted-tag')},duration:.35,from:{{y:14}},to:{{y:0}}}});
// ---- S11 inside the conversation
HG.reveal(tl,'#wastePill',{{at:{T(139):.3f},duration:.3,from:{{y:12}},to:{{y:0}}}});
HG.drawLine(tl,'#wasteStrike',{{at:{T(142):.3f},duration:.3}});
F('#wastePill',{{opacity:1}},{{opacity:.35}},{T(143):.3f},.3,'none');
tl.to('#wastePill',{{opacity:0,duration:.25}},{T(156) - 0.1:.3f});
HG.reveal(tl,'#b3',{{at:{W('ev-scam-message')},duration:.3,from:{{y:14}},to:{{y:0}}}});
HG.reveal(tl,'#b4',{{at:{W('ev-account-message')},duration:.3,from:{{y:14}},to:{{y:0}}}});
for(let n=0;n<4;n++){{F('#recDot',{{opacity:1}},{{opacity:.2}},{W('ev-recording')}+n*.5,.25,'none');F('#recDot',{{opacity:.2}},{{opacity:1}},{ev['ev-recording'] + 0.25:.3f}+n*.5,.25,'none');}}
HG.stamp(tl,'#recTag',{{at:{W('ev-recording')},duration:.2}});
F('#chipLinkBox',{{stroke:'#7a3a3a'}},{{stroke:'{AMB}'}},{W('ev-link-flag')},.2,'none');HG.stamp(tl,'#flagLink',{{at:{W('ev-link-flag')},duration:.2}});
F('#chipAcctBox',{{stroke:'#7a3a3a'}},{{stroke:'{AMB}'}},{W('ev-account-flag')},.2,'none');HG.stamp(tl,'#flagAcct',{{at:{W('ev-account-flag')},duration:.2}});
HG.reveal(tl,'#evLabel',{{at:{ev['ev-account-flag'] + 0.5:.3f},duration:.3}});
// ---- S12 down the wire into the bank and out to a customer
HG.drawLine(tl,'#wire',{{at:{W('ev-intel-wire')},duration:1.6}});
tl.to(['#b1','#b2','#b3','#b4','#flagLink','#flagAcct','#recTag','#evLabel'],{{opacity:0,duration:.3}},{ev['ev-intel-wire'] + 0.1:.3f});
HG.reveal(tl,'#systems',{{at:{ev['ev-intel-wire'] + 1.5:.3f},duration:.3}});
HG.reveal(tl,'#custPhone',{{at:{ev['ev-intel-wire'] + 1.6:.3f},duration:.3}});
HG.reveal(tl,'#payRow',{{at:{ev['ev-intel-wire'] + 1.6:.3f},duration:.3}});
tl.set(['#travelL','#travelA'],{{opacity:1}},{W('ev-intel-wire')});
F(['#travelL','#travelA'],{{y:0}},{{y:1020}},{ev['ev-intel-wire'] + 0.1:.3f},1.55,'power2.inOut');
F(['#travelL','#travelA'],{{opacity:1,scale:1,transformOrigin:'50% 100%'}},{{opacity:0,scale:.55}},{ev['ev-systems'] - 0.05:.3f},.3,'power2.in');
F('#sysBox',{{scale:1,transformOrigin:'50% 50%'}},{{scale:1.03}},{W('ev-systems')},.15,'power1.out');F('#sysBox',{{scale:1.03,transformOrigin:'50% 50%'}},{{scale:1}},{ev['ev-systems'] + 0.15:.3f},.25,'power1.inOut');
F('#sysBox',{{stroke:'{LINE}',fill:'{PANEL}'}},{{stroke:'{GRN}',fill:'#0d3a2e'}},{W('ev-systems')},.35,'power1.out');
HG.reveal(tl,'#nrtTag',{{at:{W('ev-near-real-time')},duration:.3}});
HG.stamp(tl,'#patternTag',{{at:{W('ev-tactics-change')},duration:.2}});
HG.reveal(tl,'#custLabel',{{at:{ev['ev-tactics-change'] + 0.3:.3f},duration:.3}});
HG.reveal(tl,'#warnCard',{{at:{W('ev-customer-warning')},duration:.35,from:{{y:40}},to:{{y:0}}}});
HG.stamp(tl,'#blockedStamp',{{at:{W('ev-blocked')},duration:.2}});
// ---- S13 back on the call
tl.set('#callTimer',{{opacity:1}},{W('ev-callback')});
for(let k=0;k<4;k++){{const a={ev['ev-callback'] + 0.1:.3f}+k*.9;F('#barsS rect',{{scaleY:.3}},{{scaleY:1,stagger:{{each:.025,from:'center'}}}},a,.2,'power1.out');F('#barsS rect',{{scaleY:1}},{{scaleY:.3}},a+.35,.25,'power1.in');}}
HG.stamp(tl,'#evidenceStamp',{{at:{W('ev-evidence-stamp')},duration:.25}});
// ---- S14 the loop
HG.reveal(tl,'#answerPill',{{at:{W('ev-answer')},duration:.3}});
F('#answerPill',{{opacity:1}},{{opacity:0}},{T(227):.3f},.3,'power1.in');
tl.set('#loopNodes',{{opacity:1}},{T(227):.3f});
F('#nConv',{{opacity:0}},{{opacity:1}},{T(227):.3f},.3,'power1.out');
F('#nLearn',{{opacity:0}},{{opacity:1}},{W('ev-learns')},.3,'power1.out');
F('#nAct',{{opacity:0}},{{opacity:1}},{W('ev-acts')},.3,'power1.out');
HG.drawLine(tl,'#arc1',{{at:{W('ev-learns')},duration:.5}});
HG.drawLine(tl,'#arc2',{{at:{ev['ev-acts'] - 0.2:.3f},duration:.2}});
HG.drawLine(tl,'#arc3',{{at:{ev['ev-acts'] + 0.1:.3f},duration:.5}});
// ---- S15 end card
HG.reveal(tl,'#wordmark',{{at:{ev['ev-endcard'] + 0.1:.3f},duration:.5}});
HG.reveal(tl,'#prompt',{{at:{ev['ev-endcard'] + 0.5:.3f},duration:.5,from:{{y:12}},to:{{y:0}}}});
HG.reveal(tl,'#credits',{{at:{ev['ev-endcard'] + 1.2:.3f},duration:.4}});
// ---- rails and word captions
{rail_js}
{ATM_JS}
{f.caption_js()}
tl.set({{}},{{}},{DUR});
window.__timelines=window.__timelines||{{}};window.__timelines.film=tl;
"""

extra_css = ATM_CSS + ".rail{left:86px;top:1350px;font:22px/1.3 Plex,monospace;color:#9fb3a6;letter-spacing:.3px;width:840px;opacity:0}"
out = HEAD.format(title="CommBank scam bots · revision 2", bg=BG, ww=6600, wh=7400, extra_css=extra_css)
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
f.write_records(DUR, records.shots_json(P), "Narration placed whole; music drops out for the kicker.")
MEDIA = [
    {"id": "IM1", "type": "photo", "file": "assets/media/kaafar-commbank-press.jpg", "source": "CommBank Newsroom, 27 Jun 2025, downloadable press photo (Dali Kaafar with James Roberts), cropped to Kaafar and resized", "usage_basis": "Provided by CommBank for media use with that announcement; credited 'Photo: CommBank'", "credit": "Photo: CommBank"},
    {"id": "IM2", "type": "photo", "file": "assets/media/phone-call-unsplash.jpg", "source": "Unsplash photo uxtt10wTK2U by Vitaly Gariev, resized", "usage_basis": "Unsplash License: free commercial use, no attribution required"},
    {"id": "LG1", "type": "logo", "file": "assets/media/apate-logo.svg", "source": "apate.ai official SVG logo", "usage_basis": "Editorial identification of the company discussed; not affiliated"},
    {"id": "LG2", "type": "logo", "file": "assets/media/commbank-logo.svg", "source": "commbank.com.au official SVG mark", "usage_basis": "Editorial identification of the company discussed; not affiliated"},
]
f.write_ledger({"source": "Scott Buckley, 'Nightfall', www.scottbuckley.com.au/library/nightfall/; level-evened derivative made locally with ffmpeg dynaudnorm (f=500, g=15, p=0.9, m=6) plus a smooth 16 s ease of about 4.7 dB into the track's climax (track 160-176 s) so one continuous bed sits evenly under the voice (CC-BY 4.0 permits adaptation; credited)", "credit": P.MUSIC["credit_required"]},
               "Code-drawn call, fleet, junction, conversation, bank systems, customer phone, loop and end card (HTML/SVG/GSAP).",
               media=MEDIA, policy="Code illustration plus the listed press photo, stock photo and two logos (editorial identification).")
print(json.dumps({"duration": DUR, "speech_end": round(t_speech_end, 2), "events": len(f.events), "captions": len(f.caps)}))
