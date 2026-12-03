#!/usr/bin/env python3
"""Generator entry news-image-20261203 V1 — REBUILD 2 (layout referensi ni29-v122-test).
Ditulis dari nol di sesi ini (bukan salinan generate.py lama).
Program offline + deterministik (stdlib + PIL saja): 2 run byte-identik.
Keluaran: entry.png 1024x1024, <=1 MiB.
Isi = 32 cerita terkunci V1 (brief.md / research/seleksi-N2.md / research/qc-konten.md
di build-v1/). Layout = entry uji kita sendiri ~/workspace/ni29-v122-test/
entry-terbaru-2323.png (sha ad862786, skill v1.22) — 3 hero sejajar, 10 kartu 2x5,
MORE STORIES 3 kolom, peta + daftar bernomor + DATE CHECK + HOW SURE.
Aturan: layout tetap, gambar menyesuaikan layout (isi tile edge-to-edge, tanpa gap,
subjek utuh — Kevin 3 Des 11:05 + 11:07 WIB). Semua string diukur terhadap slotnya;
script GAGAL KERAS bila ada yang meluber (tidak pernah clip/potong diam-diam).
Jalankan: python3 generate.py  (dari folder build-v1-rebuild2/)
"""
import hashlib
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"

PAPER = (247, 242, 231)
INK = (26, 26, 26)
GRAY = (105, 105, 105)
RULE = (180, 175, 165)
LAND = (232, 220, 192)
LAND_LINE = (160, 150, 135)
RED = (176, 58, 46)

REGION_COLORS = {
    "NA": (31, 78, 121), "SA": (46, 125, 50), "EU": (176, 58, 46),
    "AF": (192, 86, 33), "ME": (107, 63, 160), "AS": (15, 118, 110),
    "OC": (124, 74, 33), "SPACE": (26, 26, 26), "GLOBAL": (107, 114, 128),
}
STATUS_COLORS = {
    "OFFICIAL": (46, 125, 50), "CONFIRMED": (31, 78, 121),
    "REPORTED": (183, 121, 31), "CLAIM": (176, 58, 46),
}

FDIR = "/usr/share/fonts/truetype/liberation/"
FD = "/usr/share/fonts/truetype/dejavu/"
NOTO = "/usr/share/fonts/truetype/noto/"

def font(path, size):
    return ImageFont.truetype(path, size)

