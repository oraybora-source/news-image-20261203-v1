#!/usr/bin/env python3
"""Generate the news-image-20261203 V1 entry: THE WORLD TODAY, 3 December 2026.

Draws a 1024x1024 newspaper front page with PIL: 32 verified 3-Dec-2026 stories
(3 heroes + 10 cards + 19 MORE STORIES), a big-number strip, a region strip,
a world map with 32 numbered pins, and a DATE CHECK box proving date discipline.

Layout: see board.md (revised L3). Text budget: see anggaran-teks-slot.md.
Every text element is MEASURED against its slot; the script raises if any
line overflows, so a bad fit fails loudly instead of silently clipping.

Deterministic: no randomness, no timestamps, no network. Two runs produce
byte-identical output (verified by the caller comparing sha256).

Usage: python3 generate.py [out.png]   (default: entry.png next to this file)
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

# ---------------------------------------------------------------- palette
PAPER = (247, 242, 231)      # cream paper
INK = (26, 26, 26)           # black ink
RED = (176, 58, 46)          # sparingly: kickers, numbers, pins
GREY_RULE = (168, 158, 136)  # light rule
MAP_FILL = (213, 207, 192)   # continent fill
MAP_LINE = (168, 158, 136)   # continent outline
WHITE = (255, 255, 255)

# ---------------------------------------------------------------- fonts
LIB = "/usr/share/fonts/truetype/liberation/"
DJV = "/usr/share/fonts/truetype/dejavu/"
NOTO = "/usr/share/fonts/truetype/noto/"


def F(path, size):
    return ImageFont.truetype(path, size)


SERIF_B = lambda s: F(LIB + "LiberationSerif-Bold.ttf", s)
SERIF = lambda s: F(LIB + "LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: F(LIB + "LiberationSans-Bold.ttf", s)
SANS = lambda s: F(LIB + "LiberationSans-Regular.ttf", s)
DJ_SERIF_B = lambda s: F(DJV + "DejaVuSerif-Bold.ttf", s)
DJ_SANS_B = lambda s: F(DJV + "DejaVuSans-Bold.ttf", s)
CITY_B = lambda s: F(NOTO + "NotoSansDisplay-CondensedBold.ttf", s)

# ---------------------------------------------------------------- copy
# All copy is final, measured copy. Sources live in research/qc-konten.md.
MASTHEAD = "THE WORLD TODAY"
DATE_LINE = "THURSDAY, 3 DECEMBER 2026 \u2022 32 STORIES \u2022 ONE DAY, THE WHOLE WORLD"
FOOTER = "THE WORLD TODAY \u2022 THURSDAY, 3 DECEMBER 2026 \u2022 32 STORIES FROM ONE DAY"

H1_KICKER = "PEACE TALKS"
H1_HEADLINE = '"VERY POSITIVE"'
H1_DECK = ("Witkoff and Kushner brief the Senate for the first time \u2014 "
           "and Kushner says progress is \u2018very positive\u2019.")
H1_SOURCE = "REUTERS"

H2_KICKER = "UKRAINE"
H2_HEADLINE = "24 KILLED AS RUSSIA STRIKES"
H2_DECK = "Attacks across Ukraine; German embassy damaged."

H3_KICKER = "SPACE"
H3_HEADLINE = "SPACECRAFT SWINGS BY EARTH"
H3_DECK = "Europa Clipper passes 3,200 km over Earth, 20:14 GMT."

BIG_NUMBERS = [
    ("24", "KILLED IN UKRAINE"),
    ("41", "ELEPHANTS DEAD"),
    ("2\u00b0C", "FIRST MONTH OVER 2\u00b0C"),
    ("20,000", "KENYA OIL FLOWS"),
    ("\u20b911,500 CR", "TATA FOR AIR INDIA"),
]

REGION_STRIP = ("N. AMERICA 7 \u2022 S. AMERICA 2 \u2022 EUROPE 6 \u2022 AFRICA 4 "
                "\u2022 M. EAST 2 \u2022 ASIA 5 \u2022 OCEANIA 2 \u2022 SPACE 2 "
                "\u2022 GLOBAL 2")

# (number, kicker zone, headline, deck) — card 12 headline uses DejaVu (rupee).
CARDS = [
    (4, "N. AMERICA", "AMERICA\u2019S AIR SYSTEM \u2018FAILING\u2019",
     "Transport secretary: the system is failing."),
    (5, "EUROPE", "RUSSIA \u2018STRUGGLING\u2019 ON FRONT",
     "NATO: Moscow struggles; war hits Ukraine\u2019s cities."),
    (6, "N. AMERICA", "RACE FOR U.N. CHIEF STALLS",
     "Nusseibeh gains ground; Ecuador\u2019s Espinosa pulls out."),
    (7, "N. AMERICA", "WILDLIFE BRIDGE OPENS",
     "California opens the largest ecoduct on Earth."),
    (8, "AFRICA", "41 ELEPHANTS FOUND DEAD",
     "At least 41 elephants die in Botswana\u2019s Kalahari."),
    (9, "GLOBAL", "NOVEMBER PASSES 2\u00b0C",
     "First month ever above 2\u00b0C pre-industrial."),
    (10, "AFRICA", "KENYA\u2019S OIL ERA BEGINS",
     "Oil flows in Turkana after a 15-year wait."),
    (11, "OCEANIA", "BOUGAINVILLE VOTE: NO",
     "PNG parliament rejects independence, 81\u201325."),
    (12, "ASIA", "\u20b911,500 CR FOR AIR INDIA",
     "Tata Sons approves a huge capital infusion."),
    (13, "EUROPE", "BBC REVIEWS OWN COVERAGE",
     "Independent review of Israeli-Palestinian reporting."),
]

# (number, city, fact) — one line each, measured to fit a 272px column.
MORE_ITEMS = [
    (14, "MOSCOW", "Putin meets Sharif"),
    (15, "MEDELL\u00cdN", "Critical after crash"),
    (16, "LA PAZ", "Tear gas, strike day 3"),
    (17, "WASHINGTON", "Cloud One hacked"),
    (18, "DHAKA", "Hasina returns 16 Dec"),
    (19, "OTTAWA", "AI attacks hit Canada"),
    (20, "LONDON", "Falklands oil bid fails"),
    (21, "WEST BANK", "Settlers burn churches"),
    (22, "VATICAN", "Christians at risk"),
    (23, "PARIS", "UNESCO lists traditions"),
    (24, "TEXAS", "Judge halts execution"),
    (25, "BEIJING", "Kim ends state visit"),
    (26, "BERLIN", "Dimorphos crater shown"),
    (27, "NAIROBI", "New mpox, Ebola cases"),
    (28, "PACIFIC", "Albacore limit 56,096 t"),
    (29, "CAPE TOWN", "Sevens mark 10th year"),
    (30, "MANILA", "Chinese vessels tracked"),
    (31, "TASHKENT", "Indian boxers in finals"),
    (32, "WORLD", "Gukesh trails Sindarov"),
]

DATE_CHECK_ITEMS = [
    "Buffett died 1 Dec",
    "Caine died 1 Dec",
    "Alaska quake 30 Nov",
    "Mexico quake 30 Nov",
    "MSF clinic 27 Nov",
]
DATE_CHECK_FOOTER = "All 32 stories are from 3 December 2026."

# (story number, longitude, latitude) — geographic pins (28). Legend holds 3, 26, 9, 32.
PINS = [
    (1, -77.0, 39.0), (4, -77.0, 39.0), (6, -74.0, 41.0), (7, -120.0, 37.0),
    (24, -99.0, 31.0), (17, -77.0, 39.0), (19, -75.7, 45.4),
    (15, -75.6, 6.2), (16, -68.1, -16.5),
    (2, 30.5, 50.4), (5, 4.4, 50.8), (14, 37.6, 55.8), (13, -0.1, 51.5),
    (20, -0.1, 51.5), (23, 2.35, 48.85),
    (8, 25.0, -22.0), (10, 36.0, 3.5), (27, 36.8, -1.3), (29, 18.4, -33.9),
    (21, 35.2, 31.9), (22, 35.2, 31.8),
    (12, 77.2, 28.6), (18, 90.4, 23.8), (25, 116.4, 39.9),
    (30, 121.0, 14.6), (31, 69.2, 41.3),
    (11, 155.0, -6.0), (28, 175.0, -15.0),
]

# Simplified continent outlines (lon, lat), equirectangular.
CONTINENTS = [
    # North America (Arctic coast, Hudson Bay notch, Florida, Baja, Alaska)
    [(-168, 66), (-162, 70), (-155, 71), (-145, 70), (-135, 69), (-128, 71),
     (-120, 72), (-110, 73), (-100, 73), (-95, 74), (-90, 73), (-85, 70),
     (-82, 66), (-78, 62), (-76, 60), (-72, 58), (-68, 58), (-65, 60),
     (-60, 55), (-55, 52), (-60, 47), (-65, 44), (-70, 42), (-74, 39),
     (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-85, 28), (-87, 25),
     (-90, 21), (-91, 19), (-94, 17), (-97, 16), (-94, 15), (-90, 14),
     (-86, 13), (-83, 10), (-80, 8), (-78, 7), (-82, 9), (-86, 12),
     (-90, 14), (-92, 15), (-95, 16), (-97, 18), (-100, 20), (-103, 22),
     (-106, 24), (-109, 26), (-112, 29), (-115, 31), (-118, 33), (-121, 35),
     (-124, 40), (-124, 44), (-124, 48), (-128, 50), (-132, 54), (-138, 58),
     (-145, 60), (-152, 58), (-158, 56), (-162, 58), (-166, 60)],
    # South America
    [(-78, 8), (-75, 10), (-72, 12), (-68, 11), (-64, 10), (-60, 8),
     (-55, 6), (-52, 4), (-50, 0), (-48, -4), (-44, -8), (-40, -12),
     (-36, -16), (-34, -20), (-38, -24), (-42, -28), (-46, -32), (-50, -34),
     (-54, -36), (-58, -38), (-62, -40), (-66, -44), (-68, -48), (-68, -52),
     (-66, -55), (-70, -54), (-72, -50), (-73, -44), (-73, -38), (-72, -32),
     (-70, -26), (-70, -20), (-72, -16), (-76, -12), (-80, -8), (-81, -4),
     (-80, 0), (-80, 4)],
    # Europe (Iberia, Scandinavia bump)
    [(-9, 37), (-9, 43), (-4, 48), (-2, 49), (2, 51), (4, 53), (7, 54),
     (8, 57), (10, 59), (13, 56), (18, 56), (21, 55), (24, 58), (26, 60),
     (28, 62), (30, 64), (30, 68), (28, 70), (24, 71), (20, 70), (16, 68),
     (12, 66), (8, 64), (6, 62), (5, 60), (4, 58), (0, 55), (-3, 53),
     (-5, 50), (-8, 46), (-9, 43)],
    # Africa
    [(-17, 15), (-16, 21), (-13, 27), (-10, 31), (-6, 34), (-1, 35),
     (4, 37), (10, 37), (15, 35), (20, 32), (25, 32), (30, 31), (32, 29),
     (34, 27), (36, 23), (37, 20), (39, 18), (40, 15), (43, 12), (47, 11),
     (51, 11), (51, 7), (48, 2), (44, -2), (41, -6), (40, -10), (38, -14),
     (36, -18), (34, -22), (32, -26), (30, -30), (27, -33), (22, -34),
     (19, -35), (16, -32), (14, -28), (13, -22), (12, -17), (12, -12),
     (11, -6), (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 4), (-12, 7),
     (-16, 11)],
    # Asia (India triangle, Malay peninsula)
    [(28, 36), (30, 38), (33, 38), (36, 36), (39, 38), (42, 39), (45, 39),
     (48, 38), (50, 37), (53, 38), (56, 38), (58, 39), (60, 40), (63, 41),
     (66, 43), (69, 45), (72, 46), (75, 48), (78, 50), (82, 52), (86, 54),
     (90, 56), (94, 58), (98, 60), (102, 62), (106, 64), (110, 66),
     (114, 68), (118, 70), (122, 71), (126, 72), (130, 72), (134, 71),
     (138, 70), (142, 68), (142, 64), (140, 60), (138, 56), (136, 52),
     (134, 48), (132, 44), (130, 40), (128, 36), (126, 34), (124, 30),
     (122, 28), (120, 25), (118, 22), (116, 20), (112, 18), (110, 15),
     (108, 12), (106, 10), (104, 8), (102, 8), (100, 10), (98, 14),
     (96, 16), (94, 18), (92, 21), (90, 22), (88, 22), (86, 20), (84, 18),
     (82, 16), (80, 14), (78, 10), (76, 8), (74, 12), (72, 18), (70, 22),
     (68, 24), (66, 25), (64, 25), (62, 25), (60, 26), (58, 26), (56, 27),
     (54, 26), (52, 26), (50, 28), (48, 30), (46, 31), (44, 32), (42, 34),
     (40, 36), (38, 36), (36, 36), (34, 36), (31, 36)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (117, -35), (122, -34), (127, -32),
     (129, -32), (132, -32), (135, -35), (137, -35), (140, -38), (143, -39),
     (146, -39), (149, -37), (151, -35), (153, -32), (153, -28), (151, -24),
     (149, -20), (146, -19), (143, -16), (142, -12), (141, -13), (138, -14),
     (136, -12), (134, -12), (132, -12), (130, -13), (127, -14), (124, -15),
     (121, -17), (118, -20), (115, -21)],
]

HERO_FILES = {
    1: "media-generation-hero1-capitol-0-241ef6cb-d8d2-4806-b9bd-19a026dd740d.png",
    2: "media-generation-hero2-kyiv-0-65f916a5-867d-4382-a596-3002de8ae7e6.png",
    3: "media-generation-hero3-clipper-0-75e2e0f0-6524-4c78-bd7b-9737a50766ee.png",
}
# Cover-crop focus (0..1 down the overflow range) per hero tile.
HERO_FOCUS = {1: 0.30, 2: 0.45, 3: 0.08}  # H3: 0.08 keeps dish + body in band


# ---------------------------------------------------------------- helpers
def text_w(font, s):
    return font.getlength(s)


def check_fit(font, s, slot, label):
    """Measure one line; raise loudly if it overflows its slot."""
    w = text_w(font, s)
    if w > slot:
        raise SystemExit(
            "FIT FAIL %s: %.1fpx > %dpx slot: %r" % (label, w, slot, s))
    return w


def wrap_text(text, font, max_width):
    """Greedy word wrap; returns lines that each fit max_width."""
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(font, trial) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        if text_w(font, line) > max_width:
            raise SystemExit("WRAP FAIL: %r exceeds %dpx" % (line, max_width))
    return lines


def cover_crop(img, tw, th, focus=0.5):
    """Scale img to cover (tw, th), then crop; focus picks the vertical band."""
    w, h = img.size
    scale = max(tw / w, th / h)
    nw, nh = int(round(w * scale)), int(round(h * scale))
    img = img.resize((nw, nh), Image.LANCZOS)
    x0 = max(0, (nw - tw) // 2)
    overflow = nh - th
    y0 = int(round(max(0, min(overflow, focus * overflow)))) if overflow > 0 else 0
    return img.crop((x0, y0, x0 + tw, y0 + th))

# ---------------------------------------------------------------- card thumbs
# Ten 54x54 flat icons, one motif per card. Each thumb's dominant colour
# differs from all its neighbours (vertical and horizontal).
THUMB = 54


def thumb_base(bg):
    img = Image.new("RGB", (THUMB, THUMB), bg)
    return img, ImageDraw.Draw(img)


def thumb_tower():
    """4 — air-traffic control tower."""
    img, d = thumb_base((168, 200, 216))
    d.rectangle([0, 44, 54, 54], fill=(120, 140, 130))  # ground
    d.rectangle([24, 16, 30, 44], fill=(61, 74, 84))    # shaft
    d.rectangle([18, 10, 36, 16], fill=(44, 62, 80))    # cab
    d.rectangle([20, 12, 34, 14], fill=(247, 242, 231))  # cab windows
    d.ellipse([34, 2, 44, 10], fill=(176, 58, 46))       # radar dish
    d.line([34, 8, 30, 12], fill=(44, 62, 80), width=2)
    for y in (22, 28, 34, 40):
        d.rectangle([25, y, 29, y + 2], fill=(247, 242, 231))
    return img


def thumb_shield():
    """5 — NATO shield with four-point star."""
    img, d = thumb_base((44, 74, 107))
    d.polygon([(12, 8), (42, 8), (42, 28), (27, 48), (12, 28)], fill=(247, 242, 231))
    d.polygon([(27, 14), (31, 25), (27, 36), (23, 25)], fill=(44, 74, 107))
    d.polygon([(16, 25), (27, 21), (38, 25), (27, 29)], fill=(44, 74, 107))
    return img


def thumb_un():
    """6 — UN headquarters slab."""
    img, d = thumb_base((200, 200, 200))
    d.rectangle([0, 44, 54, 54], fill=(150, 150, 150))
    d.rectangle([16, 6, 34, 44], fill=(91, 122, 153))   # slab
    for y in range(10, 42, 5):
        d.line([18, y, 32, y], fill=(247, 242, 231), width=2)
    d.rectangle([36, 26, 50, 44], fill=(120, 140, 160))  # wing
    for y in range(30, 42, 5):
        d.line([38, y, 48, y], fill=(247, 242, 231), width=2)
    return img


def thumb_bridge():
    """7 — wildlife bridge over a road."""
    img, d = thumb_base((123, 175, 107))
    d.rectangle([0, 40, 54, 54], fill=(74, 74, 74))      # road
    d.line([0, 47, 54, 47], fill=(247, 242, 231), width=2)
    d.arc([4, 18, 50, 52], 180, 360, fill=(247, 242, 231), width=6)
    d.rectangle([6, 34, 9, 40], fill=(90, 130, 80))
    d.rectangle([45, 34, 48, 40], fill=(90, 130, 80))
    d.ellipse([8, 12, 16, 20], fill=(60, 120, 60))
    d.ellipse([38, 10, 46, 18], fill=(60, 120, 60))
    return img


def thumb_elephant():
    """8 — elephant silhouette, side view."""
    img, d = thumb_base((216, 154, 91))
    d.rectangle([0, 44, 54, 54], fill=(180, 130, 70))
    d.ellipse([12, 18, 36, 38], fill=(107, 74, 47))      # body
    d.ellipse([32, 16, 44, 30], fill=(107, 74, 47))      # head
    d.polygon([(42, 26), (46, 40), (42, 40)], fill=(107, 74, 47))  # trunk
    d.ellipse([30, 14, 38, 24], fill=(140, 100, 65))     # ear
    for x in (16, 22, 28, 34):
        d.rectangle([x, 36, x + 3, 46], fill=(107, 74, 47))
    d.line([44, 28, 48, 26], fill=(255, 255, 255), width=2)  # tusk
    return img


def thumb_thermometer():
    """9 — thermometer, red on red."""
    img, d = thumb_base((192, 57, 43))
    d.rounded_rectangle([22, 6, 32, 40], radius=5, fill=(255, 255, 255))
    d.ellipse([17, 36, 37, 52], fill=(255, 255, 255))    # bulb
    d.ellipse([21, 40, 33, 48], fill=(192, 57, 43))      # bulb fill
    d.rectangle([25, 14, 29, 40], fill=(192, 57, 43))    # column
    for y in (12, 20, 28):
        d.line([32, y, 37, y], fill=(255, 255, 255), width=2)
    return img


def thumb_derrick():
    """10 — oil derrick silhouette."""
    img, d = thumb_base((61, 74, 84))
    d.rectangle([0, 46, 54, 54], fill=(40, 50, 58))
    d.line([14, 46, 24, 10], fill=(247, 242, 231), width=3)
    d.line([40, 46, 30, 10], fill=(247, 242, 231), width=3)
    d.line([24, 10, 30, 10], fill=(247, 242, 231), width=3)
    for y in (18, 26, 34, 42):
        d.line([17, y, 37, y], fill=(247, 242, 231), width=2)
    d.rectangle([25, 4, 29, 10], fill=(247, 242, 231))
    return img


def thumb_ballot():
    """11 — ballot box with a slip going in."""
    img, d = thumb_base((123, 107, 175))
    d.polygon([(16, 16), (30, 6), (40, 16)], fill=(255, 255, 255))  # slip
    d.rectangle([12, 22, 42, 48], fill=(247, 242, 231))  # box
    d.rectangle([12, 22, 42, 28], fill=(220, 210, 190))  # lid
    d.rectangle([22, 24, 32, 26], fill=(26, 26, 26))     # slot
    d.line([18, 38, 24, 44], fill=(176, 58, 46), width=3)
    d.line([24, 44, 34, 32], fill=(176, 58, 46), width=3)
    return img


def thumb_plane():
    """12 — aeroplane, side view, nose right (redrawn: fish-look fixed)."""
    img, d = thumb_base((232, 163, 61))
    d.rectangle([0, 46, 54, 54], fill=(200, 140, 40))   # ground shadow
    d.polygon([(8, 26), (12, 14), (17, 26)], fill=(255, 255, 255))  # tail fin
    d.ellipse([8, 24, 46, 31], fill=(255, 255, 255))    # fuselage
    d.polygon([(44, 24), (51, 27), (44, 31)], fill=(255, 255, 255))  # nose
    d.polygon([(22, 29), (30, 44), (35, 44), (29, 29)], fill=(255, 255, 255))  # wing
    d.ellipse([38, 25, 44, 29], fill=(61, 74, 84))      # cockpit
    d.line([12, 27, 36, 27], fill=(232, 163, 61), width=1)  # cheatline
    return img


def thumb_camera():
    """13 — television camera / TV set with antenna."""
    img, d = thumb_base((61, 139, 139))
    d.line([27, 12, 20, 4], fill=(26, 26, 26), width=2)
    d.line([27, 12, 34, 4], fill=(26, 26, 26), width=2)
    d.rounded_rectangle([10, 12, 44, 42], radius=4, fill=(44, 62, 80))
    d.rectangle([15, 17, 33, 37], fill=(168, 200, 216))  # screen
    d.ellipse([36, 30, 41, 35], fill=(176, 58, 46))      # record dot
    d.rectangle([36, 20, 41, 25], fill=(247, 242, 231))
    d.line([20, 42, 16, 50], fill=(26, 26, 26), width=2)
    d.line([34, 42, 38, 50], fill=(26, 26, 26), width=2)
    return img


THUMBS = {4: thumb_tower, 5: thumb_shield, 6: thumb_un, 7: thumb_bridge,
          8: thumb_elephant, 9: thumb_thermometer, 10: thumb_derrick,
          11: thumb_ballot, 12: thumb_plane, 13: thumb_camera}


# ---------------------------------------------------------------- map
MAP_X0, MAP_X1 = 16, 278
MAP_Y0, MAP_Y1 = 810, 958
PIN_D = 18          # pin diameter (build-log K3: 22px does not fit 28 pins)
PIN_MIN = 19        # minimum centre distance after nudging


def project(lon, lat):
    x = MAP_X0 + (lon + 170.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (75.0 - lat) / 135.0 * (MAP_Y1 - MAP_Y0)
    return [x, y]


def nudge(points):
    """Push overlapping pin centres apart; keep them inside the map box."""
    pts = [list(p) for p in points]
    for _ in range(200):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = (dx * dx + dy * dy) ** 0.5
                if dist < PIN_MIN and dist > 0.001:
                    push = (PIN_MIN - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
                    moved = True
                elif dist <= 0.001:
                    pts[j][0] += 2.0
                    pts[j][1] += 2.0
                    moved = True
        for p in pts:
            p[0] = min(max(p[0], MAP_X0 + PIN_D / 2), MAP_X1 - PIN_D / 2)
            p[1] = min(max(p[1], MAP_Y0 + PIN_D / 2), MAP_Y1 - PIN_D / 2)
        if not moved:
            break
    return pts


def draw_pin(d, cx, cy, num):
    r = PIN_D / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=1)
    f = DJ_SANS_B(12)
    d.text((cx, cy), str(num), font=f, fill=WHITE, anchor="mm")


def draw_map(d):
    """World map + 28 geographic pins + legend (SPACE 3,26; WORLD 9,32)."""
    for poly in CONTINENTS:
        pts = [tuple(project(lon, lat)) for lon, lat in poly]
        d.polygon(pts, fill=MAP_FILL, outline=MAP_LINE)
    projected = [project(lon, lat) for _, lon, lat in PINS]
    placed = nudge(projected)
    for (num, _, _), (cx, cy) in zip(PINS, placed):
        draw_pin(d, cx, cy, num)
    return placed

# ---------------------------------------------------------------- composition
FIT = []  # (label, width, slot) for the final fit report


def check_fit_report(font, s, slot, label):
    w = check_fit(font, s, slot, label)
    FIT.append((label, round(w, 1), slot))
    return w


def build():
    img = Image.new("RGB", (1024, 1024), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    check_fit_report(SERIF_B(46), MASTHEAD, 992, "masthead")
    d.text((512, 2), MASTHEAD, font=SERIF_B(46), fill=INK, anchor="ma")
    check_fit_report(SANS_B(19), DATE_LINE, 992, "date line")
    d.text((512, 54), DATE_LINE, font=SANS_B(19), fill=RED, anchor="ma")

    # ---- H1 banner
    check_fit_report(SANS_B(20), H1_KICKER, 560, "H1 kicker")
    d.text((16, 92), H1_KICKER, font=SANS_B(20), fill=RED, anchor="la")
    check_fit_report(SERIF_B(44), H1_HEADLINE, 560, "H1 headline")
    d.text((16, 114), H1_HEADLINE, font=SERIF_B(44), fill=INK, anchor="la")
    deck_lines = wrap_text(H1_DECK, SERIF(20), 560)
    if len(deck_lines) > 2:
        raise SystemExit("FIT FAIL H1 deck: %d lines > 2" % len(deck_lines))
    for i, line in enumerate(deck_lines):
        d.text((16, 158 + i * 24), line, font=SERIF(20), fill=INK, anchor="la")
    check_fit_report(SANS_B(16), H1_SOURCE, 560, "H1 source")
    d.text((16, 216), H1_SOURCE, font=SANS_B(16), fill=INK, anchor="la")
    hero1 = Image.open(os.path.join(ASSETS, HERO_FILES[1])).convert("RGB")
    img.paste(cover_crop(hero1, 392, 158, HERO_FOCUS[1]), (600, 94))

    # ---- H2 / H3
    hero2 = Image.open(os.path.join(ASSETS, HERO_FILES[2])).convert("RGB")
    hero3 = Image.open(os.path.join(ASSETS, HERO_FILES[3])).convert("RGB")
    img.paste(cover_crop(hero2, 480, 80, HERO_FOCUS[2]), (16, 270))
    img.paste(cover_crop(hero3, 480, 80, HERO_FOCUS[3]), (528, 270))
    for x0, kicker, headline, deck in (
            (16, H2_KICKER, H2_HEADLINE, H2_DECK),
            (528, H3_KICKER, H3_HEADLINE, H3_DECK)):
        check_fit_report(SANS_B(16), kicker, 480, "hero kicker %s" % kicker)
        d.text((x0, 354), kicker, font=SANS_B(16), fill=RED, anchor="la")
        check_fit_report(SERIF_B(28), headline, 480, "hero headline")
        d.text((x0, 373), headline, font=SERIF_B(28), fill=INK, anchor="la")
        check_fit_report(SERIF(18), deck, 470, "hero deck")
        d.text((x0, 404), deck, font=SERIF(18), fill=INK, anchor="la")

    # ---- big-number strip (number over label, centred per cell)
    for i, (num, label) in enumerate(BIG_NUMBERS):
        cx = int((i + 0.5) * 1024 / 5)
        check_fit_report(DJ_SERIF_B(30), num, 198, "big number %s" % num)
        d.text((cx, 432), num, font=DJ_SERIF_B(30), fill=RED, anchor="ma")
        check_fit_report(SERIF(16), label, 198, "big label")
        d.text((cx, 466), label, font=SERIF(16), fill=INK, anchor="ma")

    # ---- region strip
    check_fit_report(SANS_B(17), REGION_STRIP, 992, "region strip")
    d.text((512, 492), REGION_STRIP, font=SANS_B(17), fill=INK, anchor="ma")

    # ---- cards 4–13 (rows of 54px; left col 4,6,8,10,12; right col 5,7,9,11,13)
    rows = [518, 572, 626, 680, 734]
    for r, (left, right) in enumerate(
            [(CARDS[0], CARDS[1]), (CARDS[2], CARDS[3]), (CARDS[4], CARDS[5]),
             (CARDS[6], CARDS[7]), (CARDS[8], CARDS[9])]):
        y0 = rows[r]
        for (num, kicker, headline, deck), tx in (
                (left, 78), (right, 590)):
            thumb_x = 16 if tx == 78 else 528
            img.paste(THUMBS[num](), (thumb_x, y0))
            check_fit_report(SANS_B(16), kicker, 418, "card %d kicker" % num)
            d.text((tx, y0), kicker, font=SANS_B(16), fill=RED, anchor="la")
            hfont = DJ_SERIF_B(24) if num == 12 else SERIF_B(24)
            check_fit_report(hfont, headline, 418, "card %d headline" % num)
            d.text((tx, y0 + 14), headline, font=hfont, fill=INK, anchor="la")
            check_fit_report(SERIF(16), deck, 418, "card %d deck" % num)
            d.text((tx, y0 + 34), deck, font=SERIF(16), fill=INK, anchor="la")

    # ---- bottom band: map + MORE STORIES + DATE CHECK
    check_fit_report(SANS_B(16), "WHERE THE NEWS HAPPENED", 262, "map title")
    d.text((16, 792), "WHERE THE NEWS HAPPENED", font=SANS_B(16), fill=INK, anchor="la")
    placed = draw_map(d)
    # legend, one row: SPACE (3, 26) and WORLD (9, 32)
    ly = 966
    for k, n in enumerate((3, 26)):
        draw_pin(d, 25 + k * 24, ly + 9, n)
    d.text((72, ly), "SPACE", font=SANS_B(16), fill=INK, anchor="la")
    for k, n in enumerate((9, 32)):
        draw_pin(d, 151 + k * 24, ly + 9, n)
    d.text((198, ly), "WORLD", font=SANS_B(16), fill=INK, anchor="la")

    check_fit_report(SANS_B(18), "MORE STORIES", 552, "MORE title")
    d.text((294, 792), "MORE STORIES", font=SANS_B(18), fill=INK, anchor="la")
    for col, items in ((294, MORE_ITEMS[:10]), (574, MORE_ITEMS[10:])):
        for i, (num, city, fact) in enumerate(items):
            y = 814 + i * 18
            d.rectangle([col, y, col + 22, y + 17], fill=RED)
            d.text((col + 11, y + 8.5), str(num), font=DJ_SANS_B(16),
                   fill=WHITE, anchor="mm")
            city_w = check_fit_report(CITY_B(16), city, 120, "MORE city %d" % num)
            d.text((col + 26, y), city, font=CITY_B(16), fill=RED, anchor="la")
            fx = col + 26 + city_w + 6
            total = fx + text_w(SERIF(16), fact) - col
            if total > 272:
                raise SystemExit("FIT FAIL MORE %d: %.1fpx > 272px" % (num, total))
            FIT.append(("MORE %d total" % num, round(total, 1), 272))
            d.text((fx, y), fact, font=SERIF(16), fill=INK, anchor="la")

    check_fit_report(SANS_B(18), "DATE CHECK", 146, "DATE CHECK title")
    d.text((862, 792), "DATE CHECK", font=SANS_B(18), fill=RED, anchor="la")
    for i, item in enumerate(DATE_CHECK_ITEMS):
        check_fit_report(SERIF(16), item, 146, "DATE CHECK item")
        d.text((862, 816 + i * 19), item, font=SERIF(16), fill=INK, anchor="la")
    foot_lines = wrap_text(DATE_CHECK_FOOTER, SERIF(16), 146)
    for i, line in enumerate(foot_lines):
        d.text((862, 916 + i * 19), line, font=SERIF(16), fill=INK, anchor="la")

    # ---- dividers (drawn last so they sit on top of tile edges)
    d.line([0, 78, 1024, 78], fill=INK, width=2)
    d.line([0, 268, 1024, 268], fill=INK, width=2)
    d.line([0, 428, 1024, 428], fill=INK, width=2)
    d.line([0, 518, 1024, 518], fill=INK, width=2)
    d.line([0, 788, 1024, 788], fill=INK, width=2)
    d.line([0, 992, 1024, 992], fill=INK, width=2)
    d.line([0, 486, 1024, 486], fill=GREY_RULE, width=1)
    d.line([512, 518, 512, 788], fill=GREY_RULE, width=1)
    for y in (572, 626, 680, 734):
        d.line([16, y, 1008, y], fill=GREY_RULE, width=1)
    d.line([286, 788, 286, 992], fill=GREY_RULE, width=1)
    d.line([854, 788, 854, 992], fill=GREY_RULE, width=1)

    # ---- footer
    check_fit_report(SANS_B(16), FOOTER, 992, "footer")
    d.text((512, 995), FOOTER, font=SANS_B(16), fill=INK, anchor="ma")

    # ---- frame
    d.rectangle([0, 0, 1023, 1023], outline=INK, width=3)
    return img, placed


def save(img, out_path):
    """PNG if it fits 1 MiB, else JPEG q92; assert the result fits."""
    import io
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    data = buf.getvalue()
    fmt = "PNG"
    if len(data) > 1048576:
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=92)
        data = buf.getvalue()
        fmt = "JPEG"
    if len(data) > 1048576:
        raise SystemExit("SIZE FAIL: %s still %d bytes > 1 MiB" % (fmt, len(data)))
    with open(out_path, "wb") as f:
        f.write(data)
    return fmt, len(data), hashlib.sha256(data).hexdigest()


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.png")
    img, placed = build()
    fmt, nbytes, sha = save(img, out_path)
    # pin spacing report
    mind = min(
        ((placed[i][0] - placed[j][0]) ** 2 + (placed[i][1] - placed[j][1]) ** 2) ** 0.5
        for i in range(len(placed)) for j in range(i + 1, len(placed)))
    print("pins: %d placed, min centre distance %.1fpx (target >= %d)"
          % (len(placed), mind, PIN_MIN))
    worst = sorted(FIT, key=lambda t: t[1] / t[2], reverse=True)[:8]
    print("tightest fits (width/slot):")
    for label, w, slot in worst:
        print("  %-22s %6.1f / %d  (%.0f%%)" % (label, w, slot, 100 * w / slot))
    print("saved %s: %s, %d bytes, sha256 %s" % (fmt, out_path, nbytes, sha))


if __name__ == "__main__":
    main()
