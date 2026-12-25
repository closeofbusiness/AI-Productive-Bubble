#!/usr/bin/env python3
"""Draw every exhibit in the README from the CSV files in data/.

Standard library only. Run from anywhere:  python3 tools/build_figures.py
Writes figures/<name>-light.svg and figures/<name>-dark.svg.
"""
import csv
import math
import statistics
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "figures"
W, L, R = 1200, 48, 1152
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

LIGHT = dict(bg="#FFFFFF", band="#F4F6F9", ink="#141923", muted="#5A6577", hair="#DCE1E8", axis="#8C96A6",
             blue="#1B4D7E", gold="#B0701C", red="#A63A3A", pale="#C9D6E4", on="#FFFFFF")
DARK = dict(bg="#0D1117", band="#161B22", ink="#E6EDF3", muted="#9AA4B1", hair="#2B333E", axis="#586372",
            blue="#6AA9E0", gold="#DFA658", red="#E57373", pale="#2A3F56", on="#0D1117")


def rows(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


class Fig:
    def __init__(self, c, h, alt):
        self.c, self.h, self.alt, self.b = c, h, alt, []

    def raw(self, s):
        self.b.append(s)

    def t(self, x, y, s, size=22, fill="ink", w=400, a="start", font=SANS, ls=0, o=1, halo=False):
        self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{w}" '
                      f'fill="{self.c.get(fill, fill)}" text-anchor="{a}"'
                      + (f' letter-spacing="{ls}"' if ls else "") + (f' opacity="{o}"' if o != 1 else "")
                      + (f' stroke="{self.c["bg"]}" stroke-width="7" paint-order="stroke"' if halo else "")
                      + f'>{escape(s)}</text>')

    def line(self, x1, y1, x2, y2, col="hair", w=1, dash="", o=1):
        self.b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{self.c.get(col, col)}" '
                      f'stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "")
                      + (f' opacity="{o}"' if o != 1 else "") + ' stroke-linecap="round"/>')

    def rect(self, x, y, w, h, col, r=0, o=1, stroke=None, sw=2):
        s = f' stroke="{self.c.get(stroke, stroke)}" stroke-width="{sw}"' if stroke else ""
        self.b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" '
                      f'fill="{self.c.get(col, col)}" opacity="{o}"{s}/>')

    def dot(self, x, y, r, col, o=1, stroke=None, sw=3):
        s = f' stroke="{self.c.get(stroke, stroke)}" stroke-width="{sw}"' if stroke else ""
        self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{self.c.get(col, col)}" fill-opacity="{o}"{s}/>')

    def path(self, d, col, w=4, dash="", fill="none", o=1):
        self.b.append(f'<path d="{d}" fill="{fill}" stroke="{self.c.get(col, col)}" stroke-width="{w}" opacity="{o}" '
                      f'stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")

    def head(self, n, part, title, sub):
        self.line(L, 22, R, 22, "ink", 2)
        self.rect(L, 19, 96, 6, "blue")
        self.t(L, 62, f"EXHIBIT {n}", 20, "blue", 700, ls=2)
        self.t(R, 62, part.upper(), 18, "muted", 600, a="end", ls=1.5)
        y = 104
        for s in title:
            self.t(L, y, s, 35, "ink", 700, font=SERIF)
            y += 42
        self.t(L, y - 2, sub, 22, "muted")
        return y + 22

    def foot(self, src, note=None):
        y = self.h - 24
        self.line(L, y - (56 if note else 30), R, y - (56 if note else 30), "hair")
        if note:
            self.t(L, y - 27, note, 19, "muted")
        self.t(L, y, "Source: " + src, 19, "muted")

    def save(self, name, bg=True):
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {self.h}" width="{W}" height="{self.h}" role="img">'
             f"<title>{escape(self.alt)}</title>")
        if bg:
            s += f'<rect width="{W}" height="{self.h}" fill="{self.c["bg"]}"/>'
        (OUT / name).write_text(s + "\n" + "\n".join(self.b) + "\n</svg>\n")


