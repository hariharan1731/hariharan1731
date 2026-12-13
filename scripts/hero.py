"""Hero banner for the hariharan1731 GitHub profile (published: Concept C "Future Architect", isometric HB).

Usage: python3 scripts/hero.py assets profile   # writes assets/hero-*.svg
       python3 scripts/hero.py <dir>            # all three original concepts, for comparison


Rules that keep them working on GitHub (SVG served as <img> through camo):
- No scripts, no external fonts or images. CSS keyframes only (no SMIL), so
  `prefers-reduced-motion` can stop everything.
- Every element is fully visible at t=0: reveals are light sweeps and
  re-assembling strokes, never fade-from-nothing. A paused or unsupported
  animation still shows the finished composition.
- Each file also has a `-static` twin with no animation CSS at all.
"""
import math, random, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)

SANS = "'SF Pro Display','Inter Display','Inter','Segoe UI','Helvetica Neue',Arial,sans-serif"
SERIF = "'New York','Iowan Old Style','Charter','Georgia','Times New Roman',serif"
MONO = "'SF Mono','JetBrains Mono','Cascadia Code',Menlo,Consolas,'DejaVu Sans Mono',monospace"

NAME = "HARIHARAN B"
TAG = "Engineering the Next Generation of Intelligent Systems."
TAG2 = ("Engineering the Next Generation", "of Intelligent Systems.")
SUP = "CSE Undergraduate · Backend Engineering · iOS Development · AI"
SUP2 = ("CSE Undergraduate · Backend Engineering", "iOS Development · AI")
ROLE = "SOFTWARE DEVELOPER INTERN"
ORG = "Centre for Digital Infrastructure"
INST = "NIT Tiruchirappalli"
WHEN = "WINTER 2026 · 4–31 DEC"   # date-scoped, so it stays true after the internship ends

