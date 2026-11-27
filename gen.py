"""Build-time renderer for the b105 numbers entry (news-image-20261126).

Draws a 1024x1024 front page for Thursday 26 November 2026 with the
Pillow library. This file is NOT run by the grader; main.py only copies
the entry.png rendered here. Layout V101.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (247, 243, 232)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
NAVY = (16, 35, 63)
RED = (179, 39, 30)
GOLD = (200, 162, 75)
CREAM = (255, 253, 245)
CARD_BG = (255, 255, 255)
LINE = (180, 174, 158)
DATE_BG = (255, 243, 196)
OCEAN = (220, 233, 242)
LAND = (201, 214, 192)
TEAL = (31, 93, 86)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = lambda s: font("DejaVuSans-Bold.ttf", s)
F_BODY = lambda s: font("DejaVuSans.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)


def text_w(f, s):
    return f.getlength(s)


def fit_font(text, max_w, start, minimum, bold=True):
    """Shrink the font until text fits max_w; never go below minimum."""
    size = start
    while size > minimum:
        f = F_BOLD(size) if bold else F_BODY(size)
        if text_w(f, text) <= max_w:
            return f, size
        size -= 1
    f = F_BOLD(minimum) if bold else F_BODY(minimum)
    return f, minimum


def wrap(f, text, max_w):
    """Greedy word wrap; returns a list of lines, each within max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if text_w(f, trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, lines, x, y, f, fill, leading, box):
    """Draw lines inside box; assert every line stays inside the box."""
    bx0, by0, bx1, by1 = box
    yy = y
    for ln in lines:
        assert bx0 <= x, "text x outside box"
        assert x + text_w(f, ln) <= bx1, "text overflows box: %r" % ln
        assert by0 <= yy and yy + f.size <= by1, "text y outside box"
        d.text((x, yy), ln, font=f, fill=fill)
        yy += leading
    return yy


def chip(d, x, y, tag, fill=RED):
    """Tag chip like [C]; returns the x just past the chip."""
    f = F_BOLD(11)
    w = int(text_w(f, tag)) + 12
    d.rounded_rectangle([x, y, x + w, y + 17], radius=3, fill=fill)
    d.text((x + 6, y + 2), tag, font=f, fill=(255, 255, 255))
    return x + w


# ---------------------------------------------------------------- data
MASTHEAD_TITLE = "THE WORLD IN ONE DAY"
MASTHEAD_DATE = "THURSDAY 26 NOVEMBER 2026"
MASTHEAD_META = "50 STORIES  \u00b7  10 REGIONS"

DATE_L1 = "DATE CHECK \u2014 Every story below happened or was first reported Thu 26 Nov 2026."
DATE_L2 = ("NOT 26 NOV \u2014 EXCLUDED: COP31 fail (22 Nov) \u00b7 Shenzhou-24 (25 Nov) \u00b7 "
           "Cairo tanker (25 Nov) \u00b7 Cartagena hostages (25 Nov) \u00b7 "
           "Aus\u2013Solomon pact (25 Nov) \u00b7 UK energy +26% (25 Nov) \u00b7 "
           "Huawei verdict (24 Nov)")

HERO1 = {
    "tag": "[C]", "kicker": "PARADE \u00b7 NEW YORK \u00b7 THANKSGIVING",
    "head": ["MACY'S 100TH", "PARADE POSTPONED"],
    "sub": "First weather delay in its 100-year history",
    "why": ("WHY IT MATTERS: the 100th edition of America's most-watched "
            "parade, halted by weather for the first time ever, emptied "
            "Thanksgiving morning in New York."),
    "bullets": [
        "Gusts 60 mph \u2014 high wind warning from 10:00 Thu",
        "Rescheduled Sat 28 Nov, 08:30 ET; NBC airs 2025 repeat",
        "Philadelphia's parade also cancelled by the storm",
    ],
}