def lerp(v, a, b, x, y):
    return x + (v - a) / (b - a) * (y - x)


def priced(eps):
    out = []
    for e in eps:
        if e["price_span_years"]:
            fall = float(e["price_from"]) / float(e["price_to"])
            yrs = float(e["price_span_years"])
            out.append((e, fall, yrs, fall ** (1 / yrs)))
    return out


# ---------------------------------------------------------------- hero
def hero():
    eps, ch, fc = rows("episodes.csv"), rows("chains.csv"), rows("forecasts.csv")
    c = dict(DARK, ink="#F5F1E8", muted="#A9B6C8", gold="#E9B765", blue="#7FB4E6")
    h = 690
    f = Fig(c, h, "Productive Bubbles and the AI Infrastructure Boom")
    f.raw('<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A1628"/>'
          '<stop offset="0.55" stop-color="#10233E"/><stop offset="1" stop-color="#16304F"/></linearGradient>'
          '<radialGradient id="r" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#E9B765" stop-opacity="0.30"/>'
          '<stop offset="1" stop-color="#E9B765" stop-opacity="0"/></radialGradient></defs>'
          f'<rect width="{W}" height="{h}" rx="14" fill="url(#g)"/><circle cx="610" cy="150" r="330" fill="url(#r)"/>')
    # fan of real price paths: years since the start (x) against price, start = 100, log scale (y)
    X0, X1, Y0, Y1 = 600, 1070, 92, 496
    fx = lambda yr: lerp(yr, 0, 40, X0, X1)
    fy = lambda ix: lerp(math.log10(ix), 2, math.log10(0.05), Y0, Y1)
    for v, s in ((100, "100"), (10, "10"), (1, "1"), (0.1, "0.1")):
        f.line(X0, fy(v), X1, fy(v), "#FFFFFF", 1, o=0.10)
        f.t(X1 + 14, fy(v) + 6, s, 18, "muted")
    for v in (0, 10, 20, 30, 40):
        f.t(fx(v), Y1 + 30, f"{v} years" if v else "Start", 18, "muted", a="middle")
    short = {"H02": "UK rail", "H03": "US rail", "H04": "Shipping", "H07": "Telegraph", "H11": "Rubber", "H12": "Crude oil",
             "H15a": "Ethane"}
    off = {"H02": (-2, -14), "H03": (12, 7), "H04": (12, 6), "H07": (12, 22), "H11": (12, 6), "H12": (14, 8), "H15a": (14, -2)}
    for e, fall, yrs, _ in priced(eps):
        if e["id"] == "H10":
            continue
        x, y = fx(yrs), fy(100 / fall)
        f.line(fx(0), fy(100), x, y, "blue", 2.5, o=0.75)
        f.dot(x, y, 5, "blue")
        dx, dy = off[e["id"]]
        f.t(x + dx, y + dy, short[e["id"]], 18, "#C9DCF0", 500, a="start")
    tr = rows("fibre_streaming.csv")
    p = [(fx(int(r["year"]) - 1998), fy(100 * float(r["transit_usd_per_mbps_month"]) / 1200)) for r in tr]
    f.path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in p), "#F5F1E8", 4)
    for x, y in p[1:]:
        f.dot(x, y, 6, "#F5F1E8")
    f.t(p[-1][0] + 14, p[-1][1] + 2, "Internet transit, 1998–2015", 20, "#F5F1E8", 700)
    pace = float(rows("ai_price.csv")[0]["times_cheaper_per_year"])
    ax, ay = fx(1), fy(100 / pace)
    f.line(fx(0), fy(100), ax, ay, "gold", 6)
    f.dot(ax, ay, 9, "gold")
    f.dot(fx(0), fy(100), 8, "gold")
    f.t(ax - 20, ay + 8, f"AI: {pace:.0f}× in a year", 23, "gold", 700, a="end")
    f.t(X0, 66, "Price of the input each boom made cheap (start = 100, log scale)", 18, "muted")
    # title block
    f.rect(56, 62, 64, 5, "gold")
    f.t(56, 108, "RESEARCH IN PROGRESS", 18, "gold", 700, ls=2.5)
    f.t(56, 186, "Productive", 78, "ink", 700, font=SERIF)
    f.t(56, 266, "Bubbles", 78, "ink", 700, font=SERIF)
    f.t(56, 314, "and the AI infrastructure boom", 28, "#D5DEEA", 400, font=SERIF)
    for k, s in enumerate(("Who builds the next business on", "what an infrastructure boom", "leaves cheap?")):
        f.t(56, 420 + 34 * k, s, 25, "#D5DEEA", 400, font=SERIF)
    # stats
    f.line(56, 548, 1144, 548, "#FFFFFF", 1, o=0.22)
    passes = sum(r["verdict"] == "passes" for r in ch)
    for x, big, s in ((56, str(sum(e["studied_in_depth"] == "yes" for e in eps)), "booms studied in depth"), (312, f"{passes} of {len(ch)}", "business ideas pass"),
                      (594, str(len(fc)), "dated draft forecasts"), (862, "31 Jan 2027", "forecasts lock")):
        f.t(x, 606, big, 46, "ink", 700, font=SERIF)
        f.t(x, 642, s, 21, "muted")
    f.save("hero.svg", bg=False)


