#!/usr/bin/env python3
"""Every graphic on github.com/hariharan1731, in dark and light.

  graphics.py static [YYYY-MM-DD]   experience, cards, stack, metrics, footer (date drives the internship status)
  graphics.py activity [file]       weekly contributions from the GitHub GraphQL API (or a JSON file offline)

Plain SVG + CSS/SMIL only: GitHub serves README images without scripts. Every element is visible in the
first frame, so a paused or offscreen animation never hides content, and all motion stops under
prefers-reduced-motion.
"""
import datetime as dt, json, math, os, random, sys, urllib.request
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
USER = "hariharan1731"
SANS = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,monospace"
T = {
    "dark":  dict(bg="#0A0C0F", panel="#101318", raise_="#151920", line="#232933", faint="#1A1F27",
                  ink="#EEF1F5", sub="#C3CAD3", mute="#9AA4B1", c="#22D3EE", c2="#67E8F9", glow=".22"),
    "light": dict(bg="#F7F8FA", panel="#FFFFFF", raise_="#F1F3F6", line="#DDE1E7", faint="#E9ECF0",
                  ink="#0D1117", sub="#2F3742", mute="#4A5361", c="#0891B2", c2="#06B6D4", glow=".12"),
}
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
INTERN = dict(title="Software Developer Intern", official="CDI Software Developer Intern – Winter 2026",
              org="Centre for Digital Infrastructure", inst="National Institute of Technology, Tiruchirappalli",
              start=dt.date(2026, 12, 4), end=dt.date(2026, 12, 31))


def svg(w, h, label, css, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{escape(label)}"><title>{escape(label)}</title><style>{css}{CALM}</style>'
            f'<defs>{defs}</defs>{body}</svg>\n')


def tx(x, y, s, size, fill, font=SANS, w=400, anchor="start", ls=None, extra=""):
    l = f' letter-spacing="{ls}"' if ls is not None else ""
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}"{l} {extra}>{escape(s)}</text>')


def frame(t, W, H, r=20):
    return (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="{r}" fill="{t["bg"]}" stroke="{t["line"]}"/>')


def dots(t, W, H, step=28, op=".55"):
    return (f'<pattern id="dp" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<circle cx="1.5" cy="1.5" r="1.1" fill="{t["faint"]}"/></pattern>', f'<rect width="{W}" height="{H}" rx="20" fill="url(#dp)" opacity="{op}"/>')


def monogram(t, x, y, s=64):
    """H and B share the middle stem: one continuous mark."""
    k = s / 64
    p = lambda d: d  # path in a 64-unit box
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<rect width="64" height="64" rx="16" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            f'<g fill="none" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<path stroke="{t["ink"]}" d="M15 17v30M15 32h17M32 17v30"/>'
            f'<path stroke="{t["c"]}" d="M32 17h8a7.5 7.5 0 0 1 0 15h-8h9.5a7.5 7.5 0 0 1 0 15H32"/></g>'
            f'<circle cx="51" cy="13" r="2.6" fill="{t["c"]}"><animate attributeName="opacity" values="1;.25;1" dur="2.4s" repeatCount="indefinite"/></circle>'
            f'</g>')


def status(today):
    i = INTERN
    if today < i["start"]:
        return "UPCOMING", 0.0
    if today > i["end"]:
        return "COMPLETED", 1.0
    return "CURRENT", (today - i["start"]).days / (i["end"] - i["start"]).days


# ---------------------------------------------------------------- hero
NODES = [("api", 800, 120), ("postgres", 960, 90), ("audit", 1105, 150), ("ios", 790, 270),
         ("ai", 950, 222), ("ci", 1100, 300), ("edge", 905, 360)]
EDGES = [(0, 1), (1, 2), (0, 4), (1, 4), (4, 2), (3, 4), (4, 5), (3, 6), (6, 5), (2, 5), (0, 3)]