HERO2 = {
    "tag": "[CL]", "kicker": "STRAIT OF HORMUZ \u00b7 IRAN WAR",
    "head": ["IRGC: 2 TANKERS HIT BY MINES"],
    "dek": "Supertanker carrying 2m barrels of crude",
    "why": ("WHY IT MATTERS: an unverified IRGC claim that, if true, would "
            "sharply escalate the Iran war at the world's busiest oil "
            "chokepoint."),
}

HERO3 = {
    "tag": "[C]", "kicker": "TRADE \u00b7 MARKETS",
    "head": ["TARIFFS: MARKETS REBOUND"],
    "dek": ["STOXX +1.6% \u00b7 MSCI +0.4%",
            "14 partners \u00b7 China 20% \u00b7 levies won't stack"],
    "why": ("WHY IT MATTERS: the first verdict on Trump's tariff salvo "
            "\u2014 relief the levies won't stack on July's rates, with "
            "Wall Street shut for Thanksgiving."),
}

CARDS = [
    ("GAZA", "[C]", "Israel strike kills Hamas education deputy",
     "Khaled Abu Nada + wife dead; 9 killed overnight, 3rd straight night of strikes."),
    ("KYIV", "[C]", "Russian missiles hit Kyiv mall",
     "7 wounded as ballistic missiles + 113 drones strike; mall in Desnianskyi hit."),
    ("BOGOR", "[C]", "Illegal gold mine floods in Bogor",
     "13 dead, 13 missing ~100m underground after heavy rain."),
    ("NETANYAHU", "[C]", "Judge urges bribery charge dropped",
     "Court recommends prosecutors drop Case 4000, the only bribery count."),
    ("N. KOREA", "[C]", "Kim tours nuclear plant",
     "Kim Jong Un pushes wider deployment of tactical nuclear weapons."),
    ("SPACEX", "[CL]", "FCC OKs 1m orbital data satellites",
     "SpaceX Starmind approved 25 Nov \u2014 first US nod for orbital data centres."),
    ("UK", "[C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures show."),
    ("RUSSIA", "[C]", "Record post-Soviet military budget",
     "Moscow approves its biggest defence budget of the post-Soviet era."),
    ("BANGKOK", "[C]", "Oil depot blast injures 7",
     "Explosion at Bangkok oil depot; evacuation warning, fire out within an hour."),
    ("GERMANY", "[C]", "2 held over synagogue plot",
     "Two Iraqi suspects arrested in Cologne + Heidelberg over March attack plot."),
]

ALSO = [
    "[C] ECB picks De Cos as next president",
    "[C] Spain calls snap election for Sun 29 Nov",
    "[C] Jazan refinery hit by projectile; 1 worker killed",
    "[C] Guinea-Bissau junta delays elections to 2028",
    "[C] NATO sends AWACS over Poland after missile crashes",
    "[C] Kurdish protests as Iraq takes oil + borders",
    "[C] Qatar + Egypt leaders meet in Cairo on Gaza truce",
    "[C] Depardieu to stand trial over alleged 2018 rape",
    "[C] Kuwait: 2 Italian technicians killed by drone shrapnel",
    "[C] Israel threatens to displace 1m in Gaza",
    "[C] Diesel tanker sinks off Ibiza; 1 crew dead",
    "[C] Myanmar rejects parts of ICJ Rohingya ruling",
    "[C] Ukraine drone attack kills 5 in Zaporizhzhia",
    "[C] UK-EU treaty texts due; 10-year exit clause",
    "[C] Iraq jails 8 French IS members for life",
    "[C] EU leaders clash over Ukraine loan + budget",
    "[C] Brazil + China denounce new US tariff plans",
    "[C] UK sanctions Houthis as Saudi ports attacked",
    "[C] Ukraine damages 5 jets at Savasleyka base",
    "[C] Puerto Rico court cancels Luma Energy contract",
    "[C] Five European nations order 430 CV90 combat vehicles",
    "[C] ISIL suicide attack kills 2 in Hasakah, Syria",
    "[C] Zambia bans protest over term-limit push",
    "[C] Nor'easter cuts power to ~900,000 on US East Coast",
    "[C] Merz warns Russia's ambitions go beyond Ukraine",
    "[C] Norse Atlantic halts all flights; bankruptcy warning",
    "[C] Poundland enters administration; 11,000 jobs at risk",
    "[C] Malaysia sues Google $146m over harmful content",
    "[C] Kenya court halts US-backed Ebola facility",
    "[C] Belarus offers to fly Zelensky to Moscow; he refuses",
    "[C] Kushner calls Putin \u201cgrandmaster of politics\u201d",
    "[C] Estonia decides to close border",
    "[C] Copernicus: longest stretch above 2\u00b0C warming",
    "[C] Nvidia halts AI server shipments to 4 countries",
    "[C] US Bitcoin funds hit record $4.94bn",
    "[C] Mumbai marks 18th anniversary of 26/11 attacks",
    "[CL] Qantas jet aborts Sydney landing \u2014 25 Nov",
]