# ---------------------------------------------------------------- 1 timeline
def ex1(c, m):
    eps = rows("episodes.csv")
    classic = [e for e in eps if e["studied_in_depth"] == "yes"]
    yes = sum(e["founded_new_business"] == "yes" for e in classic)
    rh = 41
    h = 290 + rh * len(eps) + 60 + 76
    f = Fig(c, h, f"Timeline of {len(eps)} booms. {yes} of the {len(classic)} studied in depth founded a new business.")
    y = f.head(1, "History", [f"{yes} of {len(classic)} booms studied in depth founded a new business",
                              "on the input they had made cheap"],
               "Bars show when each boom ran. The right-hand column gives examples of what was founded.")
    xa, xb, xc, xd = 312, 400, 430, 788
    fx = lambda v: lerp(v, 1450, 1650, xa, xb) if v <= 1650 else lerp(v, 1785, 2026, xc, xd)
    top = y + 34
    bot = top + rh * len(eps) + 44
    for v in (1450, 1800, 1850, 1900, 1950, 2000):
        f.line(fx(v), top - 2, fx(v), bot, "hair")
        f.t(fx(v), top - 12, str(v), 19, "muted", a="middle")
    f.t((xb + xc) / 2, top - 12, "//", 19, "muted", a="middle")
    yy = top + 8
    for i, e in enumerate(eps):
        if e["studied_in_depth"] == "no" and eps[i - 1]["studied_in_depth"] == "yes":
            f.line(L, yy + 10, R, yy + 10, "hair")
            f.t(L, yy + 33, "RECENT CASES: THE 4 OF 9 SCOUTED MORE LIGHTLY THAT FOUNDED ONE", 17, "muted", 700, ls=1.5)
            yy += 44
        ok = e["founded_new_business"] == "yes"
        col = "blue" if ok else "red"
        mid = yy + rh / 2
        f.t(L, mid + 7, e["episode"], 21, "ink", 600)
        for b in e["bars"].split(";"):
            s, t_ = map(int, b.split("-"))
            x1, x2 = fx(s), fx(t_)
            f.rect(x1, mid - 9, max(x2 - x1, 9), 18, col, 4)
        if s >= 1990:
            f.t(x1 - 10, mid + 6, e["period"], 17, "muted", a="end", halo=True)
        else:
            f.t(max(x2, x1 + 9) + 10, mid + 6, e["period"], 17, "muted", halo=True)
        if ok:
            f.dot(818, mid, 8, "blue")
        else:
            f.dot(818, mid, 7, "bg", stroke="red")
        f.t(838, mid + 7, e["what_was_founded"], 19,
            "ink" if ok else "red", 400)
        yy += rh
    f.foot("data/episodes.csv; 01_Historic_and_Logic_Map.md §2 and research/episodes/.",
           "Red: no new business founded. Most founded businesses were small next to those that would have grown anyway.")
    f.save(f"01-timeline-{m}.svg")


