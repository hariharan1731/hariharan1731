#!/usr/bin/env python3
"""Draws every profile SVG in dark and light themes.

  graphics.py static            banner, project cards, metrics, footer
  graphics.py activity [file]   weekly contribution chart (GitHub API, or a JSON file for offline previews)

Plain SVG + CSS animation only (GitHub serves README images without scripts), and every
animation stops under prefers-reduced-motion.
"""
import json, os, sys, urllib.request
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
USER = "hariharan1731"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
THEMES = {
    "dark":  dict(bg="#0A0F16", panel="#0F1722", ink="#E9EEF4", mute="#8794A6", line="#1E2938", a="#F2B84B", b="#4FD1C1", warn="#FF8A65"),
    "light": dict(bg="#F7F4EE", panel="#FFFFFF", ink="#121820", mute="#566070", line="#E1DACD", a="#A85406", b="#08776B", warn="#B23A12"),
}
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(w, h, label, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>'
            f'<style>{css}{CALM}</style>{body}</svg>\n')


def text(x, y, s, size, fill, font=SANS, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def grid(t, w, h, step=40):
    v = "".join(f"M{x} 0V{h}" for x in range(step, w, step))
    hz = "".join(f"M0 {y}H{w}" for y in range(step, h, step))
    return f'<path d="{v}{hz}" stroke="{t["line"]}" stroke-width="1" opacity=".35"/>'


# Real events from the Order-to-Audit benchmark, in the order the system records them.
LEDGER = [
    ("0007", "PURCHASE", "flour 60 kg @ Rs 45", "+2,700.00", "b"),
    ("0008", "RUN-0001", "188 good packets", "yield -6%", "warn"),
    ("0009", "APPROVE", "Retailer A, 150 packets", "stock ok", "b"),
    ("0010", "INVOICE", "INV/2026-27/0001", "7,875.00", "a"),
    ("0011", "DISPATCH", "150 packets out", "stock 88", "b"),
    ("0012", "PAYMENT", "Retailer A", "-4,000.00", "a"),
    ("0013", "BLOCKED", "Distributor B wants 120", "short 32", "warn"),
    ("0014", "AUDIT", "chain verified", "0 edits", "b"),
]


def banner(t):
    W, H = 1200, 420
    px, py, pw, ph = 640, 64, 500, 292
    row = 44
    rows = ""
    for k in range(2):  # two copies so the scroll loops without a seam
        for i, (n, kind, what, val, col) in enumerate(LEDGER):
            y = (k * len(LEDGER) + i) * row
            rows += (f'<g transform="translate(0 {y})">'
                     f'<circle cx="24" cy="22" r="4.5" fill="{t[col]}"/>'
                     + text(42, 27, n, 14, t["mute"], MONO)
                     + text(92, 27, kind, 14, t[col], MONO, 600)
                     + text(192, 27, what, 14, t["ink"], MONO)
                     + text(pw - 22, 27, val, 14, t["mute"], MONO, anchor="end")
                     + "</g>")
    css = (f".scroll{{animation:up 16s linear infinite}}@keyframes up{{to{{transform:translateY(-{len(LEDGER)*row}px)}}}}"
           ".scan{animation:scan 4s ease-in-out infinite}@keyframes scan{0%,100%{transform:translateY(0);opacity:0}"
           "10%,90%{opacity:.16}50%{transform:translateY(" + str(ph - 70) + "px)}}"
           ".blink{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"
           ".glow{animation:gl 6s ease-in-out infinite}@keyframes gl{50%{opacity:.35}}"
           ".beam{animation:beam 7s ease-in-out infinite}@keyframes beam{0%{transform:translateX(-420px)}60%,100%{transform:translateX(1400px)}}"
           ".orbit{transform-origin:94px 89px;animation:spin 18s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
           ".live{animation:lv 2s ease-in-out infinite}@keyframes lv{50%{opacity:.25}}")
    body = (f'<rect width="{W}" height="{H}" rx="18" fill="{t["bg"]}"/>{grid(t, W, H)}'
            f'<defs><radialGradient id="g" cx="0.2" cy="0.3" r="0.7"><stop offset="0" stop-color="{t["b"]}" stop-opacity=".18"/>'
            f'<stop offset="1" stop-color="{t["b"]}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="c"><rect x="{px}" y="{py+44}" width="{pw}" height="{ph-88}"/></clipPath>'
            f'<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["panel"]}"/>'
            f'<stop offset=".18" stop-color="{t["panel"]}" stop-opacity="0"/><stop offset=".82" stop-color="{t["panel"]}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{t["panel"]}"/></linearGradient></defs>'
            f'<rect class="glow" width="{W}" height="{H}" rx="18" fill="url(#g)"/>'
            f'<defs><linearGradient id="bm" x1="0" x2="1"><stop offset="0" stop-color="{t["ink"]}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{t["ink"]}" stop-opacity=".07"/><stop offset="1" stop-color="{t["ink"]}" stop-opacity="0"/></linearGradient></defs>'
            f'<rect class="beam" x="0" y="0" width="360" height="{H}" fill="url(#bm)" transform="skewX(-18)"/>'
            f'<g class="orbit"><circle cx="94" cy="89" r="46" fill="none" stroke="{t["line"]}" stroke-dasharray="3 7"/>'
            f'<circle cx="140" cy="89" r="3.5" fill="{t["a"]}"/></g>'
            # monogram: H and B sharing one stroke
            f'<g fill="none" stroke-width="5" stroke-linecap="round"><path stroke="{t["a"]}" d="M64 66v46M64 89h28M92 66v46"/>'
            f'<path stroke="{t["b"]}" d="M92 66h14a11.5 11.5 0 0 1 0 23h-14h16a11.5 11.5 0 0 1 0 23h-16"/></g>'
            + text(62, 196, "Hariharan B", 70, t["ink"], SANS, 700, extra='letter-spacing="-2"')
            + text(64, 244, "I build software that can", 26, t["ink"])
            + text(64, 280, "account for what it did.", 26, t["b"], SANS, 600)
            + f'<circle class="live" cx="70" cy="328" r="5" fill="{t["b"]}"/>'
            + text(84, 334, "Software Developer Intern · CDI, NIT Tiruchirappalli", 17, t["ink"], MONO, 600)
            + text(64, 364, "CSE undergraduate · SRM IST Tiruchirappalli", 15, t["mute"], MONO)
            # ledger panel
            + f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            f'<circle cx="{px+22}" cy="{py+22}" r="5" fill="{t["warn"]}"/><circle cx="{px+40}" cy="{py+22}" r="5" fill="{t["a"]}"/>'
            f'<circle cx="{px+58}" cy="{py+22}" r="5" fill="{t["b"]}"/>'
            + text(px + 80, py + 27, "audit_log  ·  append-only", 14, t["mute"], MONO)
            + f'<path d="M{px} {py+44}H{px+pw}" stroke="{t["line"]}"/>'
            f'<g clip-path="url(#c)"><g transform="translate({px} {py+50})"><path d="M24 0V{2*len(LEDGER)*row}" stroke="{t["line"]}" stroke-width="2"/>'
            f'<g class="scroll">{rows}</g></g>'
            f'<rect class="scan" x="{px}" y="{py+50}" width="{pw}" height="22" fill="{t["b"]}" opacity=".0"/></g>'
            f'<rect x="{px}" y="{py+44}" width="{pw}" height="{ph-88}" fill="url(#fade)"/>'
            f'<path d="M{px} {py+ph-44}H{px+pw}" stroke="{t["line"]}"/>'
            + text(px + 22, py + ph - 17, "$ verify --chain", 14, t["ink"], MONO)
            + text(px + 165, py + ph - 17, "ok", 14, t["b"], MONO, 600)
            + f'<rect class="blink" x="{px+190}" y="{py+ph-31}" width="9" height="17" fill="{t["ink"]}"/>'
            + text(px + pw - 22, py + ph - 17, "Order-to-Audit benchmark", 13, t["mute"], MONO, anchor="end"))
    return svg(W, H, "Hariharan B, Software Developer Intern at CDI, NIT Tiruchirappalli. I build software that can account for what it did. "
               "An append-only audit log replays the Order-to-Audit benchmark.", css, body)


def arch(t, x, y, nodes):
    """Boxes left to right with a packet travelling along the links."""
    out, bw, gap = "", 118, 24
    total = len(nodes) * bw + (len(nodes) - 1) * gap
    for i, label in enumerate(nodes):
        bx = x + i * (bw + gap)
        accent = t["b"] if i == len(nodes) - 1 else t["line"]
        out += (f'<rect x="{bx}" y="{y}" width="{bw}" height="52" rx="10" fill="{t["panel"]}" stroke="{accent}" stroke-width="1.5"/>'
                + text(bx + bw / 2, y + 32, label, 15, t["ink"], MONO, anchor="middle"))
        if i:
            out += f'<path d="M{bx-gap+4} {y+26}H{bx-6}" stroke="{t["mute"]}" stroke-width="1.5" marker-end="url(#ar)"/>'
    out += (f'<circle class="pk" r="5" fill="{t["a"]}"><animateMotion dur="3.2s" repeatCount="indefinite" '
            f'path="M{x+bw/2} {y+26}H{x+total-bw/2}"/></circle>')
    return out


CARDS = {
    "order-to-audit": dict(
        title="Order-to-Audit", status="Java 21 · Spring Boot · PostgreSQL · Docker",
        line="Purchase to payment for a food manufacturer, on append-only ledgers.",
        nodes=["Browser", "Spring", "Services", "Postgres"],
        metrics=[("593", "tests passing"), ("94.5%", "line coverage"), ("13", "Flyway migrations")]),
    "smart-ev": dict(
        title="Smart EV", status="SwiftUI · Supabase · Razorpay",
        line="EV charging slots that cannot be double-booked, enforced by Postgres.",
        nodes=["iPhone", "Supabase", "Edge fn", "Razorpay"],
        metrics=[("48", "Swift tests"), ("GiST", "overlap guard"), ("4", "edge functions")], private=True),
    "my-fit": dict(
        title="My Fit", status="SwiftUI · SwiftData · HealthKit · Gemini",
        line="Calorie tracker, strength log and coach, wired to a Fitbit Air.",
        nodes=["Fitbit", "HealthKit", "My Fit", "Gemini"],
        metrics=[("5", "ways to log food"), ("BLE", "live heart rate"), ("13.5k", "lines of Swift")], private=True),
    "portfolio": dict(
        title="Portfolio", status="React · Vite · Vercel functions",
        line="Personal site with a hardened contact endpoint and accessibility tests.",
        nodes=["Visitor", "React", "Vercel fn", "Resend"],
        metrics=[("12", "tests"), ("0", "axe violations"), ("55 kB", "gzipped JS")]),
}


def card(t, c):
    W, H = 1200, 300
    m = ""
    for i, (big, small) in enumerate(c["metrics"]):
        mx = 64 + i * 180
        m += text(mx, 236, big, 34, t["a"], SANS, 700) + text(mx, 264, small, 15, t["mute"], MONO)
    css = ".pk{offset-rotate:0deg}"
    body = (f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{t["mute"]}"/></marker></defs>'
            f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}"/>'
            f'<rect x="1" y="1" width="6" height="{H-2}" rx="3" fill="{t["b"]}"/>'
            + text(64, 82, c["title"], 42, t["ink"], SANS, 700, extra='letter-spacing="-1"')
            + text(64, 118, c["status"], 17, t["b"], MONO)
            + text(64, 160, c["line"], 21, t["ink"])
            + m + arch(t, 616, 200, c["nodes"])
            + (f'<rect x="{W-252}" y="44" width="200" height="34" rx="17" fill="none" stroke="{t["mute"]}"/>'
               + text(W - 152, 66, "SOURCE PRIVATE", 13, t["mute"], MONO, 600, "middle", 'letter-spacing="1.5"') if c.get("private") else ""))
    return svg(W, H, f'{c["title"]}: {c["line"]} ' + ", ".join(f"{a} {b}" for a, b in c["metrics"]), css, body)


