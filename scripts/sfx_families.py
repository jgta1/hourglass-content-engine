"""Deterministic micro-Foley building blocks, Python standard library only. No default story cue list."""
import math
import random
import struct
import wave
from pathlib import Path

SR = 48000
OUT = None  # outputs are selected by the validated cue sheet


def n(sec):
    return int(round(sec * SR))


def biquad(x, kind, f, q=0.707, gain_db=0.0):
    """RBJ cookbook biquad."""
    w = 2 * math.pi * f / SR
    cw, sw = math.cos(w), math.sin(w)
    a = sw / (2 * q)
    if kind == 'lp':
        b0, b1, b2 = (1 - cw) / 2, 1 - cw, (1 - cw) / 2
        a0, a1, a2 = 1 + a, -2 * cw, 1 - a
    elif kind == 'hp':
        b0, b1, b2 = (1 + cw) / 2, -(1 + cw), (1 + cw) / 2
        a0, a1, a2 = 1 + a, -2 * cw, 1 - a
    elif kind == 'bp':
        b0, b1, b2 = a, 0, -a
        a0, a1, a2 = 1 + a, -2 * cw, 1 - a
    else:
        raise ValueError(kind)
    b0, b1, b2, a1, a2 = b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0
    y = [0.0] * len(x)
    x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(x):
        o = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, o
        y[i] = o
    return y


def noise(length, seed):
    r = random.Random(seed)
    return [r.uniform(-1, 1) for _ in range(length)]


def env_ad(length, attack, decay_tau):
    a = max(1, n(attack))
    return [(i / a) if i < a else math.exp(-(i - a) / (decay_tau * SR)) for i in range(length)]


def env_hold(length, attack, release):
    a, r = max(1, n(attack)), max(1, n(release))
    return [min(1.0, i / a, (length - i) / r) for i in range(length)]


def mul(x, e):
    return [a * b for a, b in zip(x, e)]


def mix(*parts):
    L = max(len(p) for p in parts)
    out = [0.0] * L
    for p in parts:
        for i, v in enumerate(p):
            out[i] += v
    return out


def pad(x, offset):
    return [0.0] * n(offset) + x


def sine_sweep(length, f0, f1, tau):
    out, ph = [], 0.0
    for i in range(length):
        t = i / SR
        f = f1 + (f0 - f1) * math.exp(-t / tau)
        ph += 2 * math.pi * f / SR
        out.append(math.sin(ph))
    return out


def norm(x, peak_db):
    p = max(1e-9, max(abs(v) for v in x))
    g = 10 ** (peak_db / 20) / p
    return [v * g for v in x]


def tail(x, sec=0.03):
    """Short fade so no sound ends on a click."""
    k = n(sec)
    for i in range(min(k, len(x))):
        x[-1 - i] *= i / k
    return x


def write(name, x, peak_db):
    x = tail(norm(x, peak_db))
    OUT.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT / name), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, v)) * 32767)) for v in x))
    return {'file': f'assets/audio/sfx/{name}', 'duration': round(len(x) / SR, 3), 'peak_dbfs': peak_db}


# ---------- families ----------

def paper_peel(seed, dur=0.62):
    """Card peeled away: rising friction body with sparse fibre crackle, ending in a small release tick."""
    L = n(dur)
    body = biquad(biquad(noise(L, seed), 'bp', 2600, 0.9), 'hp', 900)
    swell = [min(1, (i / L) * 1.6) * (1 - (i / L) ** 6) for i in range(L)]
    r = random.Random(seed + 1)
    crack = [0.0] * L
    for _ in range(26):
        p = r.randrange(n(0.08), L - 200)
        for k in range(60):
            crack[p + k] += r.uniform(-1, 1) * math.exp(-k / 9)
    crack = biquad(crack, 'hp', 2500)
    rel = pad(mul(sine_sweep(n(0.04), 2100, 1700, 0.02), env_ad(n(0.04), 0.001, 0.008)), dur - 0.05)
    return mix(mul(body, swell), [v * 0.5 for v in crack], [v * 0.35 for v in rel])


def paper_slide(seed, dur=0.38, settle=True):
    """Sheet sliding across a desk, optional soft settle at the end."""
    L = n(dur)
    body = biquad(biquad(noise(L, seed), 'bp', 1500, 0.7), 'lp', 5200)
    e = [math.sin(math.pi * min(1, i / L)) ** 1.5 for i in range(L)]
    parts = [mul(body, e)]
    if settle:
        thump = mul(biquad(noise(n(0.09), seed + 5), 'lp', 420), env_ad(n(0.09), 0.002, 0.02))
        parts.append(pad([v * 1.4 for v in thump], dur - 0.06))
    return mix(*parts)