# ---------------------------------------------------------------- 2 fibre
def ex2(c, m):
    r = rows("fibre_streaming.csv")
    f = Fig(c, 760, "Internet transit fell from $1,200 to $0.63 per Mbps-month between 1998 and 2015.")
    y = f.head(2, "History", ["The modelled cost of delivering a month of streaming", "fell from five times the fee to a tenth of it"],
               "US internet transit, $ per Mbps-month (log scale), and the cost of delivering one month of viewing")
    X0, X1, Y0, Y1 = 130, 730, y + 34, 620
    fx = lambda v: lerp(v, 1998, 2015, X0, X1)
    fy = lambda v: lerp(math.log10(v), math.log10(2000), math.log10(0.4), Y0, Y1)
    for v, s in ((1000, "$1,000"), (100, "$100"), (10, "$10"), (1, "$1")):
        f.line(X0, fy(v), X1, fy(v), "hair")
        f.t(X0 - 14, fy(v) + 7, s, 20, "muted", a="end")
    for v in (1998, 2002, 2007, 2015):
        f.t(fx(v), Y1 + 32, str(v), 20, "muted", a="middle")
    pts = [(fx(int(q["year"])), fy(float(q["transit_usd_per_mbps_month"]))) for q in r]
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    f.raw(f'<path d="{d} L{pts[-1][0]:.1f} {Y1} L{pts[0][0]:.1f} {Y1} Z" fill="{c["blue"]}" opacity="0.10"/>')
    for yr, s, yt in ((2005, "YouTube, 2005", 0), (2007, "Netflix streaming, 2007", 34)):
        i = next(k for k in range(3) if int(r[k]["year"]) <= yr <= int(r[k + 1]["year"]))
        yl = lerp(yr, int(r[i]["year"]), int(r[i + 1]["year"]), pts[i][1], pts[i + 1][1])
        f.line(fx(yr), Y0 + 12 + yt, fx(yr), yl - 10, "gold", 2, "5 6")
        f.t(fx(yr) + 12, Y0 + 24 + yt, s, 21, "gold", 700)
    f.path(d, "blue", 5)
    for (a, b), q in zip(pts, r):
        f.dot(a, b, 8, "blue", stroke="bg")
        v = float(q["transit_usd_per_mbps_month"])
        s = f"${v:,.0f}" if v >= 1 else f"${v:.2f}"
        if q["year"] == "2015":
            f.t(a + 4, b - 52, s, 24, "ink", 700, a="end")
        elif q["year"] == "1998":
            f.t(a + 20, b + 4, s, 24, "ink", 700)
        else:
            f.t(a - 10, b + 34, s, 24, "ink", 700, a="end")
    # right: cost to deliver vs plan
    f.line(776, y + 14, 776, Y1 + 34, "hair")
    f.t(810, y + 30, "Cost to deliver a month", 22, "ink", 700)
    f.t(810, y + 58, "of viewing to one subscriber", 22, "ink", 700)
    base, topv = Y1, Y0 + 80
    gy = lambda v: lerp(v, 0, 90, base, topv)
    for k, q in enumerate(r[:3]):
        v = float(q["cost_to_deliver_a_month_of_viewing_usd"])
        x = 822 + k * 112
        f.rect(x, gy(v), 74, max(base - gy(v), 3), "red" if v > 17.99 else "blue", 4)
        f.t(x + 37, gy(v) - 12 if v != 15 else gy(v) + 33, f"${v:g}" if v > 2 else f"${v:.2f}", 24, "ink" if v != 15 else "on", 700, a="middle")
        f.t(x + 37, Y1 + 32, q["year"], 20, "muted", a="middle")
    f.line(812, base, R, base, "axis", 2)
    f.line(812, gy(17.99), R, gy(17.99), "gold", 2.5, "7 6")
    f.t(R, gy(17.99) - 44, "$17.99", 21, "gold", 700, a="end")
    f.t(R, gy(17.99) - 20, "monthly plan", 19, "gold", 600, a="end")
    f.foot("data/fibre_streaming.csv; 01 §2 (H10) and 03 §2 (Fibre). Transit is a US midpoint series, not one quoted market price.",
           "Delivery cost is calculated: 18 hours at 3 Mbps (24.3 GB), set against a $17.99 plan in every year.")
    f.save(f"02-fibre-{m}.svg")