THEMES = {
    "dark": dict(bg0="#03040A", bg1="#0A0E1E", ink="#F4F7FC", sub="#BAC3D2", mute="#8F9AAC",
                 blue="#4C8DFF", violet="#9B6BFF", cyan="#2FD8F0", wire="#9FB8FF",
                 star="#D6E6FF", glow=1.0, face="#0D1430", face2="#060914", sheen="#FFFFFF"),
    "light": dict(bg0="#F8F9FD", bg1="#ECEFF8", ink="#0A0E18", sub="#2E3747", mute="#4F5A6B",
                  blue="#2457E6", violet="#6D35E0", cyan="#0A7490", wire="#4A5FB0",
                  star="#4B5E8C", glow=0.45, face="#FFFFFF", face2="#E3E8F5", sheen="#FFFFFF"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


class SVG:
    def __init__(self, w, h, t, title, desc, animated):
        self.w, self.h, self.t, self.animated = w, h, t, animated
        self.defs, self.body, self.css = [], [], []
        self.title, self.desc = title, desc
        self._id = 0

    def uid(self, p):
        self._id += 1
        return f"{p}{self._id}"

    def anim(self, rule):
        if self.animated:
            self.css.append(rule)

    def render(self):
        css = ""
        if self.css:
            css = ("<style>" + "".join(self.css) +
                   "@media (prefers-reduced-motion: reduce){*{animation:none!important}}</style>")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{esc(self.title)}</title><desc id="d">{esc(self.desc)}</desc>'
                f'<defs>{"".join(self.defs)}</defs>{css}{"".join(self.body)}</svg>')


# ---------- shared pieces ----------

def background(s, glows):
    t = s.t
    s.defs.append(f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
                  f'<stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg0"]}"/></linearGradient>')
    s.body.append(f'<rect width="{s.w}" height="{s.h}" fill="url(#bg)"/>')
    for (cx, cy, rx, ry, col, op, drift) in glows:
        gid = s.uid("gl")
        s.defs.append(f'<radialGradient id="{gid}"><stop offset="0" stop-color="{col}" stop-opacity="{op * t["glow"]:.3f}"/>'
                      f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
        cls = s.uid("dr")
        s.anim(f'.{cls}{{animation:{cls} {drift}s ease-in-out infinite alternate}}'
               f'@keyframes {cls}{{to{{transform:translate({random.choice([-1, 1]) * 40}px,{random.choice([-1, 1]) * 18}px)}}}}')
        s.body.append(f'<ellipse class="{cls}" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#{gid})"/>')


def starfield(s, n, region, seed, layers=2):
    rnd = random.Random(seed)
    t = s.t
    x0, y0, x1, y1 = region
    for L in range(layers):
        cls = s.uid("sf")
        dur = 50 + 30 * L
        s.anim(f'.{cls}{{animation:{cls} {dur}s ease-in-out infinite alternate}}'
               f'@keyframes {cls}{{to{{transform:translateX({-24 - 18 * L}px)}}}}')
        dots = []
        for i in range(n // layers):
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
            r = rnd.choice([0.6, 0.8, 1.0, 1.3]) * (1 + 0.35 * L)
            op = rnd.uniform(0.25, 0.8) * (0.75 if t is THEMES["light"] else 1)
            tw = ""
            if rnd.random() < 0.25:
                tc = s.uid("tw")
                s.anim(f'.{tc}{{animation:tw {rnd.uniform(3, 7):.1f}s ease-in-out {-rnd.uniform(0, 6):.1f}s infinite}}')
                tw = f' class="{tc}"'
            dots.append(f'<circle{tw} cx="{x:.0f}" cy="{y:.0f}" r="{r}" opacity="{op:.2f}"/>')
        s.body.append(f'<g class="{cls}" fill="{t["star"]}">{"".join(dots)}</g>')
    s.anim('@keyframes tw{50%{opacity:.15}}')


MONO_VARIANT = None   # None = original; "ligature" | "cube" | "compass"
LIG = ["M8 8V56", "M8 32H30", "M30 8V56", "M30 8H42a11 11 0 0 1 0 22H30", "M30 30H44a13 13 0 0 1 0 26H30"]


def monogram(s, x, y, size, stroke=3.2, frame=False, variant=None):
    """HB drawn as strokes; every ~12 s the strokes slide away and re-assemble one by one."""
    t = s.t
    gid = s.uid("mg")
    s.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="64" y2="64">'
                  f'<stop offset="0" stop-color="{t["cyan"]}"/><stop offset=".55" stop-color="{t["blue"]}"/>'
                  f'<stop offset="1" stop-color="{t["violet"]}"/></linearGradient>')
    k = size / 64
    strokes = ["M8 8V56", "M8 32H28", "M28 8V56", "M38 8V56",
               "M38 8H47a11 11 0 0 1 0 22H38", "M38 30H49a13 13 0 0 1 0 26H38"]
    deco = ""
    if variant:
        # shared stem: the H's right leg is the B's spine; centred in the 64 box
        strokes = [d for d in LIG]
        dx = 3.5
        ox = f' transform="translate({dx} 0)"'
    else:
        ox = ""
    if variant == "cube":
        frame = False
        hexa = "M32 -10L68.4 11V53L32 74L-4.4 53V11Z"
        inner = "M-4.4 11L32 32L68.4 11M32 32V74"
        deco = (f'<path d="{hexa}" stroke="{t["cyan"]}" stroke-opacity=".75" stroke-width="{1.4 * 64 / size:.2f}"/>'
                f'<path d="{inner}" stroke="{t["wire"]}" stroke-opacity=".22" stroke-width="{1 * 64 / size:.2f}" stroke-dasharray="2 3"/>')
    if variant == "compass":
        frame = False
        ticks = "".join(f'<path d="M{32 + 40 * math.cos(a):.1f} {32 + 40 * math.sin(a):.1f}L{32 + 46 * math.cos(a):.1f} {32 + 46 * math.sin(a):.1f}"/>'
                        for a in [i * math.pi / 2 for i in range(4)])
        rc = s.uid("rc")
        s.anim(f'.{rc}{{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}')
        deco = (f'<circle cx="32" cy="32" r="40" stroke="{t["wire"]}" stroke-opacity=".35" stroke-width="{1 * 64 / size:.2f}"/>'
                f'<g stroke="{t["cyan"]}" stroke-width="{1.4 * 64 / size:.2f}">{ticks}</g>'
                f'<circle class="{rc}" cx="32" cy="32" r="40" stroke="{t["cyan"]}" stroke-width="{1.6 * 64 / size:.2f}" stroke-dasharray="18 233" stroke-linecap="round"/>')
    s.anim('@keyframes asm{0%,70%{stroke-dashoffset:0}78%{stroke-dashoffset:-1}78.1%{stroke-dashoffset:1}100%{stroke-dashoffset:0}}')
    sw = 64 / size  # one screen pixel in monogram units
    main_col, ghost_col, ghost_op, inner = f"url(#{gid})", t["wire"], ".22", None
    behind = ""
    if variant == "blueprint":
        guides = "".join(f'<path d="M-10 {y}H74"/>' for y in (8, 32, 56)) + "".join(f'<path d="M{x} -6V70"/>' for x in (11.5, 33.5))
        deco = (f'<g stroke="{t["cyan"]}" stroke-opacity=".35" stroke-width="{sw:.2f}" stroke-dasharray="2 3">{guides}</g>'
                f'<g fill="{t["cyan"]}">' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{1.6 * sw:.2f}"/>' for cx, cy in [(45.5, 19), (47.5, 43)]) + '</g>')
    if variant == "tile":
        frame = False
        deco = f'<rect x="-6" y="-6" width="76" height="76" rx="16" fill="url(#{gid})"/>'
        main_col, ghost_col, ghost_op = t["bg0"], t["bg0"], ".3"
    if variant == "echo":
        echo = "".join(f'<g transform="translate({dx + 3.5} {dy})" stroke="{t["violet"]}" stroke-opacity="{op}" stroke-width="{stroke}">'
                       + "".join(f'<path d="{d}"/>' for d in strokes) + '</g>' for dx, dy, op in [(9, 7, .16), (4.5, 3.5, .32)])
        behind = echo
    if variant == "inline":
        inner = t["bg0"]
        stroke = stroke * 2.4
    if variant == "iso":
        frame = False
        ox = ' transform="translate(6 -9) scale(.9) matrix(.866 .5 0 1 0 0)"'
        behind = (f'<g transform="translate(11.5 -12) scale(.9) matrix(.866 .5 0 1 0 0)" stroke="{t["violet"]}" stroke-opacity=".35" stroke-width="{stroke}">'
                  + "".join(f'<path d="{d}"/>' for d in strokes) + '</g>')
    if variant == "diamond":
        frame = False
        deco = (f'<path d="M32 -12L76 32L32 76L-12 32Z" stroke="{t["cyan"]}" stroke-opacity=".7" stroke-width="{1.3 * sw:.2f}"/>'
                f'<path d="M-18 32H82" stroke="{t["wire"]}" stroke-opacity=".3" stroke-width="{sw:.2f}" stroke-dasharray="2 3"/>'
                f'<g fill="{t["cyan"]}">' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{2 * sw:.2f}"/>' for cx, cy in [(32, -12), (76, 32), (32, 76), (-12, 32)]) + '</g>')
    ghost = "".join(f'<path d="{d}"/>' for d in strokes)
    parts, inners = [], []
    for i, d in enumerate(strokes):
        c = s.uid("st")
        s.anim(f'.{c}{{stroke-dasharray:1 1;animation:asm 12s cubic-bezier(.6,0,.2,1) {i * 0.12:.2f}s infinite}}')
        parts.append(f'<path class="{c}" pathLength="1" d="{d}"/>')
        inners.append(f'<path class="{c}" pathLength="1" d="{d}"/>')
    inner_g = f'<g stroke="{inner}" stroke-width="{stroke * .42:.2f}">{"".join(inners)}</g>' if inner else ""
    fr = ""
    if frame:  # editorial crop marks
        m = 10
        fr = (f'<g stroke="{t["mute"]}" stroke-width="{1 / k:.2f}" fill="none" opacity=".7">'
              + "".join(f'<path d="M{a} {b}h{dx}M{a} {b}v{dy}"/>' for a, b, dx, dy in
                        [(-m, -m, 8, 8), (64 + m, -m, -8, 8), (-m, 64 + m, 8, -8), (64 + m, 64 + m, -8, -8)]) + '</g>')
    s.body.append(f'<g transform="translate({x} {y}) scale({k:.3f})" fill="none" stroke-linecap="round" stroke-linejoin="round">'
                  f'{fr}{deco}{behind}<g{ox}><g stroke="{ghost_col}" stroke-opacity="{ghost_op}" stroke-width="{stroke}">{ghost}</g>'
                  f'<g stroke="{main_col}" stroke-width="{stroke}">{"".join(parts)}</g>{inner_g}</g></g>')


def text(s, x, y, txt, size, fill, weight=400, family=SANS, anchor="start", ls=0, style="", op=None, extra=""):
    o = f' opacity="{op}"' if op is not None else ""
    st = f' font-style="{style}"' if style else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{ls}" text-anchor="{anchor}" fill="{fill}"{st}{o}{extra}>{esc(txt)}</text>')


def sheen_text(s, x, y, txt, size, weight, anchor, ls, fill, span, period=9, family=SANS, band=240):
    """Solid text plus a soft light band that travels across it (text is never hidden)."""
    t = s.t
    cid, gid, cls = s.uid("tc"), s.uid("sg"), s.uid("sh")
    tx = text(s, x, y, txt, size, fill, weight, family, anchor, ls)
    s.defs.append(f'<clipPath id="{cid}">{text(s, x, y, txt, size, "#000", weight, family, anchor, ls)}</clipPath>')
    s.defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0">'
                  f'<stop offset="0" stop-color="{t["cyan"]}" stop-opacity="0"/>'
                  f'<stop offset=".35" stop-color="{t["cyan"]}" stop-opacity=".9"/>'
                  f'<stop offset=".5" stop-color="{t["sheen"] if t is THEMES["dark"] else t["blue"]}" stop-opacity="1"/>'
                  f'<stop offset=".65" stop-color="{t["violet"]}" stop-opacity=".9"/>'
                  f'<stop offset="1" stop-color="{t["violet"]}" stop-opacity="0"/></linearGradient>')
    x0, x1 = span
    s.anim(f'.{cls}{{animation:{cls} {period}s cubic-bezier(.45,0,.2,1) infinite}}'
           f'@keyframes {cls}{{0%{{transform:translateX(0)}}55%,100%{{transform:translateX({x1 - x0 + band}px)}}}}')
    s.body.append(tx + f'<g clip-path="url(#{cid})"><rect class="{cls}" x="{x0 - band}" y="{y - size}" '
                  f'width="{band}" height="{size * 1.3:.0f}" fill="url(#{gid})"/></g>')


def comet(s, d, dur, delay, width, col, length=0.16, op=0.9):
    c = s.uid("cm")
    gap = 1.4
    s.anim(f'.{c}{{stroke-dasharray:{length} {gap};animation:{c} {dur}s linear {delay}s infinite}}'
           f'@keyframes {c}{{from{{stroke-dashoffset:{length}}}to{{stroke-dashoffset:{-gap}}}}}')
    # without animation the dash sits at the path start: a short visible streak
    s.body.append(f'<path class="{c}" pathLength="1" d="{d}" stroke-dasharray="{length} {gap}" stroke-dashoffset="-.45" fill="none" stroke="{col}" '
                  f'stroke-width="{width}" stroke-linecap="round" opacity="{op}"/>')


def wave_path(y0, amp, period, width):
    n = int(width / period) + 2
    d = f"M0 {y0} Q{period / 4:.1f} {y0 - 2 * amp:.1f} {period / 2:.1f} {y0}"
    for i in range(1, 2 * n):
        d += f" T{period / 2 * (i + 1):.1f} {y0}"
    return d


def waves(s, specs, width, grad_id):
    """Seamless flowing sine waves: each path is longer than the canvas and slides by one period."""
    for (y0, amp, period, dur, sw, op, pulse) in specs:
        c = s.uid("wv")
        s.anim(f'.{c}{{animation:{c} {dur}s linear infinite}}@keyframes {c}{{to{{transform:translateX({-period}px)}}}}')
        d = wave_path(y0, amp, period, width + period)
        inner = f'<path d="{d}" fill="none" stroke="url(#{grad_id})" stroke-width="{sw}" opacity="{op}"/>'
        if pulse:
            p = s.uid("pl")
            s.anim(f'.{p}{{stroke-dasharray:28 420;animation:{p} {pulse}s linear infinite}}'
                   f'@keyframes {p}{{to{{stroke-dashoffset:-448}}}}')
            inner += (f'<path class="{p}" d="{d}" stroke-dasharray="28 420" fill="none" stroke="{s.t["cyan"]}" stroke-width="{sw + 1.2}" '
                      f'stroke-linecap="round" opacity="{min(1, op + .35):.2f}" filter="url(#soft)"/>')
        s.body.append(f'<g class="{c}">{inner}</g>')


def soft_filter(s, std=2.2):
    s.defs.append(f'<filter id="soft" x="-20%" y="-50%" width="140%" height="200%">'
                  f'<feGaussianBlur stdDeviation="{std}" result="b"/><feMerge><feMergeNode in="b"/>'
                  f'<feMergeNode in="SourceGraphic"/></feMerge></filter>')


# ---------- Concept A: Digital Engineering Universe ----------

def sphere_system(s, cx, cy, R, rings):
    t = s.t
    sg, hg, cg = s.uid("sp"), s.uid("hl"), s.uid("cp")
    s.defs.append(f'<radialGradient id="{sg}" cx=".36" cy=".32" r=".75">'
                  f'<stop offset="0" stop-color="{t["blue"]}" stop-opacity="{.55 if t is THEMES["dark"] else .18}"/>'
                  f'<stop offset=".45" stop-color="{t["face"]}" stop-opacity=".95"/>'
                  f'<stop offset="1" stop-color="{t["face2"]}"/></radialGradient>')
    s.defs.append(f'<radialGradient id="{hg}"><stop offset=".55" stop-color="{t["violet"]}" stop-opacity="{.30 * t["glow"]:.2f}"/>'
                  f'<stop offset=".8" stop-color="{t["blue"]}" stop-opacity="{.12 * t["glow"]:.2f}"/>'
                  f'<stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/></radialGradient>')
    s.defs.append(f'<clipPath id="{cg}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>')
    pulse = s.uid("ps")
    s.anim(f'.{pulse}{{transform-box:fill-box;transform-origin:center;animation:{pulse} 7s ease-in-out infinite}}'
           f'@keyframes {pulse}{{50%{{transform:scale(1.06);opacity:.8}}}}')

    ring_parts = []
    for i, (rr, tilt, k, dur, rev, col, npart) in enumerate(rings):
        back, front = s.uid("bk"), s.uid("fr")
        s.defs.append(f'<clipPath id="{back}"><rect x="{-rr - 20}" y="{-rr - 20}" width="{2 * rr + 40}" height="{rr + 20}"/></clipPath>')
        s.defs.append(f'<clipPath id="{front}"><rect x="{-rr - 20}" y="0" width="{2 * rr + 40}" height="{rr + 20}"/></clipPath>')
        spin = s.uid("rg")
        direction = "reverse" if rev else "normal"
        s.anim(f'.{spin}{{animation:spin {dur}s linear infinite {direction}}}')
        dots = "".join(
            f'<ellipse cx="{rr * math.cos(a):.1f}" cy="{rr * math.sin(a):.1f}" rx="{2.6 - j * .5:.1f}" ry="{(2.6 - j * .5) / k:.1f}"/>'
            for j, a in enumerate([2 * math.pi * q / npart + 0.4 * i for q in range(npart)]))
        trail = (f'<circle r="{rr}" fill="none" stroke="{col}" stroke-width="{2.2 / math.sqrt(k):.1f}" '
                 f'stroke-dasharray="{rr * 0.9:.0f} {rr * 6:.0f}" stroke-linecap="round" opacity=".85"/>')
        layer = (f'<circle r="{rr}" fill="none" stroke="{t["wire"]}" stroke-opacity=".28" stroke-width="{1 / math.sqrt(k):.2f}"/>'
                 f'<g class="{spin}"><circle r="{rr}" fill="none" stroke="{col}" stroke-opacity=".55" '
                 f'stroke-width="{1.2 / math.sqrt(k):.2f}" stroke-dasharray="2 9"/>{trail}'
                 f'<g fill="{col}" filter="url(#soft)">{dots}</g></g>')
        tr = f'translate({cx} {cy}) rotate({tilt}) scale(1 {k})'
        ring_parts.append((f'<g transform="{tr}"><g clip-path="url(#{back})" opacity=".55">{layer}</g></g>',
                           f'<g transform="{tr}"><g clip-path="url(#{front})">{layer}</g></g>'))
    s.anim('@keyframes spin{to{transform:rotate(360deg)}}')

    for b, _ in ring_parts:
        s.body.append(b)
    s.body.append(f'<circle class="{pulse}" cx="{cx}" cy="{cy}" r="{R * 1.75:.0f}" fill="url(#{hg})"/>')
    s.body.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#{sg})" stroke="{t["cyan"]}" stroke-opacity=".55" stroke-width="1.2"/>')
    lat = []
    for d in (-60, -35, -12, 12, 35, 60):
        y = cy + R * math.sin(math.radians(d))
        rx = R * math.cos(math.radians(d))
        lat.append(f'<ellipse cx="{cx}" cy="{y:.1f}" rx="{rx:.1f}" ry="{rx * .16:.1f}"/>')
    s.body.append(f'<g fill="none" stroke="{t["wire"]}" stroke-opacity=".35" stroke-width=".9">{"".join(lat)}</g>')
    mer = []
    for i in range(6):
        c = s.uid("me")
        s.anim(f'.{c}{{transform-box:fill-box;transform-origin:center;animation:mer 18s ease-in-out {-i * 3:.1f}s infinite}}')
        # starting phase baked in so the static frame already shows a spread of meridians
        sx = math.cos(math.pi * i / 6)
        mer.append(f'<ellipse class="{c}" cx="{cx}" cy="{cy}" rx="{R}" ry="{R}" transform="matrix({sx:.3f} 0 0 1 {cx * (1 - sx):.1f} 0)"/>')
    s.anim('@keyframes mer{0%{transform:scaleX(1)}50%{transform:scaleX(-1)}100%{transform:scaleX(1)}}')
    s.body.append(f'<g fill="none" stroke="{t["cyan"]}" stroke-opacity=".45" stroke-width="1">{"".join(mer)}</g>')
    # holographic scan band
    scan = s.uid("sc")
    s.anim(f'.{scan}{{animation:{scan} 6s ease-in-out infinite alternate}}@keyframes {scan}{{to{{transform:translateY({1.6 * R:.0f}px)}}}}')
    sgd = s.uid("sb")
    s.defs.append(f'<linearGradient id="{sgd}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["cyan"]}" stop-opacity="0"/>'
                  f'<stop offset=".5" stop-color="{t["cyan"]}" stop-opacity=".35"/><stop offset="1" stop-color="{t["cyan"]}" stop-opacity="0"/></linearGradient>')
    s.body.append(f'<g clip-path="url(#{cg})"><rect class="{scan}" x="{cx - R}" y="{cy - R * .9:.0f}" width="{2 * R}" height="{R * .22:.0f}" fill="url(#{sgd})"/></g>')
    # core
    s.body.append(f'<circle cx="{cx - R * .28:.0f}" cy="{cy - R * .3:.0f}" r="{R * .1:.0f}" fill="{t["sheen"]}" opacity="{.18 if t is THEMES["dark"] else .7}" filter="url(#soft)"/>')
    for _, f in ring_parts:
        s.body.append(f)


def concept_a(theme, mobile, animated):
    t = THEMES[theme]
    random.seed(11)
    if not mobile:
        s = SVG(1200, 460, t, "Hariharan B — Software Developer Intern, CDI, NIT Tiruchirappalli",
                f"{NAME}. {TAG} {SUP}. {ROLE.title()}, {ORG}, {INST}, {WHEN.title()}. A holographic sphere with orbital rings.", animated)
        soft_filter(s)
        background(s, [(940, 230, 520, 300, t["violet"], .45, 26), (300, 120, 520, 260, t["blue"], .25, 32),
                       (1100, 460, 400, 180, t["cyan"], .2, 22)])
        starfield(s, 90, (0, 0, 1200, 460), 3)
        comet(s, "M640 470 C 760 400, 980 430, 1240 330", 8, 0, 1.4, t["cyan"], .16, .7)
        comet(s, "M560 -10 C 760 60, 980 20, 1240 110", 11, -4, 1.1, t["violet"], .14, .6)
        sphere_system(s, 945, 232, 112, [(165, -14, .30, 22, False, t["cyan"], 3),
                                         (205, 18, .26, 34, True, t["violet"], 2),
                                         (240, -4, .20, 48, False, t["blue"], 4)])
        monogram(s, 64, 46, 46)
        s.body.append(text(s, 124, 78, "hariharan1731", 15, t["mute"], 500, MONO, ls=1))
        sheen_text(s, 62, 196, NAME, 76, 800, "start", 4, t["ink"], (60, 690))
        s.body.append(text(s, 64, 244, TAG, 25, t["ink"], 500, SANS, ls=.2))
        s.body.append(text(s, 64, 280, SUP, 18, t["sub"], 450, SANS, ls=.3))
        intern_bar(s, 64, 322, 76, False)
        return s
    s = SVG(600, 800, t, "Hariharan B — Software Developer Intern, CDI, NIT Tiruchirappalli",
            f"{NAME}. {TAG} {SUP}. {ROLE.title()}, {ORG}, {INST}.", animated)
    soft_filter(s)
    background(s, [(300, 250, 380, 280, t["violet"], .45, 26), (300, 640, 420, 240, t["blue"], .22, 30)])
    starfield(s, 70, (0, 0, 600, 800), 5)
    comet(s, "M-40 520 C 200 470, 420 560, 640 480", 9, 0, 1.3, t["cyan"], .12, .7)
    sphere_system(s, 300, 250, 92, [(135, -14, .30, 22, False, t["cyan"], 3),
                                    (168, 18, .26, 34, True, t["violet"], 2),
                                    (198, -4, .20, 48, False, t["blue"], 3)])
    monogram(s, 40, 36, 40)
    sheen_text(s, 300, 512, NAME, 60, 800, "middle", 3, t["ink"], (50, 550))
    s.body.append(text(s, 300, 560, TAG2[0], 27, t["ink"], 500, anchor="middle"))
    s.body.append(text(s, 300, 594, TAG2[1], 27, t["ink"], 500, anchor="middle"))
    s.body.append(text(s, 300, 634, SUP2[0], 20, t["sub"], 450, anchor="middle"))
    s.body.append(text(s, 300, 662, SUP2[1], 20, t["sub"], 450, anchor="middle"))
    intern_center(s, 300, 712, glyph="bar")
    return s


def intern_bar(s, x, y, h, _):
    """Concept A: no box. A luminous vertical rule with light travelling down it, and stacked type."""
    t = s.t
    gid = s.uid("ib")
    s.defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["cyan"]}"/>'
                  f'<stop offset="1" stop-color="{t["violet"]}"/></linearGradient>')
    s.body.append(f'<rect x="{x}" y="{y}" width="3" height="{h}" rx="1.5" fill="url(#{gid})"/>')
    tr = s.uid("it")
    s.anim(f'.{tr}{{animation:{tr} 3.6s ease-in-out infinite}}@keyframes {tr}{{0%{{transform:translateY(0);opacity:0}}20%{{opacity:1}}80%{{opacity:1}}100%{{transform:translateY({h - 18}px);opacity:0}}}}')
    s.body.append(f'<rect class="{tr}" x="{x - 1.5}" y="{y}" width="6" height="18" rx="3" fill="{t["sheen"] if t is THEMES["dark"] else t["cyan"]}" opacity=".9" filter="url(#soft)"/>')
    dot = s.uid("dt")
    s.anim(f'.{dot}{{transform-box:fill-box;transform-origin:center;animation:{dot} 2.8s ease-in-out infinite}}@keyframes {dot}{{50%{{transform:scale(2.2);opacity:0}}}}')
    sheen_text(s, x + 20, y + 22, ROLE, 19, 750, "start", 3.2, t["cyan"], (x + 20, x + 380), period=7, band=160)
    s.body.append(f'<circle cx="{x + 430}" cy="{y + 15}" r="4" fill="{t["cyan"]}"/><circle class="{dot}" cx="{x + 430}" cy="{y + 15}" r="4" fill="none" stroke="{t["cyan"]}" stroke-width="1.5"/>')
    s.body.append(text(s, x + 20, y + 50, f"{ORG} · {INST}", 18, t["ink"], 500))
    s.body.append(text(s, x + 20, y + 74, WHEN, 13, t["mute"], 500, MONO, ls=1.5))


def intern_center(s, cx, y, glyph="lines"):
    """Centred treatment: spaced caps with light lines growing outward from the title."""
    t = s.t
    w = 230
    g1, g2 = s.uid("lg"), s.uid("lg")
    s.defs.append(f'<linearGradient id="{g1}" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{t["cyan"]}"/><stop offset="1" stop-color="{t["cyan"]}" stop-opacity="0"/></linearGradient>')
    s.defs.append(f'<linearGradient id="{g2}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["violet"]}"/><stop offset="1" stop-color="{t["violet"]}" stop-opacity="0"/></linearGradient>')
    br = s.uid("br")
    s.anim(f'.{br}{{transform-box:fill-box;animation:{br} 5s ease-in-out infinite}}@keyframes {br}{{50%{{transform:scaleX(.55);opacity:.6}}}}')
    tw = len(ROLE) * 11.6 / 2 + 22
    s.body.append(f'<rect class="{br}" style="transform-origin:right" x="{cx - tw - w}" y="{y - 7}" width="{w}" height="1.4" fill="url(#{g1})"/>')
    s.body.append(f'<rect class="{br}" style="transform-origin:left" x="{cx + tw}" y="{y - 7}" width="{w}" height="1.4" fill="url(#{g2})"/>')
    sheen_text(s, cx, y, ROLE, 19, 750, "middle", 3, t["cyan"], (cx - tw, cx + tw), period=7, band=160)
    s.body.append(text(s, cx, y + 32, f"{ORG}", 19, t["ink"], 500, anchor="middle"))
    s.body.append(text(s, cx, y + 60, f"{INST}  ·  {WHEN}", 14, t["mute"], 500, MONO, "middle", 1))


# ---------- Concept B: Neural Horizon ----------

def neural(s, nodes, edges, pulses):
    t = s.t
    lines = "".join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}"/>' for a, b in edges)
    s.body.append(f'<g stroke="{t["wire"]}" stroke-opacity=".22" stroke-width="1">{lines}</g>')
    for i, (a, b) in enumerate(pulses):
        x1, y1 = nodes[a]; x2, y2 = nodes[b]
        comet(s, f"M{x1} {y1}L{x2} {y2}", 3.5 + i * .7, -i * 1.3, 2, t["cyan"] if i % 2 else t["violet"], .25, .9)
    rnd = random.Random(9)
    for (x, y) in nodes:
        c = s.uid("nd")
        s.anim(f'.{c}{{transform-box:fill-box;transform-origin:center;animation:{c} {rnd.uniform(3, 6):.1f}s ease-in-out {-rnd.uniform(0, 5):.1f}s infinite}}'
               f'@keyframes {c}{{50%{{transform:scale(1.8);opacity:.35}}}}')
        s.body.append(f'<circle class="{c}" cx="{x}" cy="{y}" r="5" fill="{t["blue"]}" opacity=".35"/>'
                      f'<circle cx="{x}" cy="{y}" r="2.3" fill="{t["cyan"]}"/>')