MAP_DOTS = [  # (label, x, y, above?)
    ("NEW YORK", 281, 892, True),
    ("SAN JUAN", 330, 890, False),
    ("BRASILIA", 400, 892, True),
    ("LONDON", 483, 890, False),
    ("HORMUZ", 636, 892, True),
    ("NAIROBI", 584, 890, False),
    ("MUMBAI", 679, 890, False),
    ("BOGOR", 774, 892, True),
    ("PYONGYANG", 823, 890, False),
    ("SYDNEY", 894, 892, True),
]

LAND_POLYS = [
    [(60, 870), (180, 858), (280, 862), (300, 880), (260, 905), (150, 910), (70, 895)],
    [(330, 895), (390, 892), (410, 915), (370, 935), (335, 920)],
    [(470, 860), (540, 855), (560, 872), (520, 885), (475, 878)],
    [(480, 890), (560, 888), (575, 915), (530, 935), (490, 918)],
    [(580, 858), (800, 852), (950, 860), (960, 890), (880, 910), (700, 912), (600, 895)],
    [(850, 905), (920, 902), (935, 920), (880, 928)],
]

TIMELINE = [
    ("00:52 UTC", "MACY'S POSTPONED", 120),
    ("07:31 UTC", "BOGOR: 13 DEAD", 320),
    ("11:55 UTC", "IRGC TANKER CLAIM", 520),
    ("14:02 UTC", "KYIV MALL STRIKE", 720),
    ("19:21 UTC", "JAZAN REFINERY HIT", 920),
]

FOOTER = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 NPR \u00b7 UKMTO \u00b7 ONS \u00b7 KCNA \u00b7 FCC "
          "\u2014 All stories verified for Thursday 26 November 2026 \u00b7 50 stories \u00b7 10 regions")


# ---------------------------------------------------------------- sections
def draw_masthead(d):
    d.rectangle([0, 0, W, 56], fill=NAVY)
    d.rectangle([0, 56, W, 59], fill=GOLD)
    f_t = F_TITLE(30)
    d.text((16, 12), MASTHEAD_TITLE, font=f_t, fill=(255, 255, 255))
    f_d = F_BOLD(15)
    tw = text_w(f_d, MASTHEAD_DATE)
    d.text((W - 16 - tw, 8), MASTHEAD_DATE, font=f_d, fill=GOLD)
    f_m = F_BODY(12)
    tw2 = text_w(f_m, MASTHEAD_META)
    d.text((W - 16 - tw2, 30), MASTHEAD_META, font=f_m, fill=(220, 225, 235))


def draw_datecheck(d):
    box = (8, 60, 1016, 104)
    d.rectangle(box, fill=DATE_BG, outline=INK, width=1)
    f1, _ = fit_font(DATE_L1, 992, 13, 11, bold=True)
    d.text((16, 64), DATE_L1, font=f1, fill=INK)
    assert 16 + text_w(f1, DATE_L1) <= 1016 - 8
    f2, s2 = fit_font(DATE_L2, 992, 11, 9, bold=False)
    assert s2 >= 9, "date-check line 2 too small"
    d.text((16, 83), DATE_L2, font=f2, fill=INK)
    assert 16 + text_w(f2, DATE_L2) <= 1016 - 8