# ---------------------------------------------------------------- 3 speed
def ex3(c, m):
    ps = [(e["input"], fall, yrs, a, e["price_years"]) for e, fall, yrs, a in priced(rows("episodes.csv"))]
    ai_ = rows("ai_price.csv")[0]
    pace = float(ai_["times_cheaper_per_year"])
    ps.append((ai_["input"], pace, 1, pace, ai_["period"]))
    ps.sort(key=lambda q: -q[3])
    rh = 50
    f = Fig(c, 250 + rh * len(ps) + 100, "Annualised price falls by episode. AI falls about 13 times a year.")
    y = f.head(3, "From history to AI", ["At a fixed level of performance, AI gets about 13 times", "cheaper a year. Internet transit managed 1.5 times"],
               "How many times cheaper per year, annualised over the period shown (log scale)")
    X0, X1 = 360, 900
    fx = lambda v: lerp(math.log10(v), 0, math.log10(16), X0, X1)
    top = y + 34
    for v in (1, 2, 4, 8):
        f.line(fx(v), top, fx(v), top + rh * len(ps), "hair")
        f.t(fx(v), top - 10, f"{v}×", 20, "muted", a="middle")
    f.t(R, top - 10, "total fall, period", 19, "muted", a="end")
    for i, (n, fall, yrs, a, per) in enumerate(ps):
        mid = top + rh * (i + 0.5)
        ai = n.startswith("AI")
        col = "gold" if ai else "blue"
        if ai:
            f.rect(L - 8, mid - rh / 2 + 2, R - L + 16, rh - 4, "band", 6)
        f.t(L, mid + 7, n, 22, "ink", 700 if ai else 400)
        f.line(X0, mid, fx(a), mid, col, 7 if ai else 5)
        f.dot(fx(a), mid, 11 if ai else 9, col, stroke="bg" if not ai else "band")
        f.t(fx(a) + 20, mid + 8, f"{a:.0f}×" if a >= 10 else (f"{a:.1f}×" if a >= 1.1 else f"{a:.2f}×"), 23, col if ai else "ink", 700)
        f.t(R, mid + 7, per if ai else f"{fall:,.0f}×, {per}" if fall >= 10 else f"{fall:.1f}×, {per}", 19, "muted", a="end")
    f.foot("data/episodes.csv, data/ai_price.csv; 01 §2; 03 §2. AI: Epoch AI, 22 Sep 2026, 47% cheaper per quarter.",
           "Past falls are completed and annualised (total fall to the power of 1/years). The AI figure is a current average pace.")
    f.save(f"03-speed-{m}.svg")