def paper_settle(seed, weight=1.0):
    """Heavier sheet laid flat: low air thump plus a short rustle."""
    thump = mul(biquad(noise(n(0.16), seed), 'lp', 260), env_ad(n(0.16), 0.003, 0.035))
    rustle = mul(biquad(noise(n(0.12), seed + 2), 'bp', 2400, 0.8), env_ad(n(0.12), 0.004, 0.03))
    return mix([v * 1.6 * weight for v in thump], [v * 0.5 for v in rustle])


def rubber_stamp(seed, weight=1.0):
    """Rubber stamp on paper: dull body knock, pad squash and a dry paper snap."""
    L = n(0.32)
    body = mul(sine_sweep(L, 150 * weight ** -0.3, 72, 0.03), env_ad(L, 0.002, 0.045 * weight))
    knock = mul(biquad(noise(L, seed), 'bp', 700, 1.2), env_ad(L, 0.001, 0.018))
    snap = mul(biquad(noise(n(0.05), seed + 3), 'hp', 3000), env_ad(n(0.05), 0.0005, 0.006))
    return mix([v * 1.0 * weight for v in body], [v * 0.7 for v in knock], [v * 0.35 for v in snap])


def graphite(seed, dur, strokes=1):
    """Dry graphite line: grainy band-limited friction with stroke pressure jitter, ends with the line."""
    L = n(dur)
    grain = biquad(biquad(noise(L, seed), 'bp', 3800, 1.1), 'hp', 1800)
    r = random.Random(seed + 9)
    jitter, v = [], 0.6
    for i in range(L):
        if i % 240 == 0:
            v = 0.45 + 0.55 * r.random()
        jitter.append(v)
    jitter = biquad(jitter, 'lp', 40)
    seg = L / strokes
    shape = [math.sin(math.pi * ((i % seg) / seg)) ** 0.6 for i in range(L)]
    return mul(mul(grain, jitter), shape)


def pen_ticks(seed, count, spacing):
    """Dashed outline: short pen contacts, slightly varied."""
    r = random.Random(seed)
    out = []
    for k in range(count):
        tick = mul(biquad(noise(n(0.035), seed + k), 'bp', 3200 + r.uniform(-400, 400), 1.4), env_ad(n(0.035), 0.0008, 0.008))
        out = mix(out, pad([v * r.uniform(0.7, 1.0) for v in tick], k * spacing))
    return out


def ui_arrive(seed):
    """Chat reply arriving: rounded, soft, low-mid contact (no chime)."""
    L = n(0.14)
    tone = mul(sine_sweep(L, 640, 430, 0.03), env_ad(L, 0.004, 0.03))
    air = mul(biquad(noise(L, seed), 'lp', 1800), env_ad(L, 0.002, 0.012))
    return mix(tone, [v * 0.25 for v in air])


def ui_latch(seed):
    """Bubble seated back into its slot: small contact then a body click 40 ms later."""
    a = mul(biquad(noise(n(0.03), seed), 'bp', 2200, 1.6), env_ad(n(0.03), 0.0005, 0.006))
    b = mul(sine_sweep(n(0.09), 380, 260, 0.02), env_ad(n(0.09), 0.001, 0.018))
    c = mul(biquad(noise(n(0.05), seed + 1), 'bp', 1200, 1.2), env_ad(n(0.05), 0.0005, 0.01))
    return mix([v * 0.6 for v in a], pad(b, 0.04), pad([v * 0.7 for v in c], 0.04))


def highlighter(seed, dur=0.26):
    """Felt-tip swipe: soft, slightly wet broadband friction."""
    L = n(dur)
    body = biquad(biquad(noise(L, seed), 'bp', 2300, 0.6), 'lp', 7000)
    return mul(body, [math.sin(math.pi * i / L) ** 0.8 for i in range(L)])


def wood_tick(seed):
    L = n(0.06)
    return mix(mul(biquad(noise(L, seed), 'bp', 2600, 2.5), env_ad(L, 0.0005, 0.007)),
               [v * 0.5 for v in mul(sine_sweep(L, 900, 700, 0.01), env_ad(L, 0.0005, 0.01))])


