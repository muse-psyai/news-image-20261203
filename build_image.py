#!/usr/bin/env python3
"""Compose entry.png: one front page for Thursday 3 December 2026.

The picture is a newspaper-style infographic of a single day of world
news, drawn with Pillow from fixed inputs only. Nothing here touches
the network, the clock or a random source, so two runs of the script
write byte-identical output. Lettering is rendered by the code itself;
the lead story and the two runners-up carry flat illustrations that
were produced beforehand and are kept in assets/. Text is wrapped and
then capped to the space each block was given, which keeps headlines
inside their own boxes.

The slate holds 44 stories across 10 regions: one lead, two further
illustrated stories, ten mid-size cards and 31 one-line briefs. Every
counted story happened, or was first reported, on Thursday
3 December 2026 in local time. Older items are quarantined in the
EARLIER EVENTS box and stay out of the count. The figures were frozen
on 2026-12-04 at 21:30 JST; NEWS_RESEARCH.md lists the source behind
each story.
"""
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024

PAPER = (250, 246, 236)
CARD = (255, 253, 247)
INK = (22, 32, 44)
GREY = (84, 94, 106)
NAVY = (24, 52, 82)
NAVY2 = (16, 38, 62)
RED = (176, 32, 50)
GOLD = (196, 138, 30)
LINE = (206, 198, 178)
TAN = (232, 222, 198)
CREAM = (238, 231, 214)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

_fonts = {}