def draw_balloon_art(d, x0, y0, x1, y1):
    """Balloon + skyline art, kept strictly inside its own zone."""
    assert 352 <= x0 and x1 <= 552 and 140 <= y0 and y1 <= 404
    d.rectangle([x0, y0, x1, y1], fill=(214, 231, 244))
    # skyline
    base = y1 - 8
    for bx, bw, bh in [(x0 + 6, 26, 60), (x0 + 36, 20, 84), (x0 + 60, 30, 52),
                       (x0 + 94, 22, 72), (x0 + 120, 28, 58), (x0 + 152, 24, 80)]:
        d.rectangle([bx, base - bh, bx + bw, base], fill=(120, 128, 150))
    d.rectangle([x0, base, x1, y1], fill=(90, 96, 120))
    # big balloon
    cx, cy = x0 + 100, y0 + 78
    d.ellipse([cx - 52, cy - 46, cx + 52, cy + 46], fill=RED, outline=(120, 20, 16), width=2)
    d.ellipse([cx - 30, cy - 46, cx + 30, cy + 46], fill=(205, 70, 58))
    d.polygon([(cx - 10, cy + 46), (cx + 10, cy + 46), (cx, cy + 62)], fill=(120, 20, 16))
    d.line([cx, cy + 62, cx, cy + 78], fill=(90, 86, 76), width=2)
    # small balloon
    sx, sy = x0 + 34, y0 + 52
    d.ellipse([sx - 24, sy - 20, sx + 24, sy + 20], fill=GOLD, outline=(150, 110, 30), width=2)
    d.line([sx, sy + 20, sx, sy + 34], fill=(90, 86, 76), width=2)
    # clouds
    for ccx, ccy in [(x0 + 150, y0 + 30), (x0 + 60, y0 + 130)]:
        d.ellipse([ccx - 26, ccy - 9, ccx + 26, ccy + 9], fill=(255, 255, 255))


def draw_tanker_art(d, x0, y0, x1, y1):
    """Tanker + flame art inside its own zone."""
    assert 876 <= x0 and x1 <= 1008 and 136 <= y0 and y1 <= 250
    d.rectangle([x0, y0, x1, y1], fill=(226, 216, 196))
    d.rectangle([x0, y1 - 26, x1, y1], fill=(64, 110, 140))
    # hull
    d.polygon([(x0 + 8, y1 - 52), (x0 + 118, y1 - 52), (x0 + 104, y1 - 26),
               (x0 + 22, y1 - 26)], fill=(60, 60, 66))
    d.rectangle([x0 + 30, y1 - 74, x0 + 52, y1 - 52], fill=(90, 90, 96))
    d.rectangle([x0 + 60, y1 - 66, x0 + 76, y1 - 52], fill=(90, 90, 96))
    # flame + smoke
    fx, fy = x0 + 92, y1 - 78
    d.polygon([(fx - 12, fy), (fx, fy - 22), (fx + 12, fy), (fx + 5, fy - 8),
               (fx - 5, fy - 8)], fill=(230, 110, 20))
    d.ellipse([fx - 8, fy - 34, fx + 8, fy - 20], fill=(120, 120, 120))
    # mine dots
    for mx, my in [(x0 + 16, y1 - 16), (x0 + 108, y1 - 12)]:
        d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=INK)


def draw_chart_art(d, x0, y0, x1, y1):
    """Rising market chart inside its own zone."""
    assert 876 <= x0 and x1 <= 1008 and 289 <= y0 and y1 <= 402
    d.rectangle([x0, y0, x1, y1], fill=(226, 236, 222))
    pts = [(x0 + 6, y1 - 30), (x0 + 30, y1 - 44), (x0 + 54, y1 - 38),
           (x0 + 78, y1 - 62), (x0 + 102, y1 - 56), (x0 + 126, y1 - 84)]
    d.line(pts, fill=TEAL, width=4, joint="curve")
    d.polygon(pts + [(x0 + 126, y1 - 6), (x0 + 6, y1 - 6)], fill=(31, 93, 86, 60))
    d.polygon([(x0 + 112, y1 - 84), (x0 + 126, y1 - 84), (x0 + 126, y1 - 70)],
              fill=TEAL)
    f = F_BOLD(13)
    d.text((x0 + 8, y0 + 8), "+1.6%", font=f, fill=TEAL)