# ---------------------------------------------------------------- 4 screen
def ex4(c, m):
    ch = rows("chains.csv")
    n, ok = len(ch), sum(r["verdict"] == "passes" for r in ch)
    rh = 62
    f = Fig(c, 250 + rh * 6 + 130, f"{ok} of {n} business ideas pass the three gates.")
    y = f.head(4, "The screen", [f"{ok} of {n} business ideas pass the three gates;", "none of the last nine does"],
               "The product is not AI; it could not pay at the old cost; the customer is not buying AI")
    top = y + 14
    for k in range(6):
        g = [r for r in ch if r["round"] == str(k + 1)]
        p = sum(r["verdict"] == "passes" for r in g)
        yy = top + k * rh
        f.t(L, yy + 33, f"Round {k + 1}", 22, "ink", 600)
        g.sort(key=lambda r: (r["verdict"] != "passes", r["id"]))
        for i, r in enumerate(g):
            x = 166 + i * 47
            good = r["verdict"] == "passes"
            f.rect(x, yy + 3, 42, 46, "blue" if good else "bg", 5, stroke=None if good else "red", sw=2)
            f.t(x + 21, yy + 32, r["id"], 15.5, "on" if good else "red", 700, a="middle")
        eg = {1: "unstaffed shops, single parts", 2: "small-plot drone spraying", 4: "printed lattice footwear, used-machine sales",
              5: "laser-cut sheet parts", 6: "jewellery CAD, sand moulds; none passes"}.get(k + 1)
        if eg:
            f.t(166 + len(g) * 47 + 14, yy + 33, eg, 18, "muted")
        f.t(R, yy + 35, f"{p} of {len(g)}", 24, "ink", 700, a="end")
    f.rect(L, top + 6 * rh + 10, 20, 20, "blue", 4)
    f.t(L + 30, top + 6 * rh + 27, f"passes ({ok})", 20, "muted")
    f.rect(L + 181, top + 6 * rh + 11, 18, 18, "bg", 4, stroke="red")
    f.t(L + 210, top + 6 * rh + 27, f"fails ({n - ok})", 20, "muted")
    f.foot("data/chains.csv; 07_Chain_Register.md, 16 Nov 2026. Passing means worth tracking, not that it will work.",
           "Round 1 is a re-test: a first, stricter reading of gate 2 had failed 10 of its 13 ideas and was overruled.")
    f.save(f"04-screen-{m}.svg")


# ---------------------------------------------------------------- 5 blockers
def ex5(c, m):
    bs = rows("blocker_classes.csv")
    rh = 40
    f = Fig(c, 250 + rh * len(bs) + 3 * 48 + 100, "Fourteen classes of blocker, and what removed each one elsewhere.")
    y = f.head(5, "The screen", ["AI has not yet removed the binding blocker", f"in any of the {len(bs)} classes on record"],
               "The costs and constraints that keep the next buyer or entrant out, and what removed them elsewhere")
    yy = y + 6
    f.t(L, yy + 16, "BLOCKER", 17, "muted", 700, ls=1.5)
    assert all(b["removed_by_ai"] == "0" for b in bs)
    f.t(600, yy + 16, "WHAT REMOVED IT ELSEWHERE", 17, "muted", 700, ls=1.5)
    yy += 26
    for key, lab, col in (("yes", "Thinking work, where AI could help", "gold"), ("partly", "Partly thinking work", "blue"),
                          ("no", "Physical, legal or market limits", "axis")):
        g = [b for b in bs if b["ai_can_do_the_work"] == key]
        f.rect(L, yy + 8, R - L, 34, "band", 4)
        f.rect(L, yy + 8, 6, 34, col, 2)
        f.t(L + 20, yy + 32, f"{lab} ({len(g)})", 20, "ink", 700)
        yy += 48
        for b in g:
            mid = yy + rh / 2
            f.t(L + 20, mid + 7, b["blocker"], 21, "ink")
            none = b["removed_elsewhere_by"].startswith(("Nothing", "Not removed", "Not unlocked"))
            f.t(600, mid + 7, b["removed_elsewhere_by"], 20, "muted" if none else "ink")
            f.line(L, yy + rh, R, yy + rh, "hair")
            yy += rh
    f.foot("data/blocker_classes.csv; 08_Blocker_Register.md, headline and class table, 16 Nov 2026.",
           "Covers the cases on record for each class. A further class, rights clearance, is provisional and not shown.")
    f.save(f"05-blockers-{m}.svg")


