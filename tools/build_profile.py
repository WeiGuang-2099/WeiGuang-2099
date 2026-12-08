"""Draw the profile's sky header and the four star cards into ../assets.

The sky is a year of projects: each one is a star at the month its repository
began, and the sky brightens toward the right edge, which is now. 缉熙 means to
continue, and bright: light that keeps gathering. The four brightest stars also
get a card each, in date order, and each card's dawn grows warmer with its month.

Run from anywhere:  python tools/build_profile.py

To update it:
  - a new project: add a row to STARS (and to a thread in THREADS if it belongs
    to one); pick an altitude whose label does not collide with its neighbours.
  - a new number: change the STARS key and the CARDS entry, then the README alt text.
  - a new year: move START, END and NOW, then check the README text. A star
    outside START..END stops the script; the blog marker drops out by itself.

Text is drawn as glyph outlines (see glyphs.py), so the fonts must be installed
on the machine that runs this; GitHub only ever sees the finished SVGs.
"""
from __future__ import annotations

import datetime as dt
import pathlib
import random

from glyphs import Canvas, face, num, svg_doc

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"

START, END = dt.date(2025, 12, 1), dt.date(2026, 12, 31)
NOW = dt.date(2026, 12, 8)
BLOG_START = dt.date(2026, 10, 3)

# name, repository start, altitude (y), label side, key number for the brightest four
STARS = [
    ("EcoCart", "2025-12-04", 262, "r", None),
    ("Smart Code Assistant", "2026-01-30", 118, "r", "recall 0.10 to 0.36"),
    ("pdf2md", "2026-02-02", 306, "r", None),
    ("GraphRAG IT Ops", "2026-02-14", 210, "r", None),
    ("AgentForge", "2026-03-29", 166, "r", None),
    ("RAG-it", "2026-04-17", 240, "r", None),
    ("CRUD demo", "2026-04-18", 330, "r", None),
    ("MovieWhisper", "2026-04-20", 286, "r", None),
    ("Production-RAG", "2026-04-25", 74, "r", "refusals 31.8% to 4.7%"),
    ("Multi-Agent Research", "2026-04-25", 198, "r", None),
    ("Auction Platform", "2026-05-21", 140, "r", "100 reserved, 0 oversold"),
    ("LaunchRail", "2026-07-16", 250, "r", None),
    ("DFilterForge", "2026-08-31", 182, "r", "35 / 75 repaired"),
    ("The Road We Came", "2026-11-16", 282, "l", None),
]
THREADS = [
    ("retrieval", ["Smart Code Assistant", "GraphRAG IT Ops", "RAG-it", "Production-RAG"]),
    ("agents and evaluation", ["AgentForge", "Multi-Agent Research", "DFilterForge"]),
    ("backend systems", ["Auction Platform", "LaunchRail"]),
]

# The four brightest stars up close, in date order.
CARDS = [
    dict(slug="smart-code", name="Smart Code Assistant", start="2026-01-30",
         desc="LLM code generation and review, plus code analysis over an AST-built Neo4j code graph and ChromaDB search.",
         big="0.36", label=["graph-neighbor recall on a", "50-question golden set, up from 0.10"],
         foot="Still well under 1. CI gates retrieval on a 12-question smoke set."),
    dict(slug="production-rag", name="Production-RAG", start="2026-04-25",
         desc="Question answering over a team's own documents that cites its passages, or says the documents don't answer.",
         big="4.7%", label=["of answerable questions refused,", "down from 31.8% as first shipped"],
         foot="27 / 27 unanswerable questions declined, in every run."),
    dict(slug="auction", name="Auction Platform", start="2026-05-21",
         desc="Java / Spring Cloud microservices for flash auctions and ticket rushes, with an atomic Redis Lua stock check.",
         big="0", label=["tickets oversold: all 100 reserved,", "from 2,000 attempts by 200 users"],
         foot="0 server errors; k6 on one laptop, service tested in isolation."),
    dict(slug="dfilterforge", name="DFilterForge", start="2026-08-31",
         desc="An LLM writes Wireshark display filters; pinned tshark catches the ones that run but select the wrong frames.",
         big="35 / 75", label=["failed answers repaired in one turn,", "shown the frames that disprove them"],
         foot="21 / 75 when told only “incorrect”, 4 / 75 when asked again."),
]

W, H = 880, 430
HORIZON = 364
X0, X1 = 46, 834