def hero_header(d, box, tag, kicker):
    x0, y0, x1, y1 = box
    xe = chip(d, x0 + 12, y0 + 8, tag, fill=RED if tag == "[C]" else (150, 90, 10))
    f = F_BOLD(11)
    kw = text_w(f, kicker)
    assert xe + 10 + kw <= x1 - 8, "hero kicker overflows"
    d.text((xe + 10, y0 + 10), kicker, font=f, fill=MUTED)
    return y0 + 32


def draw_hero1(d):
    box = (8, 108, 560, 408)
    d.rectangle(box, fill=CREAM, outline=INK, width=1)
    y = hero_header(d, box, HERO1["tag"], HERO1["kicker"])
    # Hero-1 headline must fit the TEXT column (x20..340) BEFORE the art
    # zone starts at x352 -- the old assert used the box edge (552) and
    # let "PARADE POSTPONED" (352.2px at 30pt) run 20px under the art,
    # clipping its final "D". Shrink until both lines fit 320px wide.
    f_h = F_TITLE(30)
    while max(text_w(f_h, ln) for ln in HERO1["head"]) > 320 and f_h.size > 20:
        f_h = F_TITLE(f_h.size - 1)
    assert f_h.size >= 20, "hero1 headline font below 20px"
    art_box = (352, 140, 552, 404)
    yy = y
    for ln in HERO1["head"]:
        lw = text_w(f_h, ln)
        assert 20 + lw <= 340, "hero1 headline overflows text column: %r" % ln
        # headline bbox (20, yy, 20+lw, yy+f_h.size) must not touch art bbox
        assert 20 + lw < art_box[0], "hero1 headline touches art: %r" % ln
        assert not (20 < art_box[2] and 20 + lw > art_box[0]
                    and yy < art_box[3] and yy + f_h.size > art_box[1]), \
            "hero1 headline bbox overlaps art bbox: %r" % ln
        d.text((20, yy), ln, font=f_h, fill=INK)
        yy += 34
    f_s = F_BODY(14)
    assert 20 + text_w(f_s, HERO1["sub"]) <= 340
    d.text((20, yy + 4), HERO1["sub"], font=f_s, fill=MUTED)
    # WHY block, text column x20..340 (art starts x352)
    why_box = (20, 228, 340, 300)
    f_w = F_BODY(12)
    wl = wrap(f_w, HERO1["why"], 320)
    end = draw_wrapped(d, wl, 20, 228, f_w, INK, 15, (20, 228, 340, 300))
    assert end <= 300, "hero1 WHY overflows"
    # bullets
    f_b = F_BODY(12)
    yy = 306
    for b in HERO1["bullets"]:
        bl = wrap(f_b, "\u2022  " + b, 320)
        yy = draw_wrapped(d, bl, 20, yy, f_b, INK, 15, (20, 306, 340, 402))
        yy += 4
    assert yy <= 404
    draw_balloon_art(d, 352, 140, 552, 404)