# ---------------------------------------------------------------- 6 interpreting
def ex6(c, m):
    r = rows("interpreting_prices.csv")
    th = next(float(q["usd_per_hour"]) for q in r if q["kind"] == "threshold")
    bars = [q for q in r if q["kind"] != "threshold"]
    f = Fig(c, 660, "Three of four machine interpreting prices are below the threshold of $37.50 an hour.")
    y = f.head(6, "The screen", ["Three of four machine interpreting prices are below", "what a new business could pay"],
               "Price of one hour of machine interpreting, $ (log scale), October 2026")
    X0, X1, top, rh = 500, 1080, y + 56, 60
    fx = lambda v: lerp(math.log10(v), 0, math.log10(200), X0, X1)
    for v in (1, 10, 100):
        f.line(fx(v), top - 6, fx(v), top + rh * 4, "hair")
        f.t(fx(v), top + rh * 4 + 28, f"${v}", 20, "muted", a="middle")
    f.rect(X0, top - 6, fx(th) - X0, rh * 4 + 6, "blue", 0, 0.07)
    f.line(fx(th), top - 14, fx(th), top + rh * 4, "gold", 3, "7 6")
    f.t(fx(th), top - 24, f"Threshold: ${th:.2f}", 21, "gold", 700, a="middle")
    for i, q in enumerate(bars):
        v = float(q["usd_per_hour"])
        mid = top + (i + 0.5) * rh
        f.t(L, mid + 7, q["label"], 21, "ink")
        f.line(L, mid + rh / 2, R, mid + rh / 2, "hair")
        f.dot(fx(v), mid, 12, "blue" if v < th else "axis", stroke="bg")
        left = th / 3 < v < th  # label on the left, clear of the threshold line
        f.t(fx(v) + (-22 if left else 22), mid + 8, f"${v:,.2f}" if v % 1 else f"${v:,.0f}", 23, "ink", 700,
            a="end" if left else "start", halo=v > th)
    f.foot("data/interpreting_prices.csv; 07_Chain_Register.md (K05); 08_Blocker_Register.md. Vendors' posted prices.",
           "The new business: a small practice abroad with no English-speaking sales staff, selling to small US or EU firms.")
    f.save(f"06-interpreting-{m}.svg")


# ---------------------------------------------------------------- 7 forecasts
def ex7(c, m):
    al = rows("forecasts.csv")
    live = [q for q in al if q["status_16_nov_2026"] == "live"]
    fc = [(float(q["reference_probability"]), float(q["probability"])) for q in live]
    below = sum(p < r for r, p in fc)
    mp, mr = statistics.mean(p for _, p in fc), statistics.mean(r for r, _ in fc)
    f = Fig(c, 950, f"Scatter of {len(fc)} live draft forecasts against their reference probabilities.")
    y = f.head(7, "The forecasts", [f"{below} of {len(fc)} live draft forecasts sit below", "the reference they will be scored against"],
               "Our probability against a reference, usually the base rate from past cases. Larger dots are several forecasts")
    X0, Y0, side = 150, y + 20, 560
    X1, Y1 = X0 + side, Y0 + side
    fx, fy = (lambda v: lerp(v, 0, 1, X0, X1)), (lambda v: lerp(v, 0, 1, Y1, Y0))
    f.raw(f'<path d="M{X0} {Y1} L{X1} {Y0} L{X1} {Y1} Z" fill="{c["band"]}"/>')
    for v in (0, .25, .5, .75, 1):
        f.line(X0, fy(v), X1, fy(v), "hair")
        f.t(X0 - 14, fy(v) + 7, f"{v:.0%}", 20, "muted", a="end")
        f.t(fx(v), Y1 + 30, f"{v:.0%}", 20, "muted", a="middle")
    f.line(X0, Y1, X1, Y0, "axis", 2)
    for (r, p), n in sorted(Counter(fc).items(), key=lambda q: -q[1]):
        f.dot(fx(r), fy(p), round(7 * math.sqrt(n), 1), "blue" if p < r else "gold" if p > r else "axis", 0.6)
    f.t((X0 + X1) / 2, Y1 + 62, "Reference probability", 20, "muted", a="middle")
    f.raw(f'<text transform="translate(62 {(Y0 + Y1) / 2:.0f}) rotate(-90)" font-family="{SANS}" font-size="20" '
          f'fill="{c["muted"]}" text-anchor="middle">Our probability</text>')
    f.t(X0 + 16, Y0 + 32, "We say more likely", 20, "gold", 700)
    f.t(X1 - 10, fy(0.465), "We say less likely", 20, "blue", 700, a="end")
    x = 760
    for yy, big, s1, s2, col in ((Y0 + 60, f"{mp:.0%}", "average probability", "we assign", "ink"),
                                 (Y0 + 220, f"{mr:.0%}", "average reference", "for the same events", "ink"),
                                 (Y0 + 380, "Dec 2028", "last resolution date,", "when most are decided", "ink")):
        f.t(x, yy, big, 58, col, 700, font=SERIF)
        f.t(x, yy + 36, s1, 22, "muted")
        f.t(x, yy + 64, s2, 22, "muted")
        f.line(x, yy + 92, R, yy + 92, "hair")
    f.t(x, Y0 + 516, "If the references are right,", 21, "ink")
    f.t(x, Y0 + 544, "we will score worse than they do.", 21, "ink")
    f.foot("data/forecasts.csv; 09_Forecast_Sheet.md, 16 Nov 2026. Scores are Brier scores (05 §7).",
           f"Not plotted: {len(al) - len(fc)} of the {len(al)} drafts that are dropped, proposed for dropping or due to be restated.")
    f.save(f"07-forecasts-{m}.svg")