def concept_b(theme, mobile, animated):
    t = THEMES[theme]
    random.seed(21)
    W, H = (1200, 460) if not mobile else (600, 800)
    s = SVG(W, H, t, "Hariharan B — Software Developer Intern, CDI, NIT Tiruchirappalli",
            f"{NAME}. {TAG} {SUP}. {ROLE.title()}, {ORG}, {INST}. Luminous waves flowing across a neural horizon.", animated)
    soft_filter(s, 2.6)
    hz = H - (95 if not mobile else 150)
    background(s, [(W / 2, H + 40, W * .62, 200, t["violet"], .75, 24), (W / 2, H + 10, W * .38, 120, t["cyan"], .45, 18),
                   (W * .15, 60, 300, 200, t["blue"], .22, 30)])
    starfield(s, 60 if not mobile else 50, (0, 0, W, hz - 30), 7)
    wg = s.uid("wg")
    s.defs.append(f'<linearGradient id="{wg}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0" spreadMethod="reflect">'
                  f'<stop offset="0" stop-color="{t["blue"]}"/><stop offset=".5" stop-color="{t["violet"]}"/>'
                  f'<stop offset="1" stop-color="{t["cyan"]}"/></linearGradient>')
    # horizon line
    hg = s.uid("hz")
    s.defs.append(f'<linearGradient id="{hg}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["cyan"]}" stop-opacity="0"/>'
                  f'<stop offset=".5" stop-color="{t["cyan"]}" stop-opacity=".9"/><stop offset="1" stop-color="{t["cyan"]}" stop-opacity="0"/></linearGradient>')
    s.body.append(f'<rect x="0" y="{hz}" width="{W}" height="1.2" fill="url(#{hg})" filter="url(#soft)"/>')
    sc = 1 if not mobile else 1.4
    waves(s, [(hz + 18 * sc, 6, 300, 30, .9, .35, 0), (hz + 34 * sc, 10, 400, 24, 1.1, .45, 9),
              (hz + 52 * sc, 14, 600, 20, 1.4, .6, 0), (hz + 72 * sc, 18, 400, 15, 1.8, .75, 6),
              (hz + 94 * sc, 22, 600, 12, 2.2, .85, 0)], W, wg)
    if not mobile:
        nodes = [(70, 120), (160, 70), (210, 180), (120, 250), (260, 280), (1130, 110), (1040, 60), (990, 175), (1090, 240), (950, 290)]
        edges = [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4), (5, 6), (6, 7), (5, 7), (7, 8), (8, 9), (7, 9)]
        pulses = [(0, 2), (2, 4), (5, 7), (7, 9)]
    else:
        nodes = [(50, 90), (130, 50), (150, 140), (470, 60), (550, 100), (460, 150)]
        edges = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]
        pulses = [(0, 2), (3, 5)]
    neural(s, nodes, edges, pulses)
    cx = W / 2
    if not mobile:
        monogram(s, cx - 23, 30, 46)
        sheen_text(s, cx, 166, NAME, 74, 800, "middle", 6, t["ink"], (cx - 330, cx + 330))
        s.body.append(text(s, cx, 210, TAG, 25, t["ink"], 500, anchor="middle"))
        s.body.append(text(s, cx, 244, SUP, 18, t["sub"], 450, anchor="middle", ls=.3))
        intern_center(s, cx, 298)
    else:
        monogram(s, cx - 24, 150, 48)
        sheen_text(s, cx, 292, NAME, 60, 800, "middle", 4, t["ink"], (40, 560))
        s.body.append(text(s, cx, 342, TAG2[0], 27, t["ink"], 500, anchor="middle"))
        s.body.append(text(s, cx, 376, TAG2[1], 27, t["ink"], 500, anchor="middle"))
        s.body.append(text(s, cx, 418, SUP2[0], 20, t["sub"], 450, anchor="middle"))
        s.body.append(text(s, cx, 446, SUP2[1], 20, t["sub"], 450, anchor="middle"))
        intern_center(s, cx, 520)
    return s