C = dict(
    top="#070a0e", low="#111822", ground="#090c10", line="#334050", star="#f4efe6",
    name="#dfe4e8", note="#a3acb6", small="#8e98a3", faint="#5f6a77", dawn="#e39e5b", thread="#6f7f93",
)

SERIF = lambda w=400: face("serif", w)  # noqa: E731
KAI = face("kai")


def x_of(d: dt.date) -> float:
    return X0 + (X1 - X0) * (d - START).days / (END - START).days


def appear(x: float) -> float:
    """Stars light up in date order, left to right."""
    return 0.4 + 4.2 * (x - X0) / (X1 - X0)


def add_months(d: dt.date, n: int) -> dt.date:
    y, m = divmod(d.month - 1 + n, 12)
    return d.replace(year=d.year + y, month=m + 1, day=1)


def sky() -> str:
    assert START <= NOW <= END, f"NOW ({NOW}) must fall inside the sky ({START} to {END})"
    c = Canvas("d")
    rnd = random.Random(2099)
    b = []
    defs = (
        f'<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["top"]}"/>'
        f'<stop offset="1" stop-color="{C["low"]}"/></linearGradient>'
        f'<radialGradient id="dawn" cx="{W}" cy="{HORIZON + 30}" r="640" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{C["dawn"]}" stop-opacity=".7"/>'
        f'<stop offset=".28" stop-color="#b8734a" stop-opacity=".26"/>'
        f'<stop offset=".62" stop-color="#3a4a60" stop-opacity=".12"/>'
        f'<stop offset="1" stop-color="#3a4a60" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="rim"><stop offset="0" stop-color="#ffc58a" stop-opacity=".55"/>'
        f'<stop offset=".45" stop-color="{C["dawn"]}" stop-opacity=".2"/><stop offset="1" stop-color="{C["dawn"]}" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glow"><stop offset="0" stop-color="#fff6e6" stop-opacity=".55"/>'
        '<stop offset=".4" stop-color="#ffd9a8" stop-opacity=".16"/><stop offset="1" stop-color="#ffd9a8" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="card"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
    )
    b.append('<g clip-path="url(#card)">')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#night)"/>')
    b.append(f'<rect class="dawn" width="{W}" height="{HORIZON + 1}" fill="url(#dawn)"/>')
    b.append(f'<ellipse class="dawn" cx="{W - 30}" cy="{HORIZON}" rx="430" ry="96" fill="url(#rim)"/>')

    # background stars: thick in the night on the left, thinning toward the dawn
    for _ in range(150):
        x = rnd.uniform(6, W - 6)
        y = rnd.uniform(8, HORIZON - 14)
        dawnness = x / W
        if rnd.random() < dawnness * 0.85:
            continue
        r = rnd.choice((0.5, 0.6, 0.7, 0.8, 1.0))
        op = rnd.uniform(0.18, 0.55) * (1 - 0.6 * dawnness)
        b.append(f'<circle cx="{num(x, 1)}" cy="{num(y, 1)}" r="{r}" fill="#cfd6dd" opacity="{num(op)}"/>')

    pos = {}
    for name, start, y, side, key in STARS:
        d = dt.date.fromisoformat(start)
        assert START <= d <= END, f"{name} began {d}, outside the sky ({START} to {END}); move START or END"
        pos[name] = (x_of(d), y)

    # threads: faint lines through the stars of one line of work, in date order
    for label, names in THREADS:
        pts = [pos[n] for n in names]
        d = "M" + "L".join(f"{num(x)} {num(y)}" for x, y in pts)
        t = appear(max(p[0] for p in pts)) + 0.5
        b.append(f'<path class="ln" style="animation-delay:{num(t)}s" d="{d}" fill="none" stroke="{C["thread"]}" stroke-width="1" stroke-opacity=".42"/>')

    # the stars, with names; the brightest four carry the number they are known for
    for name, start, y, side, key in STARS:
        x, _ = pos[name]
        t = appear(x)
        grp = [f'<g class="st" style="animation-delay:{num(t)}s">']
        if key:
            grp.append(f'<circle cx="{num(x)}" cy="{y}" r="16" fill="url(#glow)"/>')
            grp.append(f'<circle cx="{num(x)}" cy="{y}" r="3.1" fill="{C["star"]}"/>')
            tx = x + 12 if side == "r" else x - 12
            anchor = "start" if side == "r" else "end"
            grp.append(c.text(SERIF(500), name, tx, y + 4.5, 13.5, fill=C["name"], anchor=anchor))
            grp.append(c.text(SERIF(400), key, tx, y + 21, 11.5, fill=C["note"], anchor=anchor))
        else:
            grp.append(f'<circle cx="{num(x)}" cy="{y}" r="1.9" fill="{C["star"]}" opacity=".8"/>')
            tx = x + 8 if side == "r" else x - 8
            anchor = "start" if side == "r" else "end"
            grp.append(c.text(SERIF(400), name, tx, y + 4, 11.5, fill=C["small"], anchor=anchor))
        grp.append("</g>")
        b.append("".join(grp))

    # ground: the horizon, months, the day the blog began, and now
    b.append(f'<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="{C["ground"]}"/>')
    b.append(f'<path d="M0 {HORIZON + .5}H{W}" stroke="{C["line"]}"/>')
    month = START
    while month <= END:
        x = x_of(month)
        b.append(f'<path d="M{num(x)} {HORIZON}v4" stroke="{C["line"]}"/>')
        month = add_months(month, 1)
    labels = [add_months(START, n) for n in range(0, 13, 3)]
    labels = [d for d in labels if d <= END]
    for i, d in enumerate(labels):
        text = d.strftime("%b %Y") if i in (0, len(labels) - 1) else d.strftime("%b")
        b.append(c.text(SERIF(400), text, x_of(d), HORIZON + 22, 11.5, fill=C["faint"], anchor="start" if i == 0 else "middle"))
    blog_in_sky = START <= BLOG_START <= END
    if blog_in_sky:
        bx = x_of(BLOG_START)
        b.append(f'<path d="M{num(bx)} {HORIZON - 5}l4 5l-4 5l-4 -5z" fill="{C["note"]}"/>')
        b.append(c.text(SERIF(400), "the blog begins", bx, HORIZON + 40, 11.5, fill=C["faint"], anchor="middle"))

    nx = x_of(NOW)
    b.append(
        f'<g class="now" style="animation-delay:{num(appear(nx))}s">'
        f'<circle class="pulse" cx="{num(nx)}" cy="{HORIZON - 9}" r="22" fill="url(#glow)"/>'
        f'<circle cx="{num(nx)}" cy="{HORIZON - 9}" r="3.4" fill="#fff4e2"/>'
        + c.text(SERIF(400), "now", nx, HORIZON - 26, 11.5, fill="#f0c9a0", anchor="middle")
        + "</g>"
    )

    # title, top right, where the light is coming from
    tx = 604
    b.append(c.text(KAI, "缉熙", tx, 66, 30, fill="#efe9df"))
    b.append(c.text(SERIF(500), "Dawning", tx + 70, 64, 27, fill="#efe9df", tracking=0.01))
    b.append(c.text(SERIF(400), "Projects placed at the month", tx, 94, 13, fill=C["note"]))
    b.append(c.text(SERIF(400), "each one began. The sky brightens", tx, 112, 13, fill=C["note"]))
    b.append(c.text(SERIF(400), "toward now.", tx, 130, 13, fill=C["note"]))
    b.append("</g>")
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="none" stroke="#252d36"/>')

    style = (
        ".dawn{animation:dawn 5.4s cubic-bezier(.4,0,.2,1) .2s both}@keyframes dawn{from{opacity:0}to{opacity:1}}"
        ".st,.now{animation:on .9s ease-out both}@keyframes on{from{opacity:0}to{opacity:1}}"
        ".ln{animation:on 1.2s ease-out both}"
        ".pulse{transform-box:fill-box;transform-origin:50% 50%;animation:pulse 4.2s ease-in-out 5.2s infinite}"
        "@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.55;transform:scale(.78)}}"
        "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
    )
    # read aloud in date order, the blog's start among the stars; "35 / 75" is spoken as "35 of 75"
    events = [(dt.date.fromisoformat(s), f"{n} ({k.replace(' / ', ' of ')})" if k else n) for n, s, _, _, k in STARS]
    if blog_in_sky:
        events.append((BLOG_START, f"the blog begins in {BLOG_START:%B}"))
    events.sort(key=lambda e: e[0])
    desc = (
        f"A night sky over the year from {START:%B %Y} to {END:%B %Y}, brightening toward dawn at the right edge, which is now. "
        f"Each project is a star at the month its repository began: {'; '.join(t for _, t in events)}. "
        "Faint lines join three threads of work: retrieval, agents and evaluation, and backend systems."
    )
    return svg_doc(W, H, "".join(b), c, title="缉熙 Dawning: a year of projects", desc=desc, style=style, extra_defs=defs)