def counter(seed, dur=0.9):
    """Figure counting up: quiet accelerating detents, then one soft settle."""
    r = random.Random(seed)
    out, t, gap = [], 0.0, 0.11
    while t < dur - 0.12:
        tick = mul(biquad(noise(n(0.012), seed + int(t * 1000)), 'bp', 4200, 2.0), env_ad(n(0.012), 0.0003, 0.003))
        out = mix(out, pad([v * (0.35 + 0.25 * t / dur) for v in tick], t))
        t += gap
        gap = max(0.028, gap * 0.82)
    settle = mix(mul(sine_sweep(n(0.12), 300, 210, 0.03), env_ad(n(0.12), 0.002, 0.03)),
                 [v * 0.4 for v in mul(biquad(noise(n(0.06), seed + 7), 'bp', 1600, 1.0), env_ad(n(0.06), 0.001, 0.01))])
    return mix(out, pad(settle, dur - 0.1))




# ---------- dramatic families (journalism films; restrained, never trailer-loud) ----------

def impact(seed, dur=1.6):
    """Sub-bass hit for a story turn: a soft transient, then a falling low body that decays."""
    L = n(dur)
    body = mul(sine_sweep(L, 92, 38, 0.18), env_ad(L, 0.004, 0.42))
    sub = mul(sine_sweep(L, 46, 31, 0.3), env_ad(L, 0.01, 0.6))
    thump = mul(biquad(noise(n(0.09), seed), 'lp', 260), env_ad(n(0.09), 0.001, 0.025))
    air = mul(biquad(biquad(noise(L, seed + 3), 'bp', 900, 0.5), 'lp', 2400), env_ad(L, 0.002, 0.08))
    return mix(body, [v * 0.6 for v in sub], [v * 0.9 for v in thump], [v * 0.08 for v in air])


def riser(seed, dur=2.0):
    """Tension build into a turn: filtered noise and a low tone rising, swelling to the very end."""
    L = n(dur)
    src = noise(L, seed)
    out, chunk = [], n(0.05)
    for k in range(0, L, chunk):
        frac = k / L
        f = 300 * (12 ** frac)  # 300 Hz -> ~3.6 kHz
        out += biquad(src[k:k + chunk], 'bp', f, 0.9)
    tone = [math.sin(2 * math.pi * (110 + 220 * (i / L)) * i / SR) for i in range(L)]
    swell = [(i / L) ** 2.2 for i in range(L)]
    return mul(mix(out[:L], [v * 0.35 for v in tone]), swell)


def pulse(seed, dur=2.4, spacing=0.8):
    """Low heartbeat-like pulses under a tense opening; spacing in seconds."""
    out, t, k = [], 0.0, 0
    while t < dur - 0.2:
        beat = mix(mul(sine_sweep(n(0.32), 70, 44, 0.06), env_ad(n(0.32), 0.006, 0.09)),
                   pad([v * 0.6 for v in mul(sine_sweep(n(0.26), 62, 40, 0.05), env_ad(n(0.26), 0.006, 0.07))], 0.16))
        out = mix(out, pad([v * (0.85 + 0.15 * random.Random(seed + k).random()) for v in beat], t))
        t += spacing
        k += 1
    return out


# ---------- subtle animation micro-sounds (owner direction, Nov 2026: quiet, material, intentional) ----------

def air_pass(seed, dur=0.45):
    """An object travelling past: a soft, low band of air that swells and passes (not a social whoosh)."""
    L = n(dur)
    body = biquad(biquad(noise(L, seed), 'bp', 700, 0.7), 'lp', 2200)
    env = [math.sin(math.pi * i / L) ** 1.6 for i in range(L)]
    return mul(body, env)


def soft_pop(seed):
    """A card or label arriving: a rounded, low tap with a little body (no chime)."""
    L = n(0.12)
    tone = mul(sine_sweep(L, 520, 300, 0.02), env_ad(L, 0.002, 0.025))
    tap = mul(biquad(noise(n(0.02), seed), 'bp', 1800, 1.4), env_ad(n(0.02), 0.0005, 0.004))
    return mix(tone, [v * 0.4 for v in tap])


def tick_run(seed, dur=1.0, count=6):
    """A sequence of items landing in order: evenly spaced soft taps, slightly descending."""
    out = []
    gap = dur / max(1, count)
    for k in range(count):
        L = n(0.05)
        t = mul(sine_sweep(L, 900 - k * 40, 650 - k * 30, 0.01), env_ad(L, 0.0008, 0.012))
        out = mix(out, pad([v * (0.9 - 0.05 * k) for v in t], k * gap))
    return out