# ---------- Concept C: Future Architect ----------

def slab(s, cx, cy, w, th, label, lx, idx, bob_delay):
    t = s.t
    h = w * 0.5774
    top = f"M{cx} {cy - h:.1f}L{cx + w} {cy}L{cx} {cy + h:.1f}L{cx - w} {cy}Z"
    left = f"M{cx - w} {cy}L{cx} {cy + h:.1f}V{cy + h + th:.1f}L{cx - w} {cy + th}Z"
    right = f"M{cx} {cy + h:.1f}L{cx + w} {cy}V{cy + th}L{cx} {cy + h + th:.1f}Z"
    tg = s.uid("tf")
    s.defs.append(f'<linearGradient id="{tg}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["blue"]}" stop-opacity="{.30 if t is THEMES["dark"] else .14}"/>'
                  f'<stop offset="1" stop-color="{t["violet"]}" stop-opacity="{.10 if t is THEMES["dark"] else .06}"/></linearGradient>')
    bob = s.uid("bb")
    s.anim(f'.{bob}{{animation:bob 6s ease-in-out {bob_delay}s infinite}}')
    grid = "".join(f'<path d="M{cx - w + w * q / 4:.1f} {cy - h * q / 4:.1f}L{cx + w * q / 4:.1f} {cy + h - h * q / 4:.1f}"/>' for q in range(1, 4))
    trail = s.uid("tr")
    s.anim(f'.{trail}{{stroke-dasharray:.12 .88;animation:{trail} {7 + idx}s linear infinite}}@keyframes {trail}{{to{{stroke-dashoffset:-1}}}}')
    s.body.append(
        f'<g class="{bob}">'
        f'<path d="{left}" fill="{t["blue"]}" fill-opacity="{.10 if t is THEMES["dark"] else .07}" stroke="{t["wire"]}" stroke-opacity=".45"/>'
        f'<path d="{right}" fill="{t["violet"]}" fill-opacity="{.14 if t is THEMES["dark"] else .09}" stroke="{t["wire"]}" stroke-opacity=".45"/>'
        f'<path d="{top}" fill="url(#{tg})" stroke="{t["cyan"]}" stroke-opacity=".75" stroke-width="1.2"/>'
        f'<g stroke="{t["wire"]}" stroke-opacity=".2">{grid}</g>'
        f'<path class="{trail}" pathLength="1" d="{top}" stroke-dasharray=".12 .88" fill="none" stroke="{t["cyan"]}" stroke-width="2.4" stroke-linecap="round" filter="url(#soft)"/>'
        f'<path d="M{cx + w} {cy}H{lx - 8}" stroke="{t["mute"]}" stroke-opacity=".6" stroke-dasharray="2 4"/>'
        f'<circle cx="{cx + w}" cy="{cy}" r="2.5" fill="{t["cyan"]}"/></g>')
    s.body.append(text(s, lx, cy - 4, f"0{idx}", 12, t["mute"], 500, MONO, ls=1) +
                  text(s, lx, cy + 14, label, 14, t["ink"], 650, MONO, ls=2))