def hero(t, today):
    W, H = 1200, 470
    st, _ = status(today)
    role = ("Software Developer Intern · CDI, NIT Tiruchirappalli" if st != "COMPLETED"
            else "Previously Software Developer Intern · CDI, NIT Tiruchirappalli")
    pd, pr = dots(t, W, H)
    defs = (pd + f'<radialGradient id="gl" cx=".78" cy=".35" r=".55"><stop offset="0" stop-color="{t["c"]}" stop-opacity="{t["glow"]}"/>'
            f'<stop offset="1" stop-color="{t["c"]}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{t["bg"]}"/><stop offset=".55" stop-color="{t["bg"]}" stop-opacity=".0"/></linearGradient>'
            f'<linearGradient id="sweep" x1="0" x2="1"><stop offset="0" stop-color="{t["c"]}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{t["c"]}" stop-opacity=".09"/><stop offset="1" stop-color="{t["c"]}" stop-opacity="0"/></linearGradient>')
    net = ""
    rnd = random.Random(7)
    for k, (a, b) in enumerate(EDGES):
        (_, x1, y1), (_, x2, y2) = NODES[a], NODES[b]
        d = f"M{x1} {y1}L{x2} {y2}"
        net += f'<path d="{d}" stroke="{t["sub"]}" stroke-opacity=".32" stroke-width="1.3"/>'
        dur = 2.6 + rnd.random() * 2.4
        beg = rnd.random() * 3
        rev = f"M{x2} {y2}L{x1} {y1}" if k % 3 == 0 else d
        net += (f'<circle r="2.6" fill="{t["c"]}"><animateMotion dur="{dur:.1f}s" begin="-{beg:.1f}s" repeatCount="indefinite" path="{rev}"/>'
                f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="{dur:.1f}s" begin="-{beg:.1f}s" repeatCount="indefinite"/></circle>')
    for i, (name, x, y) in enumerate(NODES):
        hub = name in ("postgres", "ai")
        net += (f'<circle cx="{x}" cy="{y}" r="{18 if hub else 13}" fill="none" stroke="{t["c"]}" stroke-opacity=".35">'
                f'<animate attributeName="r" values="{12 if hub else 9};{24 if hub else 18}" dur="4s" begin="{i*.55:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="stroke-opacity" values=".4;0" dur="4s" begin="{i*.55:.1f}s" repeatCount="indefinite"/></circle>'
                f'<circle cx="{x}" cy="{y}" r="{7 if hub else 5}" fill="{t["panel"]}" stroke="{t["c"] if hub else t["sub"]}" stroke-width="2"/>'
                + tx(x, y - (16 if hub else 13), name, 14, t["mute"], MONO, anchor="middle"))
    css = (".sw{animation:sw 14s cubic-bezier(.45,0,.55,1) infinite}@keyframes sw{0%{transform:translateX(-500px)}55%,100%{transform:translateX(1500px)}}"
           ".cur{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"
           ".live{animation:lv 2.2s ease-in-out infinite}@keyframes lv{50%{opacity:.3}}")
    body = (frame(t, W, H) + pr + f'<rect width="{W}" height="{H}" rx="20" fill="url(#gl)"/>'
            + f'<rect width="{W}" height="{H}" rx="20" fill="url(#fadeL)" opacity=".6"/>' + net
            + f'<rect class="sw" x="0" y="0" width="420" height="{H}" fill="url(#sweep)" transform="skewX(-14)"/>'
            + monogram(t, 64, 56, 60)
            + tx(140, 96, "hariharan1731", 17, t["mute"], MONO)
            + tx(60, 218, "Hariharan B", 96, t["ink"], SANS, 700, ls="-3.5")
            + tx(64, 268, "CSE undergraduate · backend · iOS · intelligent systems", 23, t["sub"])
            + f'<rect x="64" y="294" width="{len(role)*9.7+56:.0f}" height="38" rx="19" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            + f'<circle class="live" cx="86" cy="313" r="5" fill="{t["c"]}"/>'
            + tx(102, 319, role, 16, t["ink"], MONO, 500)
            # terminal strip
            + f'<rect x="64" y="362" width="712" height="64" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            + tx(86, 389, "~ $ cat principles", 15, t["mute"], MONO)
            + tx(86, 412, "the database is the last line of defence · history is append-only · AI proposes, code decides", 12.5, t["c"], MONO)
            + f'<rect class="cur" x="262" y="377" width="8" height="16" fill="{t["c"]}"/>')
    return svg(W, H, f"Hariharan B. CSE undergraduate building backend, iOS and intelligent systems. {role}. The graph on the right is decorative.", css, body, defs)


# ---------------------------------------------------------------- experience
def experience(t, today):
    W, H = 1000, 250
    st, frac = status(today)
    i = INTERN
    x0, x1, y = 580, 940, 150
    pill_fill = t["c"] if st == "CURRENT" else t["mute"]
    weeks = ["4 Dec", "11 Dec", "18 Dec", "25 Dec", "31 Dec"]
    ticks = ""
    for k, d in enumerate(weeks):
        x = x0 + k * (x1 - x0) / 4
        done = (k / 4) <= frac + 1e-9
        ticks += (f'<circle cx="{x}" cy="{y}" r="6.5" fill="{t["c"] if done else t["panel"]}" stroke="{t["c"] if done else t["line"]}" stroke-width="2"/>'
                  + tx(x, y + 34, d, 14, t["mute"], MONO, anchor="middle"))
    px = x0 + frac * (x1 - x0)
    head = (f'<circle cx="{px:.1f}" cy="{y}" r="10" fill="none" stroke="{t["c"]}"><animate attributeName="r" values="8;16" dur="2s" repeatCount="indefinite"/>'
            f'<animate attributeName="stroke-opacity" values=".8;0" dur="2s" repeatCount="indefinite"/></circle>') if st == "CURRENT" else ""
    css = ".flow{stroke-dasharray:4 9;animation:fl 1.4s linear infinite}@keyframes fl{to{stroke-dashoffset:-13}}"
    dur = f'{i["start"].day} Dec – {i["end"].day} Dec 2026 · 4 weeks · onsite'
    body = (frame(t, W, H)
            + f'<rect x="1" y="24" width="4" height="{H-48}" rx="2" fill="{t["c"]}"/>'
            + tx(60, 58, "EXPERIENCE", 14, t["mute"], MONO, 600, ls="2.5")
            + f'<rect x="200" y="40" width="{len(st)*10+28}" height="26" rx="13" fill="none" stroke="{pill_fill}"/>'
            + tx(214, 58, st, 13, pill_fill, MONO, 700, ls="1.5")
            + tx(58, 116, i["title"], 42, t["ink"], SANS, 700, ls="-1.2")
            + tx(60, 152, i["org"], 21, t["sub"], SANS, 500)
            + tx(60, 180, i["inst"].replace("National Institute of Technology", "NIT"), 17, t["mute"])
            + tx(60, 214, dur, 15, t["mute"], MONO)
            + tx(x0, 70, i["official"], 13, t["mute"], MONO)
            + f'<path d="M{x0} {y}H{x1}" stroke="{t["line"]}" stroke-width="3" stroke-linecap="round"/>'
            + (f'<path class="flow" d="M{x0} {y}H{px:.1f}" stroke="{t["c"]}" stroke-width="3"/>' if frac > 0 else "")
            + (f'<path d="M{x0} {y}H{px:.1f}" stroke="{t["c"]}" stroke-width="3" stroke-linecap="round" opacity=".55"/>' if frac > 0 else "")
            + ticks + head)
    label = (f'Experience, {st.lower()}: {i["official"]}, {i["org"]}, {i["inst"]}, {i["start"]:%d %B} to {i["end"]:%d %B %Y}, onsite.')
    return svg(W, H, label, css, body)


# ---------------------------------------------------------------- project cards
def arch(t, x, y, nodes, uid):
    bw, gap, out = 96, 20, ""
    total = len(nodes) * bw + (len(nodes) - 1) * gap
    for k, n in enumerate(nodes):
        bx = x + k * (bw + gap)
        last = k == len(nodes) - 1
        out += (f'<rect x="{bx}" y="{y}" width="{bw}" height="44" rx="10" fill="{t["raise_"]}" stroke="{t["c"] if last else t["line"]}"/>'
                + tx(bx + bw / 2, y + 27, n, 13, t["ink"] if last else t["sub"], MONO, anchor="middle"))
    path = f"M{x+bw/2} {y+22}H{x+total-bw/2}"
    flow = "".join(f'<circle r="3.2" fill="{t["c"]}"><animateMotion dur="3.4s" begin="-{k*1.13:.2f}s" repeatCount="indefinite" path="{path}"/></circle>' for k in range(3))
    return f'<path d="{path}" stroke="{t["line"]}" stroke-width="1.5"/>' + flow + out


CARDS = {
    "order-to-audit": dict(t="Order-to-Audit", line="Purchase-to-payment ledger a factory can audit.",
                           chips=["Java 21", "Spring Boot", "PostgreSQL", "Docker"], nodes=["browser", "controllers", "services", "postgres"],
                           m=[("593", "tests · CI"), ("94.5%", "coverage"), ("13", "migrations")]),
    "smart-ev": dict(t="Smart EV", line="EV charger booking that can't double-book.",
                     chips=["SwiftUI", "Supabase", "Razorpay"], nodes=["iphone", "supabase", "edge fn", "razorpay"],
                     m=[("48", "tests · local"), ("GiST", "overlap guard"), ("4", "edge functions")], private=True),
    "my-fit": dict(t="My Fit", line="Calorie tracker and strength coach on a Fitbit Air.",
                   chips=["SwiftUI", "SwiftData", "HealthKit", "Gemini"], nodes=["fitbit", "healthkit", "my fit", "ai opt-in"],
                   m=[("26", "tests · local"), ("5", "logging modes"), ("BLE", "heart rate")], private=True),
    "portfolio": dict(t="Portfolio", line="Personal site with a hardened contact API.",
                      chips=["React", "Vite", "Vercel"], nodes=["visitor", "react", "vercel fn", "resend"],
                      m=[("12", "tests · CI"), ("0", "axe violations"), ("0", "open alerts")]),
}


def chip_row(t, x, y, items, size=15):
    out, cx = "", x
    for s in items:
        w = len(s) * size * .62 + 24
        out += (f'<rect x="{cx}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="none" stroke="{t["line"]}"/>'
                + tx(cx + w / 2, y + 20, s, size, t["sub"], MONO, anchor="middle"))
        cx += w + 8
    return out


def card(t, key, c):
    W, H = 1000, 260
    m = ""
    for k, (big, small) in enumerate(c["m"]):
        mx = 60 + k * 158
        m += tx(mx, 210, big, 32, t["ink"], SANS, 700, ls="-.5") + tx(mx, 237, small, 15, t["mute"], MONO)
    priv = (f'<rect x="{W-210}" y="34" width="170" height="28" rx="14" fill="none" stroke="{t["line"]}"/>'
            + tx(W - 125, 53, "SOURCE PRIVATE", 13, t["mute"], MONO, 600, "middle", "1.5")) if c.get("private") else (
            f'<circle cx="{W-56}" cy="48" r="5" fill="{t["c"]}"/>' + tx(W - 70, 53, "public", 14, t["mute"], MONO, anchor="end"))
    body = (frame(t, W, H) + tx(60, 76, c["t"], 40, t["ink"], SANS, 700, ls="-1")
            + tx(60, 112, c["line"], 21, t["sub"]) + chip_row(t, 60, 134, c["chips"]) + m
            + arch(t, 540, 186, c["nodes"], key) + priv)
    return svg(W, H, f'{c["t"]}: {c["line"]} Built with {", ".join(c["chips"])}. ' + ", ".join(f"{a} {b}" for a, b in c["m"]) + ("." if not c.get("private") else ". Source private."), "", body)


# ---------------------------------------------------------------- stack
STACK = [("BACKEND", ["Java 21", "Spring Boot", "Spring Security", "PostgreSQL", "Flyway", "JPA"]),
         ("iOS", ["Swift", "SwiftUI", "SwiftData", "HealthKit", "Core Bluetooth", "WidgetKit"]),
         ("CLOUD", ["Supabase", "Postgres RLS", "Edge Functions", "Vercel", "Docker"]),
         ("AI", ["Gemini API", "Apple Foundation Models", "Python"]),
         ("QUALITY", ["JUnit 5", "Testcontainers", "Playwright", "axe-core", "Swift Testing", "GitHub Actions"])]


def stack(t):
    W, rowh = 1000, 56
    H = 48 + rowh * len(STACK) + 20
    body = frame(t, W, H)
    for k, (label, items) in enumerate(STACK):
        y = 40 + k * rowh
        body += tx(48, y + 21, label, 13, t["c"], MONO, 700, ls="1.5") + chip_row(t, 150, y, items, 13.5)
        if k < len(STACK) - 1:
            body += f'<path d="M48 {y+rowh-8}H{W-48}" stroke="{t["faint"]}"/>'
    return svg(W, H, "Technology I have shipped with. " + ". ".join(f"{l}: {', '.join(i)}" for l, i in STACK) + ".", "", body)


# ---------------------------------------------------------------- metrics
def metrics(t):
    items = [("605", "tests passing in CI"), ("74", "more tests, run locally"), ("94.5%", "line coverage, gated"), ("0", "open alerts reported")]
    W, H = 1000, 136
    body = frame(t, W, H)
    for k, (big, small) in enumerate(items):
        cx = 125 + k * 250
        if k:
            body += f'<path d="M{cx-125} 34V102" stroke="{t["line"]}"/>'
        body += tx(cx, 76, big, 42, t["ink"], SANS, 700, "middle", "-1") + tx(cx, 106, small, 15, t["mute"], MONO, anchor="middle")
    return svg(W, H, "Engineering metrics: " + ", ".join(f"{a} {b}" for a, b in items) + ".", "", body)


# ---------------------------------------------------------------- footer
def footer(t):
    W, H = 1200, 150
    d = "M60 62H420C470 62 470 30 520 30H680C730 30 730 62 780 62H1140"
    parts = "".join(f'<circle r="2.6" fill="{t["c"]}"><animateMotion dur="6s" begin="-{k*1.5}s" repeatCount="indefinite" path="{d}"/>'
                    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.9;1" dur="6s" begin="-{k*1.5}s" repeatCount="indefinite"/></circle>' for k in range(4))
    body = (f'<path d="{d}" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>' + parts + monogram(t, 578, 8, 44)
            + tx(600, 104, "record events · never overwrite them", 15, t["sub"], MONO, anchor="middle")
            + tx(600, 130, "Tiruchirappalli, India · plain SVG, redrawn daily by a GitHub Action", 13, t["mute"], MONO, anchor="middle"))
    return svg(W, H, "Record events, never overwrite them. Tiruchirappalli, India.", "", body)


# ---------------------------------------------------------------- activity
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def activity(t, weeks, total, start, end, starts=None):
    W, H, x0, base, top = 1200, 230, 60, 172, 72
    peak = max(max(weeks), 1)
    step = (W - 2 * x0) / len(weeks)
    active = sum(1 for n in weeks if n)
    bars = ""
    for k, n in enumerate(weeks):
        h = 2 if n == 0 else max(6, n / peak * (base - top))
        bars += f'<rect x="{x0+k*step:.1f}" y="{base-h:.1f}" width="{step-5:.1f}" height="{h:.1f}" rx="2" fill="{t["c"] if n else t["line"]}" opacity="{1 if n else .8}"/>'
    labels = ""
    for k, s in enumerate(starts or []):
        y_, mth, d = map(int, s.split("-"))
        if d <= 7:
            labels += tx(round(x0 + k * step, 1), base + 24, MONTHS[mth - 1], 13, t["mute"], MONO)
    body = (frame(t, W, H) + tx(x0, 46, f"{total}", 26, t["ink"], SANS, 700)
            + tx(x0 + 20 + len(str(total)) * 15, 46, f"contributions · {active} active weeks", 15, t["sub"], MONO)
            + tx(W - x0, 46, f"{start} → {end}", 14, t["mute"], MONO, anchor="end") + bars + labels)
    return svg(W, H, f"{total} GitHub contributions from {start} to {end}, {active} active weeks.", "", body)


def fetch():
    q = ('{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions '
         'weeks{contributionDays{date contributionCount}}}}}}') % USER
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": "Bearer " + os.environ["GH_TOKEN"]})
    cal = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [w["contributionDays"] for w in cal["weeks"]]
    return dict(weeks=[sum(d["contributionCount"] for d in w) for w in days], total=cal["totalContributions"],
                start=days[0][0]["date"], end=days[-1][-1]["date"], starts=[w[0]["date"] for w in days])


def ist_today():
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date()


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    mode = sys.argv[1]
    for name, t in T.items():
        if mode == "static":
            today = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else ist_today()
            # hero banner now comes from scripts/hero.py (Concept C); not regenerated here
            (OUT / f"experience-{name}.svg").write_text(experience(t, today))
            (OUT / f"stack-{name}.svg").write_text(stack(t))
            (OUT / f"metrics-{name}.svg").write_text(metrics(t))
            (OUT / f"footer-{name}.svg").write_text(footer(t))
            for k, c in CARDS.items():
                (OUT / f"card-{k}-{name}.svg").write_text(card(t, k, c))
        else:
            data = json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv) > 2 else fetch()
            (OUT / f"activity-{name}.svg").write_text(activity(t, **data))