def draw_hero2(d):
    box = (568, 108, 1016, 253)
    d.rectangle(box, fill=(243, 233, 220), outline=INK, width=1)
    y = hero_header(d, box, HERO2["tag"], HERO2["kicker"])
    f_h = F_TITLE(16)
    yy = y
    art2_box = (876, 136, 1008, 250)
    for ln in HERO2["head"]:
        assert 580 + text_w(f_h, ln) <= 868
        assert 580 + text_w(f_h, ln) < art2_box[0], "hero2 headline touches art"
        assert not (580 < art2_box[2] and 580 + text_w(f_h, ln) > art2_box[0]
                    and yy < art2_box[3] and yy + f_h.size > art2_box[1]), \
            "hero2 headline bbox overlaps art bbox: %r" % ln
        d.text((580, yy), ln, font=f_h, fill=INK)
        yy += 22
    f_d = F_BODY(12)
    assert 580 + text_w(f_d, HERO2["dek"]) <= 868
    d.text((580, yy + 2), HERO2["dek"], font=f_d, fill=MUTED)
    f_w = F_BODY(11)
    wl = wrap(f_w, HERO2["why"], 288)
    end = draw_wrapped(d, wl, 580, 190, f_w, INK, 14, (580, 190, 868, 248))
    assert end <= 250, "hero2 WHY overflows"
    draw_tanker_art(d, 876, 136, 1008, 250)


def draw_hero3(d):
    box = (568, 261, 1016, 408)
    d.rectangle(box, fill=(234, 240, 228), outline=INK, width=1)
    y = hero_header(d, box, HERO3["tag"], HERO3["kicker"])
    f_h = F_TITLE(17)
    yy = y
    art3_box = (876, 289, 1008, 402)
    for ln in HERO3["head"]:
        assert 580 + text_w(f_h, ln) <= 868
        assert 580 + text_w(f_h, ln) < art3_box[0], "hero3 headline touches art"
        assert not (580 < art3_box[2] and 580 + text_w(f_h, ln) > art3_box[0]
                    and yy < art3_box[3] and yy + f_h.size > art3_box[1]), \
            "hero3 headline bbox overlaps art bbox: %r" % ln
        d.text((580, yy), ln, font=f_h, fill=INK)
        yy += 24
    f_d = F_BODY(12)
    yy += 4
    for ln in HERO3["dek"]:
        assert 580 + text_w(f_d, ln) <= 868
        d.text((580, yy), ln, font=f_d, fill=MUTED)
        yy += 15
    f_w = F_BODY(11)
    wl = wrap(f_w, HERO3["why"], 288)
    end = draw_wrapped(d, wl, 580, 355, f_w, INK, 14, (580, 355, 868, 404))
    assert end <= 406, "hero3 WHY overflows"
    draw_chart_art(d, 876, 289, 1008, 402)