def internship(t):
    W, H = 1200, 250
    weeks = ["4 Dec", "11 Dec", "18 Dec", "25 Dec", "31 Dec"]
    x0, x1, y = 640, 1130, 150
    ticks = "".join(f'<circle cx="{x0+i*(x1-x0)/4}" cy="{y}" r="6" fill="{t["bg"]}" stroke="{t["b"]}" stroke-width="2"/>'
                    + text(x0 + i * (x1 - x0) / 4, y + 34, d, 13, t["mute"], MONO, anchor="middle") for i, d in enumerate(weeks))
    css = (".flow{stroke-dasharray:6 10;animation:fl 1.6s linear infinite}@keyframes fl{to{stroke-dashoffset:-16}}"
           ".live{animation:lv 2s ease-in-out infinite}@keyframes lv{50%{opacity:.25}}")
    body = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}"/>'
            f'<rect x="1" y="1" width="6" height="{H-2}" rx="3" fill="{t["a"]}"/>'
            f'<circle class="live" cx="72" cy="58" r="6" fill="{t["b"]}"/>'
            + text(88, 64, "CURRENT ROLE", 14, t["b"], MONO, 600, extra='letter-spacing="2"')
            + text(64, 118, "Software Developer Intern", 40, t["ink"], SANS, 700, extra='letter-spacing="-1"')
            + text(64, 158, "Centre for Digital Infrastructure (CDI)", 21, t["ink"])
            + text(64, 190, "NIT Tiruchirappalli · Winter 2026 · onsite", 17, t["mute"], MONO)
            + text(x0, 64, "4-week internship", 14, t["mute"], MONO)
            + f'<path d="M{x0} {y}H{x1}" stroke="{t["line"]}" stroke-width="3"/>'
            f'<path class="flow" d="M{x0} {y}H{x1}" stroke="{t["b"]}" stroke-width="3"/>' + ticks)
    return svg(W, H, "Current role: Software Developer Intern, Centre for Digital Infrastructure, NIT Tiruchirappalli, "
               "Winter 2026, 4 to 31 December, onsite.", css, body)