def blueprint(s, W, H, step):
    t = s.t
    minor = "".join(f'<path d="M{x} 0V{H}"/>' for x in range(0, W + 1, step)) + "".join(f'<path d="M0 {y}H{W}"/>' for y in range(0, H + 1, step))
    major = "".join(f'<path d="M{x} 0V{H}"/>' for x in range(0, W + 1, step * 5))
    s.body.append(f'<g stroke="{t["wire"]}" stroke-width=".5" stroke-opacity=".07">{minor}</g>'
                  f'<g stroke="{t["wire"]}" stroke-width=".7" stroke-opacity=".13">{major}</g>')
    marks = "".join(text(s, x + 4, 16, f"{i:02d}", 9, t["mute"], 500, MONO, op=.7) for i, x in enumerate(range(0, W, step * 5)))
    s.body.append(marks)


def diamond(s, cx, cy, r):
    """Wireframe octahedron turning on its axis (meridian trick, like the sphere in A)."""
    t = s.t
    s.body.append(f'<path d="M{cx} {cy - r}L{cx + r} {cy}L{cx} {cy + r}L{cx - r} {cy}Z" fill="none" stroke="{t["cyan"]}" stroke-opacity=".7"/>')
    for i in range(3):
        c = s.uid("oc")
        s.anim(f'.{c}{{transform-box:fill-box;transform-origin:center;animation:mer 9s ease-in-out {-i * 3:.1f}s infinite}}')
        sx = math.cos(math.pi * i / 3)
        s.body.append(f'<path class="{c}" transform="matrix({sx:.3f} 0 0 1 {cx * (1 - sx):.1f} 0)" d="M{cx} {cy - r}L{cx + r} {cy}L{cx} {cy + r}L{cx - r} {cy}Z" fill="none" stroke="{t["violet"]}" stroke-opacity=".7"/>')
    s.body.append(f'<path d="M{cx - r} {cy}H{cx + r}" stroke="{t["wire"]}" stroke-opacity=".5"/>')
    s.anim('@keyframes mer{0%{transform:scaleX(1)}50%{transform:scaleX(-1)}100%{transform:scaleX(1)}}')