SERIF_B = lambda s: font(FDIR + "LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font(FDIR + "LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font(FDIR + "LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font(FDIR + "LiberationSans-Bold.ttf", s)
SANS = lambda s: font(FDIR + "LiberationSans-Regular.ttf", s)
DEJAVU_B = lambda s: font(FD + "DejaVuSans-Bold.ttf", s)
# masthead: Noto Serif Display CondensedLight — Didone ringan seperti referensi
NSD_CL = lambda s: font(NOTO + "NotoSerifDisplay-CondensedLight.ttf", s)

# ---------------------------------------------------------------- data terkunci
REGIONS = [("N. AMERICA", 7, "NA"), ("S. AMERICA", 2, "SA"), ("EUROPE", 6, "EU"),
           ("AFRICA", 4, "AF"), ("M. EAST", 2, "ME"), ("ASIA", 6, "AS"),
           ("OCEANIA", 2, "OC"), ("SPACE", 2, "SPACE"), ("GLOBAL", 1, "GLOBAL")]

TIMELINE = [("00:07", "WASHINGTON"), ("00:14", "MOSCOW"), ("01:58", "BOTSWANA"),
            ("02:06", "CALIFORNIA"), ("03:18", "MEDELL\u00cdN"), ("20:14", "CLIPPER")]

HEROES = [
    dict(kicker="PEACE TALKS", status="OFFICIAL",
         headline="PEACE TALKS \u201cVERY POSITIVE\u201d",
         deck="Witkoff and Kushner brief the Senate for the first time; Kushner: \u2018very positive\u2019.",
         source="WASHINGTON \u00b7 Reuters", art="capitol"),
    dict(kicker="UKRAINE", status="REPORTED",
         headline="24 KILLED AS RUSSIA STRIKES",
         deck="A day of attacks across Ukraine \u2014 the German embassy in Kyiv is damaged.",
         source="KYIV \u00b7 Jabulani Radio", art="kyiv"),
    dict(kicker="SPACE", status="OFFICIAL",
         headline="SPACECRAFT SWINGS BY EARTH",
         deck="Europa Clipper passes 3,200 km above Earth at 20:14 GMT, all nine instruments on.",
         source="20:14 GMT \u00b7 NASA", art="clipper"),
]

# tag, kicker, status, headline, deck, source, chip, art, region
CARDS = [
    ("4", "AIR SAFETY", "REPORTED", "AMERICA\u2019S AIR SYSTEM \u2018FAILING\u2019",
     "Transport secretary: the system is failing.", "WASHINGTON \u00b7 ~00:07 UTC \u00b7 tafs",
     "FAILING", "tower", "NA"),
    ("5", "NATO", "REPORTED", "RUSSIA \u2018STRUGGLING\u2019",
     "NATO: Moscow struggles; war hits Ukraine\u2019s cities.", "BRUSSELS \u00b7 ~00:07 UTC \u00b7 tafs",
     "FRONT", "shield", "EU"),
    ("6", "U.N. CHIEF", "REPORTED", "RACE FOR U.N. CHIEF STALLS",
     "Nusseibeh gains; Espinosa pulls out.", "NEW YORK \u00b7 ~00:07 UTC \u00b7 tafs",
     "PULLS OUT", "un", "NA"),
    ("7", "WILDLIFE", "REPORTED", "WILDLIFE BRIDGE OPENS",
     "California opens the largest ecoduct on Earth.", "CALIFORNIA \u00b7 ~02:06 UTC \u00b7 tafs",
     "LONGEST", "bridge", "NA"),
    ("8", "ELEPHANTS", "REPORTED", "41 ELEPHANTS FOUND DEAD",
     "At least 41 elephants die in Botswana\u2019s Kalahari.", "BOTSWANA \u00b7 ~01:58 UTC \u00b7 tafs",
     "41", "elephant", "AF"),
    ("9", "CLIMATE", "REPORTED", "NOVEMBER PASSES 2\u00b0C",
     "First month ever above 2\u00b0C pre-industrial.", "GLOBAL \u00b7 ~02:11 UTC \u00b7 tafs",
     "2\u00b0C", "thermometer", "GLOBAL"),
    ("10", "OIL", "CONFIRMED", "KENYA\u2019S OIL ERA BEGINS",
     "Oil flows in Turkana after a 15-year wait.", "TURKANA \u00b7 East African",
     "20,000", "derrick", "AF"),
    ("11", "VOTE", "CONFIRMED", "BOUGAINVILLE VOTE: NO",
     "PNG parliament rejects independence, 81\u201325.", "PORT MORESBY \u00b7 PINA",
     "81\u201325", "ballot", "OC"),
    ("12", "AIR INDIA", "REPORTED", "11,500 CR FOR AIR INDIA",
     "Tata Sons approves a huge capital infusion.", "INDIA \u00b7 jagranjosh",
     "\u20b911,500 CR", "plane", "AS"),
    ("13", "BBC", "REPORTED", "BBC REVIEWS OWN COVERAGE",
     "Review of Israeli-Palestinian reporting begins.", "LONDON \u00b7 ~02:33 UTC \u00b7 tafs",
     "REVIEW", "tv", "EU"),
]

# tag, kota, region, headline, deck(+sumber), status
MORE = [
    ("14", "MOSCOW", "EU", "Putin meets Pakistan PM", "Putin meets Pakistan PM in Moscow. \u2014 tafs", "REPORTED"),
    ("15", "MEDELL\u00cdN", "SA", "Runner critical after crash", "Runner critical after Colombia crash. \u2014 tafs", "REPORTED"),
    ("16", "LA PAZ", "SA", "Tear gas at drivers\u2019 strike", "Tear gas at drivers on strike day 3. \u2014 tafs", "REPORTED"),
    ("17", "WASHINGTON", "NA", "Hackers breach Cloud One", "Hackers breach USAF Cloud One. \u2014 Air Media", "REPORTED"),
    ("18", "DHAKA", "AS", "Hasina sets Dec 16 return", "Hasina to return Dec 16. \u2014 Air Media", "REPORTED"),
    ("19", "OTTAWA", "NA", "AI cyberattacks hit Canada", "AI attacks hit Canada. \u2014 jagranjosh", "REPORTED"),
    ("20", "LONDON", "EU", "Falklands drilling bid fails", "Falklands oil bid rejected. \u2014 Air Media", "REPORTED"),
    ("21", "WEST BANK", "ME", "Settlers burn churches", "Settlers burn churches. \u2014 Air Media", "REPORTED"),
    ("22", "VATICAN", "ME", "Vatican warns on Christians", "Holy Land Christians at risk. \u2014 tafs", "REPORTED"),
    ("23", "PARIS", "EU", "UNESCO lists traditions", "UNESCO lists Christmas traditions. \u2014 tafs", "REPORTED"),
    ("24", "TEXAS", "NA", "Judge halts execution", "Judge halts Hasan execution. \u2014 Air Media", "REPORTED"),
    ("25", "BEIJING", "AS", "Kim ends state visit", "Kim heads home as visit ends. \u2014 WSJ", "CONFIRMED"),
    ("26", "BERLIN", "SPACE", "Hera shows DART crater", "Hera shows Dimorphos crater. \u2014 phys.org", "REPORTED"),
    ("27", "NAIROBI", "AF", "Mpox, Ebola, cholera in Kenya", "Mpox, Ebola, cholera cases. \u2014 Adriel Media", "REPORTED"),
    ("28", "PACIFIC", "OC", "Albacore limit set", "Albacore limit set at 56,096 t. \u2014 PINA", "REPORTED"),
    ("29", "CAPE TOWN", "AF", "Sevens heads to Cape Town", "Sevens in Cape Town, 10th year. \u2014 PINA", "REPORTED"),
    ("30", "MANILA", "AS", "Philippines tracks 33 vessels", "33 Chinese vessels tracked. \u2014 Republika PH", "REPORTED"),
    ("31", "TASHKENT", "AS", "Indian boxers reach finals", "Boxers in World Cup finals. \u2014 educationtimes", "REPORTED"),
    ("32", "WORLD", "AS", "Gukesh trails Sindarov", "Gukesh trails Sindarov. \u2014 educationtimes", "REPORTED"),
]

DATECHECK = [
    "Every story on this page happened or was first reported on Thursday 3 December 2026.",
    "Hours are UTC report times; \u2248 means estimated from the report time. Clipper flew by at 20:14 GMT.",
]
HOWSURE = [
    ("OFFICIAL", "from the government or body itself"),
    ("CONFIRMED", "two or more independent outlets"),
    ("REPORTED", "reported, not fully verified"),
    ("CLAIM", "one side\u2019s claim, unverified"),
]
MAP_LINES = [
    "1 Washington \u00b7 2 Kyiv \u00b7 3 Atlantic \u00b7 4 Washington \u00b7 5 Brussels \u00b7 6 New York",
    "7 California \u00b7 8 Botswana \u00b7 10 Turkana \u00b7 11 Bougainville \u00b7 12 New Delhi \u00b7 13 London",
    "9, 32 \u2014 no place on the map",
]
# pin peta: (nomor cerita, lat, lon, label) — hanya cerita bergambar yang punya venue
PINS = [
    (1, 38.9, -77.0), (2, 50.45, 30.52), (3, 12.0, -40.0), (4, 38.9, -77.0),
    (5, 50.85, 4.35), (6, 40.7, -74.0), (7, 36.5, -119.5), (8, -22.0, 24.0),
    (10, 3.5, 36.0), (11, -6.0, 155.0), (12, 28.6, 77.2), (13, 51.5, -0.1),
]

# ---------------------------------------------------------------- helper ukur
def text_w(f, s):
    return f.getlength(s)

def wrap(f, text, width, max_lines, label):
    """Bungkus kata-per-kata. GAGAL KERAS bila tidak muat (return None -> raise)."""
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(f, trial) <= width:
            cur = trial
        else:
            if not cur:
                raise SystemExit(f"GAGAL: '{label}' kata '{wd}' lebih lebar dari slot {width}px")
            lines.append(cur)
            cur = wd
            if len(lines) >= max_lines:
                raise SystemExit(f"GAGAL: '{label}' tidak muat ({max_lines} baris, {width}px): {text!r}")
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        raise SystemExit(f"GAGAL: '{label}' tidak muat ({max_lines} baris, {width}px): {text!r}")
    return lines

def fit_one(f, text, width, label):
    if text_w(f, text) > width:
        raise SystemExit(f"GAGAL: '{label}' satu baris tidak muat ({text_w(f, text):.0f} > {width}px): {text!r}")

def draw_text_block(d, lines, x, y, f, leading, color=INK):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=color)
        y += leading
    return y

def chip(d, x, y, text, f, bg, fg=(255, 255, 255), pad_x=6, pad_y=3):
    wdt = int(text_w(f, text)) + 2 * pad_x
    hgt = f.size + 2 * pad_y
    d.rectangle([x, y, x + wdt, y + hgt], fill=bg)
    d.text((x + pad_x, y + pad_y), text, font=f, fill=fg)
    return wdt, hgt

# ---------------------------------------------------------------- gambar
def vgrad(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img

def down(img4, w, h):
    return img4.resize((w, h), Image.LANCZOS)

def lcg(seed, n):
    """Deret deterministik (bukan random acak) untuk posisi bintang."""
    out, x = [], seed
    for _ in range(n):
        x = (1103515245 * x + 12345) % (2 ** 31)
        out.append(x / (2 ** 31))
    return out

def draw_capitol():
    W4, H4 = 1292, 368
    # langit sore hangat (bukan pucat): biru baja -> krem keemasan di horizon
    img = vgrad(W4, H4, (168, 196, 218), (245, 226, 190))
    d = ImageDraw.Draw(img)
    # matahari sore kanan + halo lembut
    d.ellipse([1040, 20, 1180, 160], fill=(250, 214, 140))
    d.ellipse([1060, 40, 1160, 140], fill=(252, 226, 165))
    # burung kecil
    for (x, y, s) in [(180, 60, 14), (240, 44, 11), (880, 70, 12)]:
        d.arc([x - s, y - s // 2, x, y + s // 2], 200, 340, fill=(90, 90, 95), width=4)
        d.arc([x, y - s // 2, x + s, y + s // 2], 200, 340, fill=(90, 90, 95), width=4)
    # siluet kota jauh (biru-abu lembut, jendela kecil)
    for (x0, y0, x1, y1) in [(30, 250, 150, 300), (170, 235, 280, 300),
                             (1010, 245, 1130, 300), (1150, 255, 1260, 300)]:
        d.rectangle([x0, y0, x1, y1], fill=(178, 186, 196))
        for wx in range(x0 + 12, x1 - 8, 26):
            for wy in range(y0 + 12, y1 - 10, 24):
                d.rectangle([wx, wy, wx + 8, wy + 10], fill=(210, 216, 222))
    # pohon rindang kiri + kanan
    for (tx, ty, r) in [(150, 250, 70), (240, 265, 52), (1060, 255, 64), (1150, 268, 48)]:
        d.rectangle([tx - 6, ty, tx + 6, 318], fill=(90, 70, 50))
        d.ellipse([tx - r, ty - r - 10, tx + r, ty + r - 10], fill=(66, 110, 66))
        d.ellipse([tx - r + 18, ty - r - 26, tx + r - 8, ty + r - 30], fill=(84, 130, 80))
    # halaman rumput + jalan setapak
    d.rectangle([0, 318, W4, H4], fill=(139, 168, 110))
    d.rectangle([0, 312, W4, 318], fill=(120, 150, 96))
    d.polygon([(600, 368), (692, 368), (660, 318), (632, 318)], fill=(226, 220, 205))
    # tiang bendera di tepi jalan
    for fx in (520, 772):
        d.line([(fx, 258), (fx, 318)], fill=(90, 90, 90), width=4)
        d.rectangle([fx, 258, fx + 34, 276], fill=(178, 58, 46))
        d.rectangle([fx, 258, fx + 14, 276], fill=(31, 78, 121))
        for yy in (262, 268, 274):
            d.line([(fx + 14, yy), (fx + 34, yy)], fill=(255, 255, 255), width=2)
    # gedung Capitol: sayap kiri/kanan + blok tengah + kubah
    body = (248, 246, 240)
    d.rectangle([330, 240, 962, 318], fill=body)
    d.rectangle([300, 262, 330, 318], fill=(238, 236, 230))
    d.rectangle([962, 262, 992, 318], fill=(238, 236, 230))
    # kolom-kolom
    for x in range(360, 940, 44):
        d.rectangle([x, 252, x + 14, 318], fill=(228, 226, 220))
        d.rectangle([x - 3, 248, x + 17, 254], fill=(240, 238, 232))
    # drum + kubah ber-rusuk (garis kipas dari puncak ke tepi kubah)
    d.rectangle([596, 168, 696, 244], fill=body)
    d.pieslice([556, 92, 736, 240], 180, 360, fill=(250, 249, 244))
    for (ex, ey) in [(561, 141), (582, 114), (615, 96), (677, 96), (710, 114), (731, 141)]:
        d.line([(646, 100), (ex, ey)], fill=(210, 208, 202), width=3)
    d.arc([556, 92, 736, 240], 180, 360, fill=(200, 198, 192), width=3)
    d.rectangle([636, 66, 656, 96], fill=(250, 249, 244))
    d.ellipse([628, 52, 664, 78], fill=(250, 249, 244))
    # bendera kecil di puncak
    d.line([(646, 20), (646, 54)], fill=(90, 90, 90), width=3)
    d.rectangle([646, 20, 686, 38], fill=(178, 58, 46))
    d.rectangle([646, 20, 662, 38], fill=(31, 78, 121))
    for yy in (24, 30, 36):
        d.line([(662, yy), (686, yy)], fill=(255, 255, 255), width=2)
    # tangga (3 anak tangga menyempit ke atas)
    for i, (yy, x0, x1) in enumerate([(318, 560, 732), (324, 572, 720), (330, 584, 708)]):
        d.rectangle([x0, yy, x1, yy + 5], fill=(210, 208, 202))
    # orang-orang kecil di halaman (siluet, seperti adegan pemilih di referensi)
    people = [(420, 368, 40, (52, 60, 80)), (470, 368, 34, (90, 60, 55)),
              (830, 368, 38, (52, 60, 80)), (880, 368, 32, (70, 80, 60))]
    for (px, py, ph, col) in people:
        d.ellipse([px - 6, py - ph, px + 6, py - ph + 12], fill=col)
        d.polygon([(px - 8, py), (px + 8, py), (px + 6, py - ph + 12), (px - 6, py - ph + 12)],
                  fill=col)
    return img

def draw_kyiv():
    W4, H4 = 1292, 368
    img = vgrad(W4, H4, (214, 110, 55), (238, 158, 88))
    d = ImageDraw.Draw(img)
    # matahari sore + halo besar
    d.ellipse([980, 10, 1160, 190], fill=(245, 190, 110))
    d.ellipse([1020, 40, 1120, 140], fill=(245, 200, 120))
    d.ellipse([1035, 55, 1105, 125], fill=(250, 214, 140))
    # kolom asap (3 sumber, elips berlapis abu-abu)
    for (x0, y0, x1, y1) in [(150, 90, 300, 140), (200, 60, 330, 105),
                             (700, 100, 830, 150), (750, 70, 860, 115),
                             (60, 130, 170, 165)]:
        d.ellipse([x0, y0, x1, y1], fill=(150, 125, 110))
    for (x0, y0, x1, y1) in [(200, 80, 290, 115), (730, 90, 820, 125)]:
        d.ellipse([x0, y0, x1, y1], fill=(170, 145, 130))
    # skyline: gedung-gedung gelap bervariasi + jendela menyala
    dark = (70, 55, 60)
    for (x0, y0, x1, y1) in [(0, 240, 120, 368), (120, 260, 260, 368),
                             (280, 250, 380, 368), (880, 255, 1000, 368),
                             (1000, 235, 1140, 368), (1140, 250, 1292, 368)]:
        d.rectangle([x0, y0, x1, y1], fill=dark)
    for (bx0, by0, bx1, by1) in [(0, 240, 120, 368), (280, 250, 380, 368),
                                 (1000, 235, 1140, 368), (1140, 250, 1292, 368)]:
        for wx in range(bx0 + 14, bx1 - 10, 30):
            for wy in range(by0 + 14, by1 - 12, 30):
                if (wx + wy) % 60 < 30:
                    d.rectangle([wx, wy, wx + 8, wy + 10], fill=(250, 205, 120))
    # gereja besar: kubah emas (4 bawang) + salib + menara lonceng
    gold = (212, 165, 70)
    for (cx, base) in [(420, 300), (520, 295), (620, 300)]:
        d.rectangle([cx - 26, base - 70, cx + 26, base], fill=(88, 66, 70))
        d.ellipse([cx - 34, base - 118, cx + 34, base - 62], fill=gold)
        d.line([(cx, base - 118), (cx, base - 140)], fill=gold, width=4)
        d.line([(cx - 8, base - 130), (cx + 8, base - 130)], fill=gold, width=3)
    # gereja kecil kanan (2 kubah)
    for (cx, base) in [(800, 305), (860, 305)]:
        d.rectangle([cx - 18, base - 48, cx + 18, base], fill=(88, 66, 70))
        d.ellipse([cx - 24, base - 82, cx + 24, base - 42], fill=gold)
        d.line([(cx, base - 82), (cx, base - 98)], fill=gold, width=3)
    # monumen ramping (siluet)
    d.polygon([(700, 368), (716, 368), (712, 150), (704, 150)], fill=dark)
    d.polygon([(704, 150), (712, 150), (708, 120)], fill=dark)
    # atap depan gelap + cerobong + lampu jalan
    d.rectangle([0, 330, W4, H4], fill=(52, 42, 48))
    for cx in (120, 300, 480, 950, 1180):
        d.rectangle([cx, 312, cx + 10, 330], fill=(52, 42, 48))
    for lx in (90, 340, 560, 900, 1120):
        d.line([(lx, 330), (lx, 352)], fill=(30, 26, 30), width=3)
        d.ellipse([lx - 4, 348, lx + 4, 356], fill=(250, 205, 120))
    return img

def draw_clipper():
    W4, H4 = 1292, 368
    img = vgrad(W4, H4, (10, 22, 48), (24, 52, 88))
    d = ImageDraw.Draw(img)
    # nebula samar (elips biru-ungu sangat gelap)
    for (x0, y0, x1, y1, c) in [(60, 30, 420, 150, (16, 32, 66)),
                                (880, 10, 1240, 120, (20, 34, 72)),
                                (420, 180, 700, 300, (14, 30, 60))]:
        d.ellipse([x0, y0, x1, y1], fill=c)
    # bintang (posisi deterministik) + beberapa bintang berkilau (salib)
    xs, ys, rs = lcg(7, 60), lcg(13, 60), lcg(29, 60)
    for i in range(60):
        x, y, r = int(xs[i] * W4), int(ys[i] * 300), 2 + int(rs[i] * 3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    for (sx, sy, s) in [(180, 60, 10), (480, 40, 8), (1120, 80, 9), (900, 200, 7)]:
        d.line([(sx - s, sy), (sx + s, sy)], fill=(255, 255, 255), width=2)
        d.line([(sx, sy - s), (sx, sy + s)], fill=(255, 255, 255), width=2)
    # Bumi: busur besar + halo atmosfer + sisi malam (bayangan kanan)
    d.ellipse([126, 290, 1166, 1010], fill=(90, 150, 210))
    d.ellipse([146, 300, 1146, 1000], fill=(46, 111, 176))
    d.ellipse([146, 300, 1146, 1000], outline=(120, 170, 220), width=4)
    # bayangan sisi malam (kanan bawah)
    d.ellipse([700, 300, 1146, 1000], fill=(30, 70, 130))
    # daratan + awan (di sisi terang)
    for (x0, y0, x1, y1) in [(300, 330, 480, 370), (700, 340, 900, 380),
                             (950, 325, 1080, 355)]:
        d.ellipse([x0, y0, x1, y1], fill=(74, 124, 80))
    for (x0, y0, x1, y1) in [(200, 345, 420, 362), (600, 360, 860, 375),
                             (880, 335, 1120, 350), (380, 320, 560, 338)]:
        d.ellipse([x0, y0, x1, y1], fill=(235, 240, 245))
    # lintasan putus-putus wahana menuju Bumi
    for t in range(0, 11):
        px = 700 - t * 38
        py = 150 + t * t * 1.1
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(200, 210, 225))
    # Clipper LEBIH BESAR: badan emas (seperti aslinya) + panel surya + boom
    cx, cy = 700, 150
    panel = (28, 52, 110)
    grid = (90, 130, 190)
    gold = (200, 160, 70)
    # panel kiri
    d.polygon([(cx - 380, cy + 46), (cx - 70, cy - 20), (cx - 70, cy + 14), (cx - 380, cy + 80)], fill=panel)
    for t in range(1, 7):
        x0 = cx - 380 + t * 52
        d.line([(x0, cy + 46 - t * 10), (x0, cy + 80 - t * 10)], fill=grid, width=2)
    d.line([(cx - 380, cy + 63), (cx - 70, cy - 3)], fill=grid, width=2)
    # panel kanan
    d.polygon([(cx + 70, cy - 34), (cx + 380, cy - 100), (cx + 380, cy - 66), (cx + 70, cy)], fill=panel)
    for t in range(1, 7):
        x0 = cx + 70 + t * 52
        d.line([(x0, cy - 34 - t * 10), (x0, cy - t * 10)], fill=grid, width=2)
    d.line([(cx + 70, cy - 17), (cx + 380, cy - 83)], fill=grid, width=2)
    # boom magnetometer (batang panjang ke kiri bawah + kotak sensor)
    d.line([(cx - 60, cy + 8), (cx - 190, cy + 90)], fill=(180, 185, 195), width=5)
    d.rectangle([cx - 200, cy + 82, cx - 178, cy + 100], fill=(200, 205, 212))
    # badan pesawat emas
    d.polygon([(cx - 80, cy - 34), (cx + 80, cy - 66), (cx + 90, cy - 20), (cx - 70, cy + 12)], fill=gold)
    d.polygon([(cx - 80, cy - 34), (cx + 80, cy - 66), (cx + 90, cy - 20), (cx - 70, cy + 12)],
              outline=(140, 105, 40), width=2)
    d.rectangle([cx - 40, cy - 40, cx + 40, cy - 28], fill=(226, 230, 235))
    # antena piringan
    d.ellipse([cx - 18, cy - 74, cx + 26, cy - 38], fill=(200, 205, 212))
    d.ellipse([cx - 9, cy - 67, cx + 17, cy - 45], fill=(160, 166, 175))
    return img

HERO_ART = {"capitol": draw_capitol, "kyiv": draw_kyiv, "clipper": draw_clipper}

# ---------------------------------------------------------------- thumbnail 190x54 (digambar 4x = 760x216)
PASTELS = [(232, 228, 200), (214, 228, 222), (228, 218, 232), (222, 232, 240)]

def thumb_base(idx):
    img = Image.new("RGB", (760, 216), PASTELS[idx % 4])
    return img, ImageDraw.Draw(img)

def draw_tower():
    # Menara kontrol + landasan + pesawat + windsock (senja, sistem penerbangan)
    img = Image.new("RGB", (760, 216), (196, 206, 218))
    d = ImageDraw.Draw(img)
    # langit senja lembut + awan + burung
    for y in range(0, 140):
        t = y / 140.0
        c = tuple(int((196, 206, 218)[i] + ((232, 216, 190)[i] - (196, 206, 218)[i]) * t)
                  for i in range(3))
        d.line([(0, y), (760, y)], fill=c)
    for (x0, y0, x1, y1) in [(60, 24, 170, 46), (420, 14, 540, 36), (560, 40, 660, 58)]:
        d.ellipse([x0, y0, x1, y1], fill=(255, 255, 255))
    d.arc([300, 30, 316, 42], 200, 340, fill=(90, 90, 95), width=3)
    d.arc([316, 30, 332, 42], 200, 340, fill=(90, 90, 95), width=3)
    # landasan (aspal + garis tengah + lampu tepi)
    d.rectangle([0, 168, 760, 216], fill=(80, 82, 88))
    d.rectangle([0, 168, 760, 172], fill=(200, 200, 200))
    for x in range(10, 760, 56):
        d.rectangle([x, 190, x + 28, 195], fill=(255, 255, 255))
    for x in range(16, 760, 56):
        d.ellipse([x - 3, 172, x + 3, 178], fill=(250, 205, 120))
    # menara kontrol (kolom + kabin kaca menyala + beacon + antena radar)
    d.rectangle([330, 70, 400, 170], fill=(150, 155, 165))
    d.rectangle([330, 70, 400, 82], fill=(130, 135, 145))
    d.rectangle([330, 110, 400, 118], fill=(130, 135, 145))
    d.polygon([(310, 70), (420, 70), (404, 26), (326, 26)], fill=(70, 78, 92))
    d.rectangle([322, 34, 408, 62], fill=(140, 190, 220))
    for x in range(328, 404, 20):
        d.line([(x, 34), (x, 62)], fill=(70, 78, 92), width=2)
    d.ellipse([356, 6, 374, 24], fill=(178, 58, 46))
    d.ellipse([350, 0, 380, 30], fill=(178, 58, 46))
    d.line([(390, 26), (390, 8)], fill=(60, 60, 60), width=3)
    d.ellipse([384, 2, 398, 16], fill=(200, 200, 200))
    # pesawat di landasan (badan putih + garis biru + jendela + ekor)
    d.polygon([(470, 158), (680, 150), (716, 162), (680, 174), (470, 170)], fill=(245, 246, 248),
              outline=(120, 125, 130))
    d.polygon([(470, 158), (470, 170), (448, 164)], fill=(245, 246, 248),
              outline=(120, 125, 130))
    d.polygon([(640, 150), (664, 106), (688, 108), (672, 150)], fill=(31, 78, 121))
    d.polygon([(540, 168), (590, 196), (620, 196), (580, 168)], fill=(200, 208, 216),
              outline=(120, 125, 130))
    d.line([(478, 158), (680, 151)], fill=(31, 78, 121), width=5)
    for x in range(500, 660, 26):
        d.ellipse([x, 156, x + 9, 163], fill=(31, 78, 121))
    d.ellipse([478, 170, 490, 182], fill=(26, 26, 26))
    d.ellipse([660, 170, 672, 182], fill=(26, 26, 26))
    # windsock oranye
    d.line([(120, 168), (120, 116)], fill=(60, 60, 60), width=4)
    d.polygon([(120, 116), (168, 122), (168, 134), (120, 140)], fill=(230, 120, 40))
    d.line([(120, 122), (168, 128)], fill=(255, 255, 255), width=3)
    return img

def draw_shield():
    img, d = thumb_base(1)
    d.polygon([(380, 12), (520, 40), (520, 120), (380, 204), (240, 120), (240, 40)],
              fill=(31, 78, 121), outline=(255, 255, 255), width=6)
    # bintang kompas 4 arah
    d.polygon([(380, 40), (398, 108), (380, 176), (362, 108)], fill=(255, 255, 255))
    d.polygon([(312, 108), (380, 90), (448, 108), (380, 126)], fill=(255, 255, 255))
    d.ellipse([368, 96, 392, 120], fill=(31, 78, 121))
    return img

def draw_un():
    img, d = thumb_base(2)
    d.rectangle([230, 50, 530, 180], fill=(96, 120, 150))
    for yy in range(62, 172, 18):
        for xx in range(242, 520, 28):
            d.rectangle([xx, yy, xx + 16, yy + 10], fill=(190, 215, 235))
    d.rectangle([230, 50, 530, 62], fill=(70, 92, 122))
    # bendera-bendera kecil
    for i, c in enumerate([(46, 125, 50), (255, 255, 255), (176, 58, 46), (31, 78, 121)]):
        x = 300 + i * 60
        d.line([(x, 180), (x, 150)], fill=(60, 60, 60), width=3)
        d.polygon([(x, 150), (x + 34, 158), (x, 168)], fill=c)
    d.rectangle([0, 180, 760, 216], fill=(120, 140, 110))
    return img

def draw_bridge():
    # Ecoduct: langit + bukit + jalan raya di bawah + jembatan hijau berpohon + rusa menyeberang
    img = Image.new("RGB", (760, 216), (210, 228, 240))
    d = ImageDraw.Draw(img)
    # matahari + awan
    d.ellipse([640, 14, 692, 66], fill=(252, 226, 165))
    for (x0, y0, x1, y1) in [(80, 24, 180, 48), (110, 36, 210, 56), (420, 16, 520, 38)]:
        d.ellipse([x0, y0, x1, y1], fill=(255, 255, 255))
    # bukit hijau di kejauhan
    d.ellipse([-80, 90, 380, 200], fill=(120, 165, 110))
    d.ellipse([420, 80, 840, 200], fill=(100, 150, 100))
    # jalan raya di bawah (aspal + garis putus-putus + mobil)
    d.rectangle([0, 176, 760, 216], fill=(70, 72, 78))
    for x in range(10, 760, 60):
        d.rectangle([x, 194, x + 30, 199], fill=(255, 255, 255))
    # mobil merah + biru
    for (mx, col) in [(150, (178, 58, 46)), (560, (31, 78, 121))]:
        d.rectangle([mx, 178, mx + 56, 192], fill=col)
        d.rectangle([mx + 10, 168, mx + 42, 180], fill=col)
        d.rectangle([mx + 14, 170, mx + 38, 178], fill=(190, 215, 235))
        d.ellipse([mx + 8, 190, mx + 20, 202], fill=(26, 26, 26))
        d.ellipse([mx + 36, 190, mx + 48, 202], fill=(26, 26, 26))
    # jembatan hijau (lengkung ecoduct, mahkota di y~90 tengah) + tepi gelap
    d.pieslice([60, 90, 700, 400], 180, 360, fill=(74, 140, 80))
    d.pieslice([110, 130, 650, 380], 180, 360, fill=(210, 228, 240))
    d.arc([60, 90, 700, 400], 180, 360, fill=(46, 100, 55), width=6)
    d.rectangle([0, 172, 760, 178], fill=(90, 90, 90))
    # semak + pohon DI ATAS dek (kaki menapak tepi atas lengkung)
    for (x, fy, r) in [(160, 133, 22), (230, 108, 26), (520, 108, 24), (600, 133, 20)]:
        d.ellipse([x - r, fy - r - 6, x + r, fy + 6], fill=(46, 125, 50))
        d.ellipse([x - r + 8, fy - r - 14, x + r - 4, fy - 4], fill=(66, 145, 70))
    for (x, fy) in [(300, 95), (450, 95)]:
        d.rectangle([x - 3, fy - 22, x + 3, fy], fill=(90, 70, 50))
        d.ellipse([x - 24, fy - 48, x + 24, fy - 18], fill=(46, 125, 50))
        d.ellipse([x - 14, fy - 56, x + 12, fy - 32], fill=(66, 145, 70))
    # rusa menyeberang di tengah dek (kaki di y~92, badan + tanduk di atas)
    deer = (120, 90, 50)
    d.ellipse([360, 66, 440, 90], fill=deer)
    d.polygon([(428, 70), (448, 46), (458, 50), (442, 74)], fill=deer)
    d.ellipse([444, 38, 464, 56], fill=deer)
    d.line([(450, 42), (444, 28)], fill=deer, width=3)
    d.line([(452, 42), (458, 30)], fill=deer, width=3)
    d.line([(444, 28), (438, 20)], fill=deer, width=2)
    d.line([(458, 30), (464, 22)], fill=deer, width=2)
    for lx in (372, 392, 412, 430):
        d.line([(lx, 88), (lx, 106)], fill=deer, width=5)
    d.ellipse([436, 86, 448, 96], fill=(245, 242, 230))
    return img

def draw_elephant():
    # Savana Kalahari: langit hangat + matahari + akasia + gajah besar + anak gajah
    img = Image.new("RGB", (760, 216), (245, 225, 180))
    d = ImageDraw.Draw(img)
    # langit hangat (gradien vertikal kasar lewat strip)
    for y in range(0, 150):
        t = y / 150.0
        c = tuple(int((245, 225, 180)[i] + ((232, 200, 140)[i] - (245, 225, 180)[i]) * t)
                  for i in range(3))
        d.line([(0, y), (760, y)], fill=c)
    # matahari
    d.ellipse([640, 12, 700, 72], fill=(250, 214, 140))
    d.ellipse([652, 24, 688, 60], fill=(252, 226, 165))
    # pohon akasia (kanopi datar khas savana) kiri + kanan jauh
    for (tx, ty, s) in [(70, 120, 1.0), (700, 130, 0.8)]:
        d.rectangle([tx - 4, ty, tx + 4, 168], fill=(90, 70, 50))
        d.ellipse([tx - 46 * s, ty - 22, tx + 46 * s, ty - 6], fill=(74, 110, 60))
        d.ellipse([tx - 30 * s, ty - 32, tx + 30 * s, ty - 12], fill=(92, 128, 74))
    # tanah kering + rumput
    d.rectangle([0, 168, 760, 216], fill=(205, 175, 120))
    d.rectangle([0, 168, 760, 174], fill=(190, 158, 105))
    for (gx, gy) in [(120, 190), (200, 200), (560, 196), (640, 206), (60, 206), (480, 208)]:
        for dx in (-6, 0, 6):
            d.line([(gx + dx, gy), (gx + dx + 3, gy - 12)], fill=(140, 120, 70), width=2)
    # ---- anak gajah kecil di belakang kiri (memberi kedalaman adegan)
    gray = (150, 150, 152)
    dark = (120, 120, 124)
    d.ellipse([150, 128, 250, 176], fill=(160, 160, 162))
    d.ellipse([228, 122, 280, 168], fill=(160, 160, 162))
    d.ellipse([228, 128, 258, 160], fill=(130, 130, 132))
    for x in (168, 200, 228):
        d.rectangle([x, 162, x + 12, 188], fill=(160, 160, 162))
    d.line([(272, 138), (282, 158), (280, 172)], fill=(160, 160, 162), width=8, joint="curve")
    d.polygon([(268, 152), (286, 158), (266, 162)], fill=(245, 242, 230))
    d.ellipse([262, 132, 270, 140], fill=(26, 26, 26))
    # ---- gajah besar menghadap kanan (subjek utama)
    # badan + perut lebih gelap
    d.ellipse([300, 62, 620, 176], fill=gray)
    d.ellipse([320, 130, 600, 178], fill=(138, 138, 140))
    # kaki (4) + kuku
    for x in (330, 410, 500, 570):
        d.rectangle([x, 140, x + 34, 200], fill=gray)
        for kx in (x + 4, x + 14, x + 24):
            d.arc([kx - 5, 192, kx + 5, 202], 0, 180, fill=(245, 242, 230), width=2)
    # kepala + telinga besar (kipas) + lipatan telinga
    d.ellipse([560, 48, 700, 168], fill=gray)
    d.ellipse([560, 58, 636, 148], fill=dark)
    d.ellipse([572, 70, 624, 136], fill=(132, 132, 134))
    # belalai: tebal, melengkung ke tanah lalu ujung menekuk ke atas
    pts = [(676, 110), (700, 140), (706, 172), (694, 198), (672, 206)]
    d.line(pts, fill=dark, width=30, joint="curve")
    d.line(pts, fill=gray, width=22, joint="curve")
    d.line([(700, 140), (706, 172), (694, 198)], fill=(138, 138, 140), width=6, joint="curve")
    # gading putih melengkung ke atas + mata + ekor
    d.polygon([(648, 148), (700, 166), (700, 178), (652, 164)], fill=(245, 242, 230))
    d.polygon([(640, 158), (668, 170), (644, 172)], fill=(232, 228, 214))
    d.ellipse([636, 84, 654, 102], fill=(26, 26, 26))
    d.ellipse([640, 87, 648, 95], fill=(255, 255, 255))
    d.line([(306, 92), (296, 150)], fill=dark, width=8)
    d.ellipse([288, 148, 306, 170], fill=dark)
    # debu di kaki
    for (dx, dy, r) in [(340, 204, 5), (420, 208, 4), (580, 206, 5), (660, 200, 4)]:
        d.ellipse([dx - r, dy - r, dx + r, dy + r], fill=(220, 195, 150))
    return img

def draw_thermometer():
    img, d = thumb_base(5)
    # termometer besar miring sedikit
    d.rounded_rectangle([330, 30, 400, 170], radius=18, fill=(255, 255, 255),
                        outline=(120, 120, 120), width=4)
    d.ellipse([315, 150, 415, 205], fill=(255, 255, 255), outline=(120, 120, 120), width=4)
    d.rectangle([348, 50, 382, 150], fill=(220, 225, 230))
    d.rectangle([348, 95, 382, 150], fill=(178, 58, 46))
    d.ellipse([330, 158, 400, 200], fill=(178, 58, 46))
    for yy in (60, 85, 110, 135):
        d.line([(400, yy), (420, yy)], fill=(90, 90, 90), width=3)
    return img

def draw_derrick():
    img, d = thumb_base(6)
    dark = (60, 60, 66)
    # rangka A + balok jalan + kepala kuda + penyeimbang
    d.polygon([(300, 190), (360, 60), (420, 190)], outline=dark, width=10)
    d.line([(240, 80), (560, 130)], fill=dark, width=14)
    d.polygon([(540, 118), (590, 132), (585, 160), (545, 150)], fill=dark)
    d.rectangle([240, 130, 290, 190], fill=dark)
    d.line([(560, 132), (560, 190)], fill=dark, width=6)
    d.rectangle([180, 185, 620, 200], fill=dark)
    # tetes minyak
    d.ellipse([640, 90, 668, 122], fill=(40, 40, 44))
    d.polygon([(640, 90), (668, 90), (654, 66)], fill=(40, 40, 44))
    return img

def draw_ballot():
    img, d = thumb_base(7)
    # kotak suara ungu + surat suara + centang hijau
    d.rectangle([280, 90, 480, 200], fill=(107, 63, 160))
    d.rectangle([280, 90, 480, 112], fill=(88, 50, 135))
    d.rectangle([340, 98, 420, 106], fill=(40, 40, 44))
    d.polygon([(360, 100), (400, 30), (440, 40), (410, 100)], fill=(255, 255, 255))
    d.line([(392, 62), (404, 74), (428, 44)], fill=(46, 125, 50), width=8, joint="curve")
    return img

def draw_plane():
    img, d = thumb_base(8)
    white = (245, 246, 248)
    blue = (31, 78, 121)
    # badan + hidung + ekor
    d.polygon([(150, 110), (600, 100), (660, 122), (600, 144), (150, 134)], fill=white,
              outline=(120, 125, 130))
    d.polygon([(150, 110), (150, 134), (120, 122)], fill=white, outline=(120, 125, 130))
    # sirip ekor (tegak) + sayap (diagonal ke bawah)
    d.polygon([(560, 100), (600, 40), (640, 44), (620, 100)], fill=blue)
    d.polygon([(330, 128), (430, 190), (480, 190), (400, 128)], fill=(200, 208, 216),
              outline=(120, 125, 130))
    # garis badan + jendela
    d.line([(160, 112), (600, 104)], fill=blue, width=6)
    for x in range(220, 580, 34):
        d.ellipse([x, 112, x + 12, 122], fill=blue)
    return img

def draw_tv():
    img, d = thumb_base(9)
    d.rounded_rectangle([240, 30, 520, 180], radius=12, fill=(40, 42, 48))
    d.rectangle([268, 52, 452, 158], fill=(140, 190, 220))
    d.polygon([(330, 70), (330, 140), (410, 105)], fill=(178, 58, 46))
    d.ellipse([470, 70, 492, 92], fill=(200, 200, 200))
    d.ellipse([470, 108, 492, 130], fill=(200, 200, 200))
    d.line([(380, 30), (380, 14)], fill=(60, 60, 60), width=5)
    d.line([(380, 14), (420, 4)], fill=(60, 60, 60), width=4)
    d.rectangle([300, 180, 330, 200], fill=(40, 42, 48))
    d.rectangle([430, 180, 460, 200], fill=(40, 42, 48))
    return img

THUMB_ART = {"tower": draw_tower, "shield": draw_shield, "un": draw_un,
             "bridge": draw_bridge, "elephant": draw_elephant,
             "thermometer": draw_thermometer, "derrick": draw_derrick,
             "ballot": draw_ballot, "plane": draw_plane, "tv": draw_tv}

# ---------------------------------------------------------------- peta
CONTINENTS = [
    # Amerika Utara
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 73),
     (-65, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 32), (-85, 30),
     (-90, 29), (-97, 26), (-105, 22), (-110, 24), (-115, 30), (-125, 40),
     (-125, 48), (-135, 58), (-155, 60), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 70), (-30, 70), (-22, 76), (-35, 80), (-55, 78), (-60, 72)],
    # Amerika Selatan
    [(-80, 9), (-75, 10), (-70, 12), (-62, 10), (-55, 6), (-50, 0), (-42, -5),
     (-35, -8), (-40, -15), (-48, -25), (-55, -33), (-62, -40), (-68, -50),
     (-72, -54), (-75, -40), (-73, -30), (-72, -18), (-78, -5), (-80, 3)],
    # Afrika
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (42, -8), (40, -18), (35, -25), (28, -33),
     (20, -35), (15, -27), (12, -18), (8, -2), (9, 4), (-8, 5), (-13, 9), (-17, 12)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (12, 56), (18, 56),
     (21, 55), (25, 58), (28, 60), (30, 62), (35, 65), (45, 68), (55, 70),
     (65, 72), (75, 73), (90, 75), (110, 76), (130, 72), (150, 70), (170, 67),
     (178, 65), (170, 60), (162, 56), (158, 52), (150, 59), (142, 55), (140, 50),
     (135, 43), (130, 42), (127, 40), (122, 38), (120, 32), (115, 25), (110, 20),
     (105, 10), (100, 8), (98, 12), (95, 16), (92, 20), (88, 22), (85, 19),
     (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (58, 25),
     (55, 26), (52, 28), (50, 30), (48, 30), (44, 29), (40, 32), (36, 36),
     (30, 36), (26, 38), (22, 37), (19, 40), (15, 44), (12, 44), (8, 44),
     (3, 43), (-2, 37), (-6, 36), (-9, 37)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    # Indonesia + Papua
    [(95, 5), (98, 2), (102, -2), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (128, -4), (130, -2), (125, 1), (120, 0), (115, 0), (110, 2), (105, 4)],
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -4), (110, -2)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -8), (147, -9),
     (142, -8), (137, -7), (132, -4)],
]

MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 16, 436, 903, 965

def lonlat_to_xy(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (75.0 - lat) / 131.0 * (MAP_Y1 - MAP_Y0)
    return x, y

def resolve_pins(pts, min_dist=15.0, iters=40):
    """Pisahkan pin yang bertumpuk (min jarak pusat 15px). Kembalikan posisi akhir."""
    pos = [list(p) for p in pts]
    for _ in range(iters):
        moved = False
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                dist = (dx * dx + dy * dy) ** 0.5
                if dist < min_dist and dist > 0.01:
                    push = (min_dist - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pos[i][0] -= ux * push; pos[i][1] -= uy * push
                    pos[j][0] += ux * push; pos[j][1] += uy * push
                    moved = True
                elif dist <= 0.01:
                    pos[j][0] += min_dist / 2.0
                    moved = True
        if not moved:
            break
    # jaga tetap di dalam kotak peta
    for p in pos:
        p[0] = max(MAP_X0 + 8, min(MAP_X1 - 8, p[0]))
        p[1] = max(MAP_Y0 + 8, min(MAP_Y1 - 8, p[1]))
    return pos

# ---------------------------------------------------------------- komposisi
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # TIDAK ada bingkai halaman — referensi tidak punya (dihapus 4 Des 05:30 WIB)

    # ---- strip region (rata kiri + justified penuh x=12..1012, seperti referensi;
    # font 12 regular — referensi BUKAN bold; titik Ø8; garis di bawah strip y=21.
    # Strip digeser naik (teks y=9) supaya masthead 68 muat di bawah garis dan di
    # atas label timeline — margin atas 9px vs referensi ~17px, dicatat di log.)
    f_reg = SANS(12)
    parts = []
    for name, n, key in REGIONS:
        tw = text_w(f_reg, f"{name} {n}")
        parts.append((name, n, key, tw))
    content_w = sum(12 + tw for _, _, _, tw in parts)
    span = 1012 - 12
    if content_w > span:
        raise SystemExit(f"GAGAL: strip region {content_w:.0f}px > bentang {span}px")
    gap_extra = (span - content_w) / (len(parts) - 1)
    x = 12
    for name, n, key, tw in parts:
        d.ellipse([x, 9, x + 8, 17], fill=REGION_COLORS[key])
        d.text((round(x + 12), 9), f"{name} {n}", font=f_reg, fill=INK)
        x += 12 + tw + gap_extra
    d.line([(0, 21), (W - 1, 21)], fill=INK, width=1)

    # ---- masthead (Noto Serif Display CondensedLight 68 — referensi ringan,
    # densitas ~16.7% vs ~16.2%, lebar 333 vs 334; SERIF_B(56) terlalu tebal
    # 23.3%. Glif y 25-74 (referensi 42-96 — posisi lebih tinggi karena layout
    # kita tidak punya ruang 17px ekstra di header; lihat log). Offset glif
    # +23 -> digambar di y=2.)
    f_mast = NSD_CL(68)
    d.text((16, 2), "THE WORLD", font=f_mast, fill=INK)
    mast_w = text_w(f_mast, "THE WORLD")
    f_date = SANS_B(18)
    # tanggal tanpa koma (seperti referensi: "SUNDAY 29 NOVEMBER 2026")
    date_s = "THURSDAY 3 DECEMBER 2026"
    d.text((1008 - text_w(f_date, date_s), 34), date_s, font=f_date, fill=INK)
    f_sub = SANS(14)
    sub_s = "32 STORIES \u2022 9 REGIONS \u2022 ONE DAY"
    d.text((1008 - text_w(f_sub, sub_s), 58), sub_s, font=f_sub, fill=GRAY)
    f_tag = SERIF_I(14)
    tag_s = "All the news of Thursday 3 December 2026 \u2014 in one page."
    tag_w = text_w(f_tag, tag_s)
    tag_x = (16 + mast_w + 12 + 1008 - text_w(f_date, date_s) - 12 - tag_w) / 2
    tag_x = max(16 + mast_w + 12, tag_x)
    fit_one(f_tag, tag_s, 1008 - text_w(f_date, date_s) - 12 - (16 + mast_w + 12), "tagline")
    d.text((tag_x, 58), tag_s, font=f_tag, fill=INK)
    # TIDAK ada garis bawah masthead — referensi tidak punya

    # ---- strip timeline (judul/label di y78 — di ATAS garis y98 seperti referensi;
    # JANGAN di y94: titik merah + garis memotong glif teks)
    f_tl = SANS_B(14)
    d.text((16, 78), "THE 3RD, HOUR BY HOUR", font=f_tl, fill=RED)
    d.line([(16, 98), (1008, 98)], fill=GRAY, width=1)
    f_mk = SANS_B(13)
    centers = [265, 400, 530, 660, 795, 945]
    prev_right = 16 + text_w(f_tl, "THE 3RD, HOUR BY HOUR")
    for (tm, city), cx in zip(TIMELINE, centers):
        label = f"{tm} {city}"
        lw = text_w(f_mk, label)
        if cx - lw / 2 < prev_right + 4:
            raise SystemExit(f"GAGAL: label timeline '{label}' bertabrakan")
        d.text((cx - lw / 2, 78), label, font=f_mk, fill=INK)
        d.ellipse([cx - 4, 94, cx + 4, 102], fill=RED)
        prev_right = cx + lw / 2

    # ---- hero (3 kartu sejajar) — tinggi kartu 172: headline 1 baris 19px (referensi 1 baris ~20px)
    for i, h in enumerate(HEROES):
        x0 = 16 + i * 333
        d.rectangle([x0, 108, x0 + 325, 280], outline=INK, width=1)
        art = down(HERO_ART[h["art"]](), 323, 92)
        img.paste(art, (x0 + 1, 109))
        f_chip = SANS_B(12)
        chip(d, x0 + 6, 114, h["kicker"], f_chip, (26, 26, 26))
        st_w = int(text_w(f_chip, h["status"])) + 12
        chip(d, x0 + 324 - st_w - 6, 114, h["status"], f_chip, STATUS_COLORS[h["status"]])
        hl = wrap(SERIF_B(19), h["headline"], 315, 1, f"hero{i+1} headline")
        draw_text_block(d, hl, x0 + 5, 205, SERIF_B(19), 21)
        dk = wrap(SERIF(14), h["deck"], 315, 2, f"hero{i+1} deck")
        draw_text_block(d, dk, x0 + 5, 230, SERIF(14), 15)
        sc = wrap(SANS(11), h["source"], 315, 1, f"hero{i+1} source")
        draw_text_block(d, sc, x0 + 5, 262, SANS(11), 12, color=GRAY)

    # ---- kartu kecil 2x5
    for idx, (tag, kicker, status, hl_s, dk_s, src_s, chip_s, art, region) in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x0 = 16 + col * 200
        y0 = 286 + row * 152
        d.rectangle([x0, y0, x0 + 192, y0 + 148], outline=INK, width=1)
        art_img = down(THUMB_ART[art](), 190, 54)
        img.paste(art_img, (x0 + 1, y0 + 1))
        f_ck = SANS_B(11)
        chip(d, x0 + 5, y0 + 5, kicker, f_ck, (26, 26, 26))
        d.rectangle([x0 + 192 - 5 - 14, y0 + 5, x0 + 192 - 5, y0 + 19],
                    fill=STATUS_COLORS[status])
        # kotak data putih di kiri bawah gambar
        f_dc = SANS_B(11)
        dc_w = int(text_w(f_dc, chip_s)) + 8
        d.rectangle([x0 + 5, y0 + 55 - 17, x0 + 5 + dc_w, y0 + 55 - 2],
                    fill=(255, 255, 255), outline=(120, 120, 120), width=1)
        d.text((x0 + 9, y0 + 55 - 15), chip_s, font=f_dc, fill=INK)
        hl = wrap(SERIF_B(17), hl_s, 182, 2, f"kartu{tag} headline")
        draw_text_block(d, hl, x0 + 5, y0 + 59, SERIF_B(17), 17)
        dk = wrap(SERIF(13), dk_s, 182, 2, f"kartu{tag} deck")
        draw_text_block(d, dk, x0 + 5, y0 + 96, SERIF(13), 14)
        sc = wrap(SANS(11), src_s, 182, 2, f"kartu{tag} source")
        draw_text_block(d, sc, x0 + 5, y0 + 126, SANS(11), 11, color=GRAY)

    # ---- MORE STORIES (judul dulu, garis di bawah judul — seperti referensi;
    # pitch 40 (was 32), kolom 7/6/6 (was 7/7/5); kotak END dihapus — Kevin 05:05 WIB)
    d.text((16, 592), "MORE STORIES \u2014 19 MORE FROM THURSDAY", font=SERIF_B(19), fill=INK)
    f_note = SANS(13)
    note_s = "Number colour = region (see top strip)"
    d.text((1008 - text_w(f_note, note_s), 596), note_s, font=f_note, fill=GRAY)
    d.line([(16, 615), (1008, 615)], fill=INK, width=1)
    cols = [16, 352, 688]
    col_slices = [(0, 7), (7, 13), (13, 19)]
    for ci in range(3):
        a, b = col_slices[ci]
        items = MORE[a:b]
        for ri, (tag, city, region, hl_s, dk_s, status) in enumerate(items):
            x0 = cols[ci]
            y0 = 619 + ri * 40
            # kotak nomor warna region
            d.rectangle([x0, y0, x0 + 19, y0 + 19], fill=REGION_COLORS[region])
            f_num = SANS_B(13)
            num_s = tag
            d.text((x0 + (19 - text_w(f_num, num_s)) / 2, y0 + 2), num_s, font=f_num,
                   fill=(255, 255, 255))
            # baris 1: KOTA + headline
            f_city = SANS_B(14)
            city_w = text_w(f_city, city + " \u00b7 ")
            d.text((x0 + 23, y0 + 1), city + " \u00b7 ", font=f_city, fill=RED)
            hl_w = 320 - 23 - city_w
            fit_one(SERIF_B(14), hl_s, hl_w, f"MORE {tag} headline")
            d.text((x0 + 23 + city_w, y0 + 1), hl_s, font=SERIF_B(14), fill=INK)
            # baris 2: deck + badge
            f_dk = SERIF(12)
            f_bd = SANS_B(10)
            badge_w = int(text_w(f_bd, status)) + 10
            avail = 320 - badge_w - 6
            fit_one(f_dk, dk_s, avail, f"MORE {tag} deck")
            d.text((x0, y0 + 18), dk_s, font=f_dk, fill=INK)
            bx = x0 + text_w(f_dk, dk_s) + 6
            d.rectangle([bx, y0 + 18, bx + badge_w, y0 + 18 + 13],
                        fill=STATUS_COLORS[status])
            d.text((bx + 5, y0 + 19), status, font=f_bd, fill=(255, 255, 255))
    # (kotak END OF THE 3RD dihapus — Kevin 05:05 WIB; ruangnya dipakai napas MORE)

    # ---- bawah: peta + DATE CHECK + HOW SURE + footer
    # (geser naik mengikuti MORE: garis y897, peta 903-965 = 62px tinggi)
    d.line([(0, 897), (W, 897)], fill=INK, width=1)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    true_xy = [lonlat_to_xy(lon, lat) for (_, lat, lon) in PINS]
    nudged = resolve_pins(true_xy)
    f_pin = SANS_B(9)
    for (num, _, _), (tx, ty), (nx, ny) in zip(PINS, true_xy, nudged):
        if abs(nx - tx) > 1 or abs(ny - ty) > 1:
            d.line([(tx, ty), (nx, ny)], fill=GRAY, width=1)
        d.ellipse([nx - 7, ny - 7, nx + 7, ny + 7], fill=RED, outline=(255, 255, 255), width=1)
        ns = str(num)
        d.text((nx - text_w(f_pin, ns) / 2, ny - 5), ns, font=f_pin, fill=(255, 255, 255))
    f_map = SANS(9)
    for li, ln in enumerate(MAP_LINES):
        fit_one(f_map, ln, 420, f"peta baris {li+1}")
        d.text((16, 967 + li * 10), ln, font=f_map, fill=INK)
    # DATE CHECK dalam kotak border 1px (seperti referensi: kotak x 444-1012;
    # referensi y 925-968; kotak kita y 901-961 karena konten lebih longgar —
    # prosa dirapatkan ke leading 13). Judul + prosa TIDAK diubah.
    # Kotak tidak menabrak garis pembatas y=897 (celah 4px) atau HOW SURE.
    d.rectangle([444, 901, 1012, 961], outline=INK, width=1)
    d.text((452, 909), "DATE CHECK", font=SANS_B(16), fill=RED)
    for li, ln in enumerate(DATECHECK):
        fit_one(SERIF(13), ln, 556, f"datecheck {li+1}")
        d.text((452, 927 + li * 13), ln, font=SERIF(13), fill=INK)
    # HOW SURE (grid 2x2) — digeser +6/+7 supaya tidak menabrak kotak DATE CHECK
    d.text((452, 967), "HOW SURE", font=SANS_B(16), fill=INK)
    f_hs = SANS(12)
    grid = [(452, 979, 0), (726, 979, 1), (452, 991, 2), (726, 991, 3)]
    for gx, gy, gi in grid:
        name, desc = HOWSURE[gi]
        d.rectangle([gx, gy + 1, gx + 11, gy + 12], fill=STATUS_COLORS[name])
        txt = f"{name} \u2014 {desc}"
        fit_one(f_hs, txt, 1008 - gx - 17, f"howsure {name}")
        d.text((gx + 17, gy), txt, font=f_hs, fill=INK)
    # footer (digeser 1002 -> 1006 mengikuti geseran HOW SURE)
    f_ft = SANS(11)
    ft = "All images are illustrations drawn by the program; no photographs are used."
    d.text(((W - text_w(f_ft, ft)) / 2, 1006), ft, font=f_ft, fill=GRAY)
    return img

def main():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(MORE) == 19
    assert sum(n for _, n, _ in REGIONS) == 32, "jumlah region harus 32"
    assert len(PINS) == 12, "pin peta harus 12 (cerita bergambar yang punya venue)"
    img = build()
    img.save(OUT, format="PNG")
    data = open(OUT, "rb").read()
    assert len(data) <= 1024 * 1024, f"entry {len(data)} byte > 1 MiB"
    print(f"entry.png: {len(data)} byte, sha256 {hashlib.sha256(data).hexdigest()}")
    print("cerita: 3 hero + 10 kartu + 19 MORE = 32; pin peta 12 + legenda 9, 32")

if __name__ == "__main__":
    main()