# ---------------------------------------------------------------- 8 calendar
def ex8(c, m):
    fc = rows("forecasts.csv")
    last = sum(q["resolves_by"] == "2028-12-31" for q in fc)
    f = Fig(c, 490, "Forecasts lock on 31 January 2027 and are first scored in October 2027.")
    y = f.head(8, "The forecasts", ["Forecasts lock on 31 January 2027,", "before the outcomes are known"],
               "Project calendar, October 2026 to December 2028")
    X0, X1, yy = 70, 1130, y + 112
    fx = lambda yr, mo: lerp((yr - 2026) * 12 + mo, 10, 37, X0, X1)
    lock = fx(2027, 2)
    f.line(X0, yy, lock, yy, "axis", 6)
    f.line(lock, yy, X1, yy, "blue", 6)
    f.rect(fx(2028, 1), yy - 13, X1 - fx(2028, 1), 26, "blue", 13, 0.18)
    f.t(X0, yy + 44, "Research", 22, "ink", 700)
    f.t(X0, yy + 70, "and drafting", 20, "muted")
    f.line(lock, yy - 62, lock, yy + 16, "gold", 5)
    f.t(lock + 14, yy - 62, "31 Jan 2027", 25, "gold", 700)
    f.t(lock + 14, yy - 36, "Forecasts lock", 20, "muted")
    for mo in (4, 6, 8, 10, 12):
        x = fx(2027, mo)
        f.raw(f'<rect x="{x - 9:.1f}" y="{yy - 9}" width="18" height="18" transform="rotate(45 {x:.1f} {yy})" '
              f'fill="{c["blue"]}" stroke="{c["bg"]}" stroke-width="3"/>')
    f.t(fx(2027, 4) - 12, yy + 44, "Price checks", 22, "ink", 700)
    f.t(fx(2027, 4) - 12, yy + 70, "every two months from 31 March 2027", 20, "muted")
    x = fx(2027, 10.5)
    f.line(x, yy - 80, x, yy + 16, "ink", 4)
    f.t(x + 12, yy - 62, "Oct 2027", 25, "ink", 700)
    f.t(x + 12, yy - 36, "First scoring, of events already decided", 20, "muted")
    f.t(X1, yy + 44, f"{last} of {len(fc)} drafts resolve", 22, "ink", 700, a="end")
    f.t(X1, yy + 70, "on 31 December 2028", 20, "muted", a="end")
    f.foot("05_Mission_Statement.md §7; 10_Screen_Protocol.md §7; 09_Forecast_Sheet.md.")
    f.save(f"08-calendar-{m}.svg")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero()
    for m_, c_ in (("light", LIGHT), ("dark", DARK)):
        for fn in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8):
            fn(c_, m_)
    print(len(list(OUT.glob("*.svg"))), "figures written")