def dimension(s, x0, x1, y):
    t = s.t
    c = s.uid("dm")
    s.anim(f'.{c}{{stroke-dasharray:1 1;animation:asm 12s cubic-bezier(.6,0,.2,1) .4s infinite}}')
    s.anim('@keyframes asm{0%,70%{stroke-dashoffset:0}78%{stroke-dashoffset:-1}78.1%{stroke-dashoffset:1}100%{stroke-dashoffset:0}}')
    s.body.append(f'<g stroke="{t["cyan"]}" stroke-width="1.2"><path d="M{x0} {y - 6}V{y + 6}M{x1} {y - 6}V{y + 6}"/>'
                  f'<path class="{c}" pathLength="1" d="M{x0} {y}H{x1}"/></g>')


def concept_c(theme, mobile, animated):
    t = THEMES[theme]
    random.seed(31)
    W, H = (1200, 460) if not mobile else (600, 860)
    s = SVG(W, H, t, "Hariharan B — Software Developer Intern, CDI, NIT Tiruchirappalli",
            f"{NAME}. {TAG} {SUP}. {ROLE.title()}, {ORG}, {INST}. An isometric wireframe stack labelled Backend, iOS and AI.", animated)
    soft_filter(s, 2)
    s.anim('@keyframes bob{50%{transform:translateY(-7px)}}')
    background(s, [(W * .78, H * .5, 420, 300, t["violet"], .38, 28), (W * .2, H * .2, 380, 220, t["blue"], .2, 30)])
    blueprint(s, W, H, 24)
    starfield(s, 30, (0, 0, W, H), 13, layers=1)
    if not mobile:
        monogram(s, 64, 44, 40, 3.4, frame=True, variant=MONO_VARIANT)
        s.body.append(text(s, 130, 62, "CSE UNDERGRADUATE", 13, t["sub"], 600, MONO, ls=2.4) +
                      text(s, 130, 82, "BACKEND ENGINEERING · iOS DEVELOPMENT · AI", 13, t["mute"], 500, MONO, ls=2.2))
        sheen_text(s, 60, 186, NAME, 84, 800, "start", -1, t["ink"], (60, 640))
        s.body.append(text(s, 64, 234, TAG2[0], 31, t["ink"], 400, SERIF, style="italic"))
        s.body.append(text(s, 64, 272, TAG2[1], 31, t["ink"], 400, SERIF, style="italic"))
        dimension(s, 64, 520, 332)
        s.body.append(text(s, 64, 322, WHEN, 12, t["mute"], 500, MONO, ls=1.5))
        sheen_text(s, 64, 370, ROLE, 21, 800, "start", 3, t["cyan"], (64, 460), period=7, band=170)
        s.body.append(text(s, 64, 402, f"{ORG}, {INST}", 18, t["ink"], 500))
        diamond(s, 880, 88, 24)
        s.body.append(f'<path d="M880 120V420" stroke="{t["wire"]}" stroke-opacity=".3" stroke-dasharray="3 5"/>')
        slab(s, 880, 362, 150, 16, "BACKEND", 1080, 1, 0)
        slab(s, 880, 262, 112, 14, "iOS", 1080, 2, -2)
        slab(s, 880, 178, 78, 12, "AI", 1080, 3, -4)
    else:
        monogram(s, 40, 40, 40, 3.4, frame=True, variant=MONO_VARIANT)
        s.body.append(text(s, 104, 58, "CSE UNDERGRADUATE", 15, t["sub"], 600, MONO, ls=2) +
                      text(s, 104, 80, "BACKEND ENGINEERING", 15, t["mute"], 500, MONO, ls=2) +
                      text(s, 104, 102, "iOS DEVELOPMENT · AI", 15, t["mute"], 500, MONO, ls=2))
        sheen_text(s, 36, 188, NAME, 64, 800, "start", -1, t["ink"], (36, 540))
        s.body.append(text(s, 40, 232, TAG2[0], 29, t["ink"], 400, SERIF, style="italic"))
        s.body.append(text(s, 40, 268, TAG2[1], 29, t["ink"], 400, SERIF, style="italic"))
        diamond(s, 260, 318, 22)
        s.body.append(f'<path d="M260 342V620" stroke="{t["wire"]}" stroke-opacity=".3" stroke-dasharray="3 5"/>')
        slab(s, 260, 560, 150, 14, "BACKEND", 448, 1, 0)
        slab(s, 260, 478, 112, 12, "iOS", 448, 2, -2)
        slab(s, 260, 404, 78, 10, "AI", 448, 3, -4)
        dimension(s, 40, 560, 690)
        s.body.append(text(s, 40, 680, WHEN, 14, t["mute"], 500, MONO, ls=1.5))
        sheen_text(s, 40, 730, ROLE, 22, 800, "start", 2.6, t["cyan"], (40, 470), period=7, band=170)
        s.body.append(text(s, 40, 764, ORG, 20, t["ink"], 500))
        s.body.append(text(s, 40, 794, INST, 20, t["ink"], 500))
    return s


CONCEPTS = {"a-universe": concept_a, "b-horizon": concept_b, "c-architect": concept_c}

PROFILE = len(sys.argv) > 2 and sys.argv[2] == "profile"
if PROFILE:
    MONO_VARIANT = "iso"
    for theme in THEMES:
        for mobile in (False, True):
            for animated in (True, False):
                fname = f"hero-{'mobile-' if mobile else ''}{theme}{'' if animated else '-static'}.svg"
                with open(os.path.join(OUT, fname), "w") as f:
                    f.write(concept_c(theme, mobile, animated).render())
    print("ok")
    sys.exit(0)
if len(sys.argv) > 2:
    MONO_VARIANT = sys.argv[2] if sys.argv[2] != "original" else None
    CONCEPTS = {"c-architect": concept_c}
for name, fn in CONCEPTS.items():
    for theme in THEMES:
        for mobile in (False, True):
            for animated in (True, False):
                svg = fn(theme, mobile, animated).render()
                fname = f"{name}-{'mobile' if mobile else 'desktop'}-{theme}{'' if animated else '-static'}.svg"
                with open(os.path.join(OUT, fname), "w") as f:
                    f.write(svg)
print("ok")