def metrics(t):
    items = [("653", "automated tests"), ("94.5%", "backend line coverage"), ("4", "shipped projects"), ("0", "leaked secrets in history")]
    W, H = 1200, 150
    body = f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}"/>'
    for i, (big, small) in enumerate(items):
        cx = 150 + i * 300
        if i:
            body += f'<path d="M{cx-150} 36V114" stroke="{t["line"]}"/>'
        body += text(cx, 82, big, 46, t["ink"], SANS, 700, "middle") + text(cx, 114, small, 15, t["mute"], MONO, anchor="middle")
    return svg(W, H, "Engineering metrics: " + ", ".join(f"{a} {b}" for a, b in items), "", body)


def footer(t):
    css = ".p{stroke-dasharray:160 1200;animation:run 9s linear infinite}@keyframes run{from{stroke-dashoffset:160}to{stroke-dashoffset:-1200}}"
    d = "M40 34H440l16-16h56l16 32h56l16-16H1160"
    body = (f'<path d="{d}" fill="none" stroke="{t["line"]}" stroke-width="2"/>'
            f'<path class="p" d="{d}" fill="none" stroke="{t["b"]}" stroke-width="2.5" stroke-linecap="round"/>'
            + text(600, 88, "record events · never overwrite them", 15, t["mute"], MONO, anchor="middle")
            + text(600, 112, "Tiruchirappalli, India", 13, t["mute"], MONO, anchor="middle"))
    return svg(1200, 124, "Record events, never overwrite them. Tiruchirappalli, India.", css, body)


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def activity(t, weeks, total, start, end, starts=None):
    W, H, x0, base, top = 1200, 260, 60, 196, 70
    peak = max(max(weeks), 1)
    step = (W - 2 * x0) / len(weeks)
    best = max(range(len(weeks)), key=lambda i: weeks[i])
    active = sum(1 for n in weeks if n)
    bars = ""
    for i, n in enumerate(weeks):
        h = 3 if n == 0 else max(8, n / peak * (base - top))
        fill = "url(#bar)" if n else t["line"]
        bars += f'<rect x="{x0+i*step:.1f}" y="{base-h:.1f}" width="{step-5:.1f}" height="{h:.1f}" rx="2.5" fill="{fill}"/>'
    labels = ""
    for i, s in enumerate(starts or []):
        y, m, d = map(int, s.split("-"))
        if d <= 7:
            labels += text(round(x0 + i * step, 1), base + 24, MONTHS[m - 1], 12, t["mute"], MONO)
    css = ""  # data stays static: offscreen images may never advance an animation
    body = (f'<defs><linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["b"]}"/>'
            f'<stop offset="1" stop-color="{t["b"]}" stop-opacity=".45"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}"/>'
            + text(x0, 46, f"{total} contributions", 22, t["ink"], SANS, 700)
            + text(x0 + 230, 46, f"{active} active weeks · busiest week {weeks[best]}", 14, t["mute"], MONO)
            + text(W - x0, 46, f"{start} → {end}", 13, t["mute"], MONO, anchor="end")
            + f'<g class="bars">{bars}</g>' + labels)
    return svg(W, H, f"{total} GitHub contributions from {start} to {end}, {active} active weeks.", css, body)


def fetch():
    q = ('{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions '
         'weeks{contributionDays{date contributionCount}}}}}}') % USER
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": "Bearer " + os.environ["GH_TOKEN"]})
    cal = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [w["contributionDays"] for w in cal["weeks"]]
    return dict(weeks=[sum(d["contributionCount"] for d in w) for w in days], total=cal["totalContributions"],
                start=days[0][0]["date"], end=days[-1][-1]["date"], starts=[w[0]["date"] for w in days])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    mode = sys.argv[1]
    data = json.loads(Path(sys.argv[2]).read_text()) if mode == "activity" and len(sys.argv) > 2 else (fetch() if mode == "activity" else None)
    for name, t in THEMES.items():
        if mode == "static":
            (OUT / f"banner-{name}.svg").write_text(banner(t))
            (OUT / f"metrics-{name}.svg").write_text(metrics(t))
            (OUT / f"internship-{name}.svg").write_text(internship(t))
            (OUT / f"footer-{name}.svg").write_text(footer(t))
            for key, c in CARDS.items():
                (OUT / f"card-{key}-{name}.svg").write_text(card(t, c))
        else:
            (OUT / f"activity-{name}.svg").write_text(activity(t, **data))