def wrap(c: Canvas, f, text: str, size: float, width: float) -> list[str]:
    lines, cur = [], ""
    for word in text.split(" "):
        trial = f"{cur} {word}".strip()
        if cur and c.width(f, trial, size) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur] if cur else lines


def card(spec: dict) -> str:
    c = Canvas("k")
    CW, CH, PAD = 420, 236, 24
    d = dt.date.fromisoformat(spec["start"])
    t = (d - START).days / (END - START).days  # 0 at the left of the sky, 1 at the right
    rnd = random.Random(spec["slug"])
    defs = (
        f'<linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["top"]}"/>'
        f'<stop offset="1" stop-color="{C["low"]}"/></linearGradient>'
        f'<radialGradient id="w" cx="{CW}" cy="{CH + 20}" r="{num(260 + 160 * t)}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{C["dawn"]}" stop-opacity="{num(0.12 + 0.6 * t)}"/>'
        f'<stop offset=".45" stop-color="#b8734a" stop-opacity="{num(0.05 + 0.2 * t)}"/>'
        f'<stop offset="1" stop-color="#3a4a60" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="g"><stop offset="0" stop-color="#fff6e6" stop-opacity=".55"/>'
        '<stop offset=".4" stop-color="#ffd9a8" stop-opacity=".16"/><stop offset="1" stop-color="#ffd9a8" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="r"><rect width="{CW}" height="{CH}" rx="10"/></clipPath>'
    )
    b = ['<g clip-path="url(#r)">', f'<rect width="{CW}" height="{CH}" fill="url(#n)"/>',
         f'<rect width="{CW}" height="{CH}" fill="url(#w)"/>']
    for _ in range(9):
        # a few faint stars, kept clear of the text
        x, y = rnd.uniform(250, CW - 10), rnd.uniform(8, 50)
        b.append(f'<circle cx="{num(x, 1)}" cy="{num(y, 1)}" r="{rnd.choice((0.5, 0.6, 0.8))}" fill="#cfd6dd" opacity="{num(rnd.uniform(.15, .45))}"/>')
    b.append("</g>")
    b.append(f'<rect x=".5" y=".5" width="{CW - 1}" height="{CH - 1}" rx="10" fill="none" stroke="#252d36"/>')

    s4, s5 = SERIF(400), SERIF(500)
    b.append(f'<circle cx="{PAD + 3}" cy="29" r="11" fill="url(#g)"/><circle cx="{PAD + 3}" cy="29" r="2.7" fill="{C["star"]}"/>')
    b.append(c.text(s4, d.strftime("%B %Y"), PAD + 16, 33.5, 12, fill=C["note"]))
    b.append(c.text(s5, spec["name"], PAD, 70, 23, fill="#efe9df"))
    desc = wrap(c, s4, spec["desc"], 13, CW - 2 * PAD)
    assert len(desc) <= 2, f'{spec["slug"]}: description wraps to {len(desc)} lines; shorten it'
    for i, line in enumerate(desc):
        b.append(c.text(s4, line, PAD, 94 + i * 18, 13, fill=C["note"]))
    big_w = c.width(s5, spec["big"], 38)
    b.append(c.text(s5, spec["big"], PAD, 176, 38, fill=C["star"]))
    lx = PAD + big_w + 14
    for i, line in enumerate(spec["label"]):
        assert lx + c.width(s4, line, 12.5) <= CW - PAD, f'{spec["slug"]}: label too wide: {line}'
        b.append(c.text(s4, line, lx, 158 + i * 17, 12.5, fill=C["note"]))
    assert c.width(s4, spec["foot"], 12) <= CW - 2 * PAD, f'{spec["slug"]}: footnote too wide'
    b.append(c.text(s4, spec["foot"], PAD, 211, 12, fill="#7d8894"))
    desc_text = f'{spec["name"]}, begun {d.strftime("%B %Y")}. {spec["desc"]} {spec["big"]} {" ".join(spec["label"])}. {spec["foot"]}'
    return svg_doc(CW, CH, "".join(b), c, title=spec["name"], desc=desc_text, extra_defs=defs)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"sky.svg": sky()}
    files.update({f"card-{s['slug']}.svg": card(s) for s in CARDS})
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"assets/{name:28s} {len(svg.encode('utf-8')) / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