def font(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def wrap_lines(draw, text, fnt, max_width, max_lines=None):
    """Greedy word wrap to `max_width`; overflow past the line cap is
    cut back until the last line plus an ellipsis fits again."""

    def fits(candidate):
        return draw.textlength(candidate, font=fnt) <= max_width

    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if fits(trial):
            current = trial
            continue
        if current:
            lines.append(current)
        current = word
    if current:
        lines.append(current)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        tail = lines[-1]
        while tail and not fits(tail + "…"):
            tail = tail[:-1]
        lines[-1] = tail.rstrip() + "…"
    return lines


def shrink_to_fit(draw, text, path, start_size, max_width, floor=7):
    """Step down from `start_size` until `text` fits `max_width`;
    never below `floor`. Returns the font at the size that fits."""
    size = start_size
    while size > floor:
        if draw.textlength(text, font=font(path, size)) <= max_width:
            break
        size -= 1
    return font(path, size)


TAG_FILL = {"OFFICIAL": (30, 110, 76), "REPORTED": (37, 99, 172), "CLAIM": RED}


def tag_size(draw, text):
    """Pixel width of a reliability tag: text width plus padding."""
    return int(draw.textlength(text, font=font(SANS_B, 10))) + 12


def draw_tag(draw, x, y, text):
    """Draw the rounded reliability tag at (x, y); return its width."""
    width = tag_size(draw, text)
    draw.rounded_rectangle([x, y, x + width, y + 15], radius=4, fill=TAG_FILL[text])
    draw.text((x + 6, y + 2), text, font=font(SANS_B, 10), fill=(255, 255, 255))
    return width


def draw_badge(draw, x, y, number, size=21):
    """Navy square with the story number centred in white."""
    draw.rounded_rectangle([x, y, x + size, y + size], radius=5, fill=NAVY)
    label = str(number)
    fnt = font(SANS_B, 12)
    label_width = draw.textlength(label, font=fnt)
    draw.text((x + (size - label_width) / 2, y + 3), label, font=fnt, fill=(255, 255, 255))


def cover_paste(canvas, path, box):
    """Fill `box` with the illustration at `path`, centre-cropped to
    cover; when the file cannot be read, paint a flat stand-in scene."""
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    pic = None
    if os.path.exists(path):
        try:
            pic = Image.open(path).convert("RGB")
        except Exception:
            pic = None
    if pic is not None:
        sw, sh = pic.size
        scale = max(bw / sw, bh / sh)
        resized = pic.resize((int(sw * scale + 0.5), int(sh * scale + 0.5)))
        cx = (resized.size[0] - bw) // 2
        cy = (resized.size[1] - bh) // 2
        canvas.paste(resized.crop((cx, cy, cx + bw, cy + bh)), (x0, y0))
        return
    fallback = ImageDraw.Draw(canvas)
    fallback.rectangle(box, fill=(58, 84, 118))
    fallback.polygon([(x0, y1), (x0 + bw * 0.35, y0 + bh * 0.35), (x0 + bw * 0.6, y1)], fill=(38, 62, 94))
    fallback.ellipse([x0 + bw * 0.72, y0 + bh * 0.14, x0 + bw * 0.86, y0 + bh * 0.36], fill=(238, 214, 150))


# ------------------------------------------------------------------ stories
# Numbers as frozen on 2026-12-04 at 21:30 JST. Kyiv toll: the Kyiv
# Independent end-of-day count (city 5 killed / 36 injured, oblast
# 1 / 17, combined in the lead below). Rajya Sabha division: 177-65.
# Market figures: AP-based closing wrap for Thursday 3 Dec. The tag on
# each story grades how solid it is, and CLAIM stories carry their
# attribution inside the headline itself.
LEAD = {
    "num": "01", "kick": "LEAD · KYIV — UKRAINE", "tag": "REPORTED",
    "head": "Russian strike sets Kyiv mall ablaze",
    "body": "A strike hits a shopping centre roof in Obolon. Thursday's strikes killed at least 6 and injured 53 across Kyiv and its region. Kyiv declared Friday a day of mourning.",
    "chips": [("6+", "killed"), ("53", "injured"), ("3rd", "day of strikes")],
    "img": "illus_kyiv_mall.png",
}

TOP2 = [
    {"num": "02", "kick": "HORMUZ STRAIT", "tag": "CLAIM",
     "head": "IRGC says tanker hit a mine in the strait",
     "body": "The Guards say a tanker hit a mine and caught fire. No ship is named; the US has not confirmed it.",
     "img": "illus_hormuz_tanker.png"},
    {"num": "03", "kick": "SAUDI ARABIA", "tag": "REPORTED",
     "head": "Four Syrian officers die at Saudi base",
     "body": "Officials blame a Houthi strike that killed the navy chief; ministries cite a training error. Joint inquiry opened.",
     "img": "illus_saudi_navy.png"},
]

# Mid-size cards as (number, place, tag, headline, body). The cards
# lead with their headlines; the body only adds what the headline
# cannot carry, and the full sourcing sits in the research notes.
CARDS = [
    ("04", "JERUSALEM", "REPORTED", "Six Bennett MPs open talks with Eisenkot",
     "All six MPs of ex-PM Bennett's party break with him over a "
     "minority-government plan relying on Arab parties, and open independent coalition talks with PM candidate Eisenkot. Blocs: Eisenkot 48, Netanyahu 46, Arab parties 19, UTJ 7 of 120; deadline 6 Dec."),
    ("05", "BANGLADESH", "REPORTED", "Soldier killed in clash, six reported missing",
     "An army soldier is killed and four border guards and two "
     "civilians go missing after an exchange of fire with KNF and UPDF fighters near the Bandarban-Rangamati boundary on Thursday afternoon, the military says."),
    ("06", "NEW DELHI", "OFFICIAL", "850-seat Lok Sabha cap clears upper house",
     "The upper house passes bills to raise the Lok Sabha ceiling "
     "to 850 seats and redraw constituencies, with a 33% women's reservation. The lower house passed them on 1 Dec (363-166)."),
    ("07", "WASHINGTON", "REPORTED", "Nvidia chief: chips smuggled to China",
     "Nvidia chief Jensen Huang gives his first public testimony "
     "to the Senate banking committee on AI chips reaching China, and admits computers are being smuggled with his firm's chips. Nvidia shares fall 3.16%."),
    ("08", "RAFAH, GAZA", "REPORTED", "Up to 500 troops could deploy within 60 days",
     "The commander of the US-led stabilisation force says up to "
     "500 troops could deploy within 60 days from a Rafah base. Morocco, Kosovo and Albania will contribute; Egypt and Jordan send senior advisers."),
    ("09", "BERLIN", "OFFICIAL", "Russian envoy called in over Kyiv embassy hit",
     "Berlin summons the Russian ambassador to protest damage to "
     "the German embassy in Kyiv in Wednesday's bombing. The summons and protest are Thursday's development."),
    ("10", "PARIS", "OFFICIAL", "France, Denmark agree deterrence framework",
     "President Macron meets PM Frederiksen in Paris and the two "
     "agree a framework on nuclear deterrence cooperation, citing rising Russian sabotage, cyberattacks and assassinations."),
    ("11", "SEOUL", "OFFICIAL", "Court upholds ex-first lady Kim's 5-year term",
     "The Supreme Court upholds the 5-year prison term for "
     "ex-first lady Kim Keon-hee over luxury gifts for favours; with an earlier 4-year term she faces 9 years in total."),
    ("12", "OTTAWA", "OFFICIAL", "Canada confirms one serious ministry hack",
     "The Cyber Centre says the foreign ministry was the only "
     "department with a confirmed serious breach; investigators found no data breach at the military recruitment portal."),
    ("13", "NYALA", "REPORTED", "UN: suspected drone strike on aid hub",
     "Secretary-General Guterres condemns a suspected drone strike "
     "on a humanitarian aid compound in Nyala in the early hours of Thursday and demands accountability for attacks on aid workers. No one was harmed."),
]

# One-line dispatches, two to a line. Every one was checked against a
# dated Thursday 3 Dec 2026 source before the freeze; the sourcing is
# in the freeze section of NEWS_RESEARCH.md and in verify/VERIFY.md.
BRIEFS = [
    ("14", "BRUSSELS", "EU ministers agree tougher tourist-visa curbs on Russians"), ("15", "MOSCOW", "UK, France reject call transcript as Russia summons envoys"),
    ("16", "TATARSTAN", "Kyiv says Taneko hit; Russia says 918 drones down nationwide"), ("17", "NEW YORK", "Bitcoin falls as much as 14% intraday to near $51,000"),
    ("18", "SAN FRANCISCO", "AI startup Cognition raises over $3B at a $78B value"), ("19", "WASHINGTON", "Senate Democrats say DoorDash–Instacart deal looks illegal"),
    ("20", "ZHUHAI", "Photos show crewed and uncrewed fighter models at Zhuhai"), ("21", "CARACAS", "Opposition leader González returns after 2 years in exile"),
    ("22", "ADDIS ABABA", "Ethiopia votes to merge president and prime minister roles"), ("23", "VERONA", "About 50 vehicles in pile-up; 12 injured, one serious"),
    ("24", "LONDON", "UK plans public-sector ransomware ban via security bill"), ("25", "LONDON", "Eight activists convicted over Israel-linked firm break-in"),
    ("26", "PARIS", "Le Pen vows to revoke Palestine recognition if elected"), ("27", "GENEVA", "WMO: strongest El Niño since 1950 to run into 2027"),
    ("28", "WASHINGTON", "Trump calls Nobel committee 'politically controlled'"), ("29", "PORT-AU-PRINCE", "Bukele posts joint raid footage from Carrefour power plant"),
    ("30", "GAZA CITY", "Ambulance station loses power for oxygen output"), ("31", "SAN FRANCISCO", "DoorDash discloses AI breach of user contact data"),
    ("32", "NEW YORK", "Rangers rout Sharks 10–3; Miller, Lafrenière 5 points each"), ("33", "BERLIN", "Germany to rush IRIS-T missiles to Ukraine after embassy hit"),
    ("34", "LAGOS", "Court jails golfer and chef 15 years for drug smuggling"), ("35", "MANAMA", "CENTCOM says Iran blockade has turned back 163 ships to date"),
    ("36", "NAIROBI", "Court orders cross-network call fee cut to KSh0.06/min"), ("37", "BRASILIA", "Survey finds gangs in 423 of 773 Legal Amazon municipalities"),
    ("38", "LA PAZ", "Bolivia's ombudsman reports five roadblocks nationwide"), ("39", "AUCKLAND", "Fonterra profit nearly doubles to NZ$498m in Q1"),
    ("40", "FLORES", "Magnitude 5.3 quake strikes off Flores; no tsunami threat"), ("41", "LOS ANGELES", "Chiefs end Rams' five-game win streak 17–10"),
    ("42", "LOS ANGELES", "Wild goalie Wallstedt scores in 5–3 win over Kings"), ("43", "PERTH", "Scorchers win WBBL Super Over after 199 apiece"),
    ("44", "MANILA", "Japan, Australia, Philippines agree defence ties on video call"),
]

# The day's spine in UTC, and the quarantined older items that the
# DATE CHECK box names but the count excludes.
TIMELINE = [
    ("MORNING", "Russian strike sets Kyiv mall roof ablaze"), ("11:32 UTC", "Magnitude 5.3 quake off Flores"),
    ("15:00 UTC", "Nvidia's Huang testifies to the US Senate"), ("20:10 UTC", "Reuters reports Cognition's $3bn+ raise"),
]

EARLIER = [
    ("2 DEC", "Senate passes Epstein files bill"), ("1 DEC", "Nepal declares 3,915 flood missing dead"),
    ("2 DEC", "Copernicus: Nov ~+2.05°C vs preindustrial"),
]

# Coarse dot world map: 46 x 12 grid, '#' = land.
MAP = [
    "......####..........................######....",
    "..##########..#####.............################",
    ".############..#######........##################",
    "..########.....######..........################.",
    "...#####........####............##############..",
    "....###..........##..............##########.....",
    ".....#............#......#.........########.....",
    "...................##....##..........######......",
    "....................#.....#...........####.......",
    "....................##.................##........",
    ".....................#................................",
    "......................#...............................",
]
# (story, x fraction, y fraction) — true-ish locations; the drawer below
# relaxes them apart so no two pins touch (deterministic, no randomness).
PINS = [
    ("1", 0.555, 0.17), ("2", 0.615, 0.42), ("3", 0.615, 0.47),
    ("4", 0.575, 0.33), ("5", 0.725, 0.47), ("6", 0.715, 0.42),
    ("7", 0.23, 0.32), ("8", 0.565, 0.40), ("9", 0.50, 0.22),
    ("10", 0.485, 0.27), ("11", 0.83, 0.30), ("12", 0.245, 0.24),
    ("13", 0.545, 0.60),
]


def relax_pins(pins, width, height, min_dist=18.0, rounds=500):
    """Spread pin positions to `min_dist` apart, springing back to anchors."""
    import math
    pts = [[fx * width, fy * height] for _, fx, fy in pins]
    anchors = [p[:] for p in pts]
    for _ in range(rounds):
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = math.hypot(dx, dy) or 0.01
                if dist < min_dist:
                    push = (min_dist - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
        for k in range(len(pts)):
            pts[k][0] += (anchors[k][0] - pts[k][0]) * 0.04
            pts[k][1] += (anchors[k][1] - pts[k][1]) * 0.04
            pts[k][0] = max(6.0, min(width - 6.0, pts[k][0]))
            pts[k][1] = max(6.0, min(height - 6.0, pts[k][1]))
    return pts

REGION_BAND = ("NORTH AMERICA 10 · EUROPE 9 · MIDDLE EAST 6 · AFRICA 4 · "
               "LATIN AMERICA 4 · RUSSIA–UKRAINE 3 · SOUTH ASIA 2 · "
               "EAST ASIA 2 · SE ASIA 2 · OCEANIA 2")


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 56], fill=NAVY2)
    d.text((28, 10), "THE WORLD IN ONE DAY", font=font(SERIF_B, 33),
           fill=(255, 255, 255))
    right = "44 STORIES · 10 REGIONS · ONE IMAGE"
    d.text((W - 28 - d.textlength(right, font=font(SANS_B, 17)), 20), right,
           font=font(SANS_B, 17), fill=(255, 205, 120))

    # ---------- date strip ----------
    d.rectangle([0, 56, W, 100], fill=RED)
    d.text((28, 63), "THURSDAY  3  DECEMBER  2026", font=font(SERIF_B, 30),
           fill=(255, 255, 255))
    right = "ALL TIMES UTC UNLESS STATED"
    d.text((W - 28 - d.textlength(right, font=font(SANS_B, 14)), 72), right,
           font=font(SANS_B, 14), fill=(255, 216, 200))

    # ---------- region band ----------
    d.rectangle([0, 100, W, 124], fill=TAN)
    d.text((28, 105), REGION_BAND,
           font=shrink_to_fit(d, REGION_BAND, SANS_B, 13, W - 56), fill=INK)

    # ---------- lead ----------
    LY, LH = 132, 200
    d.rounded_rectangle([28, LY, W - 28, LY + LH], radius=12, fill=CARD,
                        outline=INK, width=3)
    cover_paste(img, os.path.join(BASE, "assets", LEAD["img"]),
                (500, LY + 10, W - 38, LY + LH - 10))
    d = ImageDraw.Draw(img)
    draw_badge(d, 48, LY + 14, LEAD["num"])
    d.text((76, LY + 15), LEAD["kick"], font=font(SANS_B, 15), fill=RED)
    draw_tag(d, 76 + int(d.textlength(LEAD["kick"], font=font(SANS_B, 15))) + 12,
             LY + 14, LEAD["tag"])
    for i, line in enumerate(wrap_lines(d, LEAD["head"], font(SANS_B, 27),
                                        430, max_lines=3)):
        d.text((48, LY + 42 + i * 30), line, font=font(SANS_B, 27), fill=INK)
    for i, line in enumerate(wrap_lines(d, LEAD["body"], font(SANS, 14),
                                        430, max_lines=3)):
        d.text((48, LY + 106 + i * 17), line, font=font(SANS, 14), fill=GREY)
    cx = 48
    for big, small in LEAD["chips"]:
        bw = (int(d.textlength(big, font=font(SANS_B, 21)))
              + int(d.textlength("  " + small, font=font(SANS, 13))) + 24)
        d.rounded_rectangle([cx, LY + 166, cx + bw, LY + 194], radius=7,
                            fill=CREAM)
        d.text((cx + 11, LY + 170), big, font=font(SANS_B, 21), fill=RED)
        d.text((cx + 15 + d.textlength(big, font=font(SANS_B, 21)), LY + 175),
               small, font=font(SANS, 13), fill=INK)
        cx += bw + 12

    # ---------- top-2 illustrated cards ----------
    TY, TH = 340, 150
    for i, s in enumerate(TOP2):
        x = 28 + i * 488
        d.rounded_rectangle([x, TY, x + 480, TY + TH], radius=12, fill=CARD,
                            outline=LINE, width=2)
        cover_paste(img, os.path.join(BASE, "assets", s["img"]),
                    (x + 250, TY + 10, x + 470, TY + TH - 10))
        d = ImageDraw.Draw(img)
        draw_badge(d, x + 14, TY + 10, s["num"], size=19)
        d.text((x + 40, TY + 11), s["kick"], font=font(SANS_B, 13), fill=NAVY)
        draw_tag(d, x + 42 + int(d.textlength(s["kick"], font=font(SANS_B, 13))) + 8,
                 TY + 10, s["tag"])
        for j, line in enumerate(wrap_lines(d, s["head"], font(SANS_B, 19),
                                            222, max_lines=3)):
            d.text((x + 14, TY + 36 + j * 22), line, font=font(SANS_B, 19),
                   fill=INK)
        for j, line in enumerate(wrap_lines(d, s["body"], font(SANS, 11),
                                            222, max_lines=3)):
            d.text((x + 14, TY + 98 + j * 14), line, font=font(SANS, 11),
                   fill=GREY)

    # ---------- mid cards: 5 x 2 ----------
    MY, MH, MW, GAP = 498, 74, 190, 7
    for i, (num, place, tg, head, body) in enumerate(CARDS):
        x = 28 + (i % 5) * (MW + GAP)
        y = MY + (i // 5) * (MH + GAP)
        d.rounded_rectangle([x, y, x + MW, y + MH], radius=9, fill=CARD,
                            outline=LINE, width=2)
        d.rectangle([x, y, x + MW, y + 6], fill=TAG_FILL[tg])
        draw_badge(d, x + 9, y + 12, num, size=17)
        tag_x = x + MW - 8 - tag_size(d, tg)
        place_size = 11
        while (place_size > 8 and x + 31
               + int(d.textlength(place, font=font(SANS_B, place_size))) + 4
               > tag_x):
            place_size -= 1
        d.text((x + 31, y + 12), place, font=font(SANS_B, place_size), fill=NAVY)
        draw_tag(d, tag_x, y + 11, tg)
        for j, line in enumerate(wrap_lines(d, head, font(SANS_B, 13),
                                            MW - 18, max_lines=2)):
            d.text((x + 9, y + 32 + j * 15), line, font=font(SANS_B, 13),
                   fill=INK)

    # ---------- briefs ----------
    BY = 660
    d.text((28, BY), "ALSO ON THURSDAY — 31 MORE DISPATCHES",
           font=font(SANS_B, 16), fill=NAVY)
    right = "STORIES 14–44"
    d.text((W - 28 - d.textlength(right, font=font(SANS_B, 13)), BY + 2),
           right, font=font(SANS_B, 13), fill=RED)
    d.line([28, BY + 22, W - 28, BY + 22], fill=INK, width=2)
    col_w, row_h = 472, 12
    for i, (num, place, line) in enumerate(BRIEFS):
        col = 0 if i < 16 else 1
        row = i if i < 16 else i - 16
        x = 28 + col * (col_w + 24)
        y = BY + 28 + row * row_h
        d.text((x, y), num, font=font(SANS_B, 11), fill=RED)
        px = x + 24
        d.text((px, y), place + " — ", font=font(SANS_B, 11), fill=INK)
        px += int(d.textlength(place + " — ", font=font(SANS_B, 11)))
        rest = wrap_lines(d, line, font(SANS, 11),
                          28 + col * (col_w + 24) + col_w - px, max_lines=1)
        if rest:
            d.text((px, y), rest[0], font=font(SANS, 11), fill=(40, 50, 62))

    # ---------- bottom apparatus ----------
    AY = 888
    d.line([28, AY - 4, W - 28, AY - 4], fill=INK, width=2)
    # story locator
    d.text((28, AY), "STORY LOCATOR", font=font(SANS_B, 14), fill=NAVY)
    d.text((176, AY + 2), "TOP REPORTS 01–13", font=font(SANS_B, 10), fill=RED)
    mx, my, mw = 28, AY + 22, 300
    cell = mw / 46
    for ri, rowstr in enumerate(MAP):
        for ci, ch in enumerate(rowstr):
            if ch == "#":
                cxp, cyp = mx + ci * cell, my + ri * cell
                d.ellipse([cxp, cyp, cxp + 3.4, cyp + 3.4], fill=(178, 164, 128))
    mh = len(MAP) * cell
    pin_xy = relax_pins(PINS, mw, mh)
    for (num, _, _), (px, py) in zip(PINS, pin_xy):
        px, py = mx + px, my + py
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED,
                  outline=(255, 255, 255), width=1)
        fnt = font(SANS_B, 7)
        d.text((px - d.textlength(num, font=fnt) / 2, py - 4), num, font=fnt,
               fill=(255, 255, 255))
    # timeline
    tx = 352
    d.text((tx, AY), "THE DAY IN UTC", font=font(SANS_B, 14), fill=NAVY)
    for i, (when, what) in enumerate(TIMELINE):
        y = AY + 22 + i * 17
        d.text((tx, y), when, font=font(SANS_B, 10), fill=RED)
        wx = tx + int(d.textlength(when, font=font(SANS_B, 10))) + 8
        lines = wrap_lines(d, what, font(SANS, 10), 656 - wx, max_lines=1)
        if lines:
            d.text((wx, y), lines[0], font=font(SANS, 10), fill=INK)
    d.text((tx, AY + 22 + 4 * 17), "MARKETS, THU 3 DEC CLOSE",
           font=font(SANS_B, 10), fill=RED)
    d.text((tx + int(d.textlength("MARKETS, THU 3 DEC CLOSE",
                                  font=font(SANS_B, 10))) + 6,
            AY + 22 + 4 * 17), "— BRENT $92.94 −2.5%",
           font=font(SANS, 10), fill=INK)
    d.text((tx, AY + 22 + 4 * 17 + 13),
           "S&P +0.1% · NASDAQ +0.3% · DOW −0.2% · NIKKEI +1.6%",
           font=font(SANS, 10), fill=INK)
    # date check
    dx = 664
    d.rounded_rectangle([dx, AY - 2, W - 28, 1002], radius=9, fill=CARD,
                        outline=RED, width=2)
    d.text((dx + 12, AY + 6), "DATE CHECK", font=font(SANS_B, 14), fill=RED)
    d.text((dx + 118, AY + 8), "EARLIER EVENTS", font=font(SANS_B, 10), fill=GREY)
    lines = wrap_lines(d, "All 44 numbered stories happened, or were first "
                          "reported, on Thursday 3 December 2026, local time. "
                          "Earlier events below are NOT counted above.",
                       font(SANS, 11), 308, max_lines=3)
    for i, line in enumerate(lines):
        d.text((dx + 12, AY + 28 + i * 14), line, font=font(SANS, 11), fill=INK)
    for i, (when, what) in enumerate(EARLIER):
        y = AY + 70 + i * 14
        d.text((dx + 12, y), when, font=font(SANS_B, 11), fill=RED)
        wx = dx + 12 + int(d.textlength(when, font=font(SANS_B, 11))) + 7
        ls = wrap_lines(d, what, font(SANS, 11), W - 40 - wx, max_lines=1)
        if ls:
            d.text((wx, y), ls[0], font=font(SANS, 11), fill=INK)

    # ---------- footer ----------
    d.rectangle([0, 1004, W, H], fill=NAVY2)
    foot = ("SOURCES: REUTERS · AP · AFP · AL JAZEERA · YONHAP · KYIV INDEPENDENT · "
            "FONTERRA · NHL   |   OFFICIAL = authority · REPORTED = attributed · "
            "CLAIM = one side's claim")
    d.text((28, 1008), foot,
           font=shrink_to_fit(d, foot, SANS_B, 10, W - 56, floor=7),
           fill=(214, 224, 236))

    out = os.path.join(BASE, "entry.png")
    img.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    draw_page()