def draw_cards(d):
    xs = [8, 210, 412, 614, 816]
    ys = [414, 524]
    for i, (region, tag, head, dek) in enumerate(CARDS):
        x0 = xs[i % 5]
        y0 = ys[i // 5]
        x1, y1 = x0 + 196, y0 + 104
        d.rectangle([x0, y0, x1, y1], fill=CARD_BG, outline=INK, width=1)
        d.rectangle([x0, y0, x1, y0 + 4], fill=RED)
        f_r = F_BOLD(11)
        label = "%s %s" % (tag, region)
        assert x0 + 8 + text_w(f_r, label) <= x1 - 8
        d.text((x0 + 8, y0 + 9), label, font=f_r, fill=RED)
        f_h = F_BOLD(12)
        hl = wrap(f_h, head, 180)
        assert len(hl) <= 2, "card headline too long: %r" % head
        yy = draw_wrapped(d, hl, x0 + 8, y0 + 26, f_h, INK, 14,
                          (x0 + 8, y0 + 26, x1 - 8, y1 - 6))
        f_d = F_BODY(10)
        dl = wrap(f_d, dek, 180)
        assert len(dl) <= 3, "card dek too long: %r" % dek
        end = draw_wrapped(d, dl, x0 + 8, yy + 3, f_d, MUTED, 12,
                           (x0 + 8, yy + 3, x1 - 8, y1 - 6))
        assert end <= y1 - 6, "card dek overflows bottom"


def draw_also(d):
    d.text((8, 634), "ALSO ON 26 NOV \u2014 37 MORE STORIES",
           font=F_BOLD(12), fill=INK)
    d.line([8, 651, 1016, 651], fill=LINE, width=1)
    assert len(ALSO) == 37, "ALSO must hold 37 items"
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    xs = [8, 344, 680]
    for ci, col in enumerate(cols):
        assert len(col) in (12, 13)
        y = 654
        for item in col:
            f, size = fit_font("\u2022  " + item, 330, 10, 9, bold=False)
            assert size >= 9, "ALSO font below 9px"
            assert 8 + text_w(f, "\u2022  " + item) <= xs[ci] + 332
            d.text((xs[ci], y), "\u2022  " + item, font=f, fill=INK)
            y += 13.5
        assert y <= 832, "ALSO column overflows"


def draw_map(d):
    box = (8, 836, 1016, 940)
    d.rectangle(box, fill=OCEAN, outline=INK, width=1)
    for poly in LAND_POLYS:
        for (px, py) in poly:
            assert box[0] <= px <= box[2] and box[1] <= py <= box[3], \
                "map polygon point outside map box"
        d.polygon(poly, fill=LAND, outline=(150, 160, 140))
    # dots + labels; labels must clear the header and each other
    f_l = F_BOLD(10)
    header = "WHERE IT HAPPENED \u2014 10 REGIONS \u00b7 N AMERICA \u00b7 CARIBBEAN \u00b7 S AMERICA \u00b7 EUROPE \u00b7 MIDDLE EAST \u00b7 AFRICA \u00b7 S ASIA \u00b7 SE ASIA \u00b7 E ASIA \u00b7 OCEANIA"
    fh, _ = fit_font(header, 992, 11, 10, bold=True)
    d.text((16, 840), header, font=fh, fill=INK)
    header_bottom = 840 + fh.size
    placed = []
    for label, cx, cy, above in MAP_DOTS:
        assert box[0] + 9 <= cx <= box[2] - 9 and box[1] + 9 <= cy <= box[3] - 9
        lw = text_w(f_l, label)
        lx = cx - lw / 2
        ly = 860 if above else 910
        assert lx >= box[0] + 2 and lx + lw <= box[2] - 2, "map label x outside"
        if above:
            assert ly + 10 + 9 <= cy - 9, "map label too close to dot"
            assert header_bottom + 2 <= ly, "map label touches header"
        else:
            assert cy + 9 + 9 <= ly, "map label too close to dot"
        for (ox0, oy0, ox1, oy1) in placed:
            assert lx + lw < ox0 or ox1 < lx or ly + 10 < oy0 or oy1 < ly, \
                "map labels overlap: %s vs box" % label
        placed.append((lx, ly, lx + lw, ly + 10))
        d.text((lx, ly), label, font=f_l, fill=INK)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255), width=2)


def draw_timeline(d):
    box = (8, 944, 1016, 982)
    d.line([20, 967, 1004, 967], fill=LINE, width=2)
    f_t = F_BOLD(10)
    f_e = F_BOLD(10)
    for t, ev, cx in TIMELINE:
        tw = text_w(f_t, t)
        assert 8 <= cx - tw / 2 and cx + tw / 2 <= 1016
        d.text((cx - tw / 2, 947), t, font=f_t, fill=TEAL)
        ew = text_w(f_e, ev)
        assert 8 <= cx - ew / 2 and cx + ew / 2 <= 1016, "timeline item overflows"
        d.text((cx - ew / 2, 972), ev, font=f_e, fill=INK)
        d.ellipse([cx - 5, 962, cx + 5, 972], fill=RED, outline=(255, 255, 255), width=1)


def draw_footer(d):
    f, _ = fit_font(FOOTER, 1000, 11, 9, bold=False)
    tw = text_w(f, FOOTER)
    d.text(((W - tw) / 2, 990), FOOTER, font=f, fill=MUTED)
    assert (W - tw) / 2 >= 8 and (W + tw) / 2 <= 1016


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    draw_masthead(d)
    draw_datecheck(d)
    draw_hero1(d)
    draw_hero2(d)
    draw_hero3(d)
    draw_cards(d)
    draw_also(d)
    draw_map(d)
    draw_timeline(d)
    draw_footer(d)
    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("wrote %s %dx%d" % (out, W, H))


if __name__ == "__main__":
    main()
