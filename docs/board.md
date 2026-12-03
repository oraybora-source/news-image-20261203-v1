# BOARD — news-image-20261203 V1 REBUILD 2 (layout referensi ni29-v122-test)

Kanvas 1024×1024, margin 16, TANPA bingkai halaman (dihapus 4 Des 05:30 WIB —
referensi tidak punya), kertas krem (247,242,231).
Struktur = entry uji kita sendiri `~/workspace/ni29-v122-test/entry-terbaru-2323.png`
(sha ad862786…, 30 Nov 23:23 WIB, skill v1.22). Isi = 32 cerita terkunci V1
(brief.md / research/seleksi-N2.md / research/qc-konten.md di `build-v1/`) —
hanya layout yang berubah, per Gas Kevin 4 Des 2026 04:50 WIB ("Rebuild aja win,
dari gambar, layout, teks harus pas dengan layout"). Rebuild PENUH dari nol di
folder baru `build-v1-rebuild2/` — `build-v1/` (R2) dan `build-v1-rebuild/`
(rebuild 1) tidak disentuh.

## Pita vertikal (y, file px) — SESUDAH ART PASS + HEADER/DATE CHECK 4 Des 05:30 WIB (entry dfec97ec…)

| Band | y | Isi |
|---|---|---|
| Region strip | 9–21 | 9 zona, titik warna Ø8 + jumlah, Sans 12 REGULAR, rata kiri + justified penuh x12–1012. Garis 1px y21 di bawah strip. 7+2+6+4+2+6+2+2+1 = 32 |
| Masthead | 25–74 | "THE WORLD" Noto Serif Display CondensedLight 68 kiri (glif y25–74, lebar 333); tanggal Sans Bold 18 (tanpa koma, seperti referensi) + "32 STORIES • 9 REGIONS • ONE DAY" Sans 14 kanan; tagline Serif Italic 14. TIDAK ada garis bawah masthead (referensi tidak punya) |
| Timeline | 78–102 | "THE 3RD, HOUR BY HOUR" merah 14 kiri (y78); 6 label jam + kota Sans Bold 13 (y78) di x 265/400/530/660/795/945; garis 1px y98; titik merah Ø8 di garis (y94–102) |
| Hero | 108–280 | 3 kartu 325×172 (x 16/349/682). Gambar 323×92 di dalam; chip kicker (hitam) kiri atas + chip status kanan atas; headline Serif Bold 19, 1 BARIS; deck Serif 14 maks 2 baris; baris sumber Sans 11 abu-abu, 1 baris |
| Kartu baris 1 | 286–434 | 5 kartu 192×148 (x 16/216/416/616/816). Gambar 190×54; chip kicker kiri atas + kotak status 14×14 kanan atas + kotak data putih kiri bawah gambar; headline Serif Bold 17 maks 2 baris; deck Serif 13 maks 2 baris; baris sumber Sans 11 abu-abu maks 2 baris |
| Kartu baris 2 | 438–586 | Sama, kartu 9–13 |
| MORE STORIES | 592–890 | Judul Serif Bold 19 (y592) + catatan kanan Sans 13; garis 1px y615 (DI BAWAH judul, seperti referensi). 19 item, 3 kolom × 320 (x 16/352/688), pitch 40 (7/6/6): kotak nomor 19×19 warna region + kota Sans Bold 14 merah + headline Serif Bold 14 (1 baris) + deck Serif 12 (1 baris) + "— sumber" + badge status Sans Bold 10. Kotak "— END OF THE 3RD —" DIHAPUS (Kevin 05:05 WIB) |
| Bawah | 897–1017 | Garis 1px y897. Peta x16–436 (y903–965, 420×62) + daftar bernomor 3 baris 9px (y967–996); DATE CHECK DALAM KOTAK border 1px x444–1012 y901–961 (judul 16 merah y909 + 2 baris Serif 13 y927/940, leading 13); HOW SURE x452–1008 (judul 16 y967 + grid 2×2 Sans 12 y979/991); footer Sans 11 terpusat y1006 |

## Perbandingan per zona vs referensi (sesudah fix; diukur piksel-per-piksel)

Referensi = `~/workspace/ni29-v122-test/entry-terbaru-2323.png` (sha ad862786…).
"≈" = selisih ≤5px atau tidak terlihat di ukuran tampil.

| Zona | Referensi | Kita (sesudah fix) | Status |
|---|---|---|---|
| Region strip | Rata kiri x12–992, font ~12 regular, titik Ø8, garis 1px di bawah strip (y29) | Rata kiri + justified x12–1012, font Sans 12 regular, titik Ø8, garis 1px y21 | Sama (strip kita mulai y9 vs referensi y17 — margin atas 9px vs ~17px, lihat selisih di bawah) |
| Masthead | "THE WORLD" Didone ringan (densitas ~16.2%), glif y42–96, lebar 334; tanggal 18px tanpa koma; sub 14px; tagline italic 14px; TANPA garis bawah | "THE WORLD" Noto Serif Display CondensedLight 68 (densitas ~16.7%, lebar 333, glif y25–74); tanggal tanpa koma; sub + tagline sama | Sama bobot + lebar; posisi vertikal lebih tinggi (glif y25–74 vs 42–96 — layout kita tidak punya ruang 17px ekstra di header, lihat selisih di bawah) |
| Timeline | Judul+label y~78–92; garis y~100; titik di garis; 6 penanda | Judul+label y78; garis y98; titik y94–102 di garis; 6 penanda | ≈ sama (garis 2px lebih tinggi) |
| Hero (3 kartu) | Kartu ~162px (y108–270); gambar ~87px; headline 1 baris ~20px; deck 2 baris ~13px; sumber 1 baris ~11px | Kartu 172px (y108–280); gambar 92px; headline 1 baris 19px; deck 2 baris 14px; sumber 1 baris 11px | ≈ sama (kartu 10px lebih tinggi — gambar 5px lebih tinggi; headline/deck/sumber di y yang sama) |
| 10 kartu kecil | Kartu 155px (R1 y275–430, R2 y435–590); gambar 50px; headline 2 baris 17px; deck 2 baris 13px; sumber 2 baris 11px | Kartu 148px (R1 y286–434, R2 y438–586); gambar 54px; headline 2 baris 17px; deck 2 baris 13px; sumber 1–2 baris 11px | ≈ sama (kartu 7px lebih pendek; ujung bawah 4px lebih tinggi) |
| MORE STORIES | Judul y599, garis y622, item y624, pitch 50, 3 baris/item (headline + deck 2 baris), 6 baris maks (17 item, kolom 6/6/5), kotak END di kolom 3 | Judul y592, garis y615, item y619, pitch 40, 2 baris/item (headline + deck 1 baris), 7 baris (19 item, kolom 7/6/6), kotak END dihapus | Beda terukur, setara visual: celah antar-item ~9px (ref ~8px); pitch lebih kecil karena 19 item (bukan 17) dan format 2 baris (bukan 3) — TIDAK bisa 50 tanpa buang item (dilarang) atau tambah baris deck (ruang tidak ada) |
| Peta | Kotak ~65px (y926–990); 13 pin Ø14; daftar 2 baris 10px | Kotak 62px (y903–965); 12 pin Ø14; daftar 3 baris 9px | ≈ sama (3px lebih pendek; daftar 3 baris karena butir "9, 32 — no place on the map") |
| DATE CHECK | Judul 16 merah; 2 baris Serif 13; DALAM KOTAK border 1px (x444–1012, y925–968) | Judul 16 merah; 2 baris Serif 13 (leading 13); DALAM KOTAK border 1px (x444–1012, y901–961) | Sama (kotak kita 60px vs referensi 43px — konten kita lebih longgar; posisi lebih tinggi karena MORE kita berakhir lebih tinggi) |
| HOW SURE | Judul 16; grid 2×2 Sans 12 | Sama (judul y967, grid y979/991) | Sama |
| Footer | 11px abu-abu terpusat | Sama | Sama |
| Garis pemisah | Strip: 1px hitam; masthead: tidak ada; MORE: 1px hitam; bawah: 1px hitam; timeline: 1px abu-abu | Sama semua (garis strip y21; bawah y897; MORE y615; timeline y98) | Sama |
| Bingkai halaman | TIDAK ADA | TIDAK ADA (dihapus — dulu ada garis 3px) | Sama |
| Palet | Kertas krem (247,242,231), tinta hitam, merah (176,30,36), warna region sama | Sama | Sama |
| Bingkai kartu | 1px hitam, celah antar-kartu 8px | Sama | Sama |

Selisih yang TIDAK bisa ditutup tanpa mengubah fakta (dicatat jujur):
- Pitch MORE 40 vs 50 (lihat tabel di atas — 19 item vs 17, format 2 baris vs 3).
- Kartu hero 172 vs 162px (gambar 92 vs 87px; mengubahnya berarti menggambar ulang seni dengan aspek berbeda — risiko merusak gambar demi 10px).
- Pin peta 9px (bukan 16px floor) — 12 pin di peta 420×62 tidak muat angka 16px; tier struktur+penanda (sama seperti rebuild 2).
- TIMELINE: penanda menumpuk di kiri (00:07–03:18) lalu gap besar sebelum 20:14 CLIPPER — BUKAN kesalahan layout: 6 jam itu jam terverifikasi yang memang menumpuk pagi + Clipper malam (dari 8 jam terverifikasi; 02:11 global tanpa tempat + 02:33 London tidak dipakai). Referensi tersebar merata karena jamnya tersebar. JANGAN karang jam baru.
- Masthead vertikal: glif kita y25–74 vs referensi y42–96 — layout kita tidak punya ruang 17px ekstra di header (timeline kita di y78, referensi ~y103). Masthead ukuran + bobot sudah sama; hanya posisi lebih tinggi.
- Margin atas strip 9px vs referensi ~17px — konsekuensi butir di atas (strip digeser naik supaya masthead 68 muat di bawah garis strip dan di atas label timeline).
- Kotak DATE CHECK 60px vs referensi 43px — konten kita lebih longgar (judul + prosa leading 13); posisi lebih tinggi karena MORE kita berakhir lebih tinggi (878 vs ~920).
- Deck MORE 27 kehilangan "Kitui", 31 kehilangan "Four Indian women" (pemendekan tercatat di bawah, fakta inti utuh).
- DATE CHECK 2 baris tanpa daftar cerita yang dikeluarkan — SAMA seperti referensi (bukan selisih; daftar buangan tetap di research/daftar-buangan.md).

## Aturan gambar (Kevin 3 Des 11:05 + 11:07 WIB)

Layout tetap, gambar menyesuaikan layout — isi tile persis edge-to-edge,
tanpa gap, subjek utuh, berlaku untuk SEMUA gambar.

- Hero: digambar di PIL pada 1292×368 (4x tile 323×92), downscale LANCZOS,
  ditempel 1:1, tanpa crop/stretch/letterbox. H1 Capitol (langit krem-biru),
  H2 Kyiv senja oranye (kubah emas + monumen + asap), H3 Clipper (angkasa
  biru gelap + Bumi + panel surya). Warna atas ketiganya berbeda.
- Thumbnail: digambar di PIL pada 760×216 (4x tile 190×54), downscale LANCZOS.
  10 motif: tower, shield, UN, bridge, elephant, thermometer, derrick,
  ballot, plane, tv. Latar 4 pastel bersiklus — tetangga selalu beda.
  Pesawat digambar dengan sirip ekor + sayap + jendela supaya terbaca pesawat.

## Warna region & status (sama dengan rebuild 1)

- Region: NA #1F4E79, SA #2E7D32, EU #B03A2E, AF #C05621, ME #6B3FA0,
  AS #0F766E, OC #7C4A21, SPACE #1A1A1A, GLOBAL #6B7280.
- Status: OFFICIAL hijau, CONFIRMED navy, REPORTED ochre, CLAIM merah.

## Timeline "THE 3RD, HOUR BY HOUR" — jam terverifikasi

8 stempel jam tercatat di fakta terkunci (qc-konten.md / daftar-mentah.md):
00:07 (tafs, 3 cerita), 00:14 (tafs), 01:58 (tafs), 02:06 (tafs), 02:11 (tafs),
02:33 (tafs), 03:18 (tafs), 20:14 GMT (NASA, Clipper — jam KEJADIAN).
Dipakai 6 penanda (seperti referensi): 00:07 WASHINGTON, 00:14 MOSCOW,
01:58 BOTSWANA, 02:06 CALIFORNIA, 03:18 MEDELLÍN, 20:14 CLIPPER.
TIDAK dipakai sebagai penanda: 02:11 (cerita global, tidak ada tempat) dan
02:33 LONDON (menjaga 6 penanda seperti referensi). Tidak ada jam yang dikarang.
Stempel tafs = jam item berita itu dilaporkan (UTC); DATE CHECK menjelaskan
"Hours are UTC report times; ≈ means estimated from the report time."

## Peta — konvensi referensi (bukan rebuild 1)

Referensi hanya mem-pin 13 cerita BERGAMBAR (3 hero + 10 kartu); MORE STORIES
tidak di-pin. Rebuild 2 mengikuti itu: 12 pin (cerita bergambar yang punya
venue) + daftar bernomor di bawah peta + catatan "9, 32 — no place on the map".
(Beda dengan rebuild 1: 28 pin + legenda SPACE/WORLD.)
Pin: 1 Washington (H1), 2 Kyiv (H2), 3 Atlantic (H3 — titik flyby, "±3.200 km
barat Afrika" menurut NASA, posisi PERKIRAAN), 4 Washington, 5 Brussels,
6 New York, 7 California, 8 Botswana, 10 Turkana, 11 Bougainville,
12 New Delhi, 13 London. Pin Ø14 + nomor 9px; jarak pusat minimum 15px
(nudge iteratif, garis penuntun 1px ke titik benar bila bergeser).
Geseran terbesar: pin 6 New York 11px, pin 4 Washington 9px, pin 1 Washington
8px (klaster Washington ×2 + New York), pin 5/13 (Brussels/London) 5px.
Cerita 9 (November >2°C, global) dan 32 (catur, tanpa venue) tidak punya pin.

## Perubahan copy vs konten terkunci (fakta TIDAK berubah, hanya dipersingkat
supaya muat di slot — tiap butir dicatat; yang tidak disebut di sini identik)

1. H3 deck: "Europa Clipper passes 3,200 km above Earth at 20:14 GMT, all nine
   instruments on, on its way to Jupiter" → "Europa Clipper passes 3,200 km
   above Earth at 20:14 GMT, all nine instruments on." (buang "on its way to
   Jupiter"; 2 baris 15px tidak muat 105 karakter).
2. Kartu 4 deck: "Transport secretary tells senators the system is failing"
   → "Transport secretary: the system is failing."
3. Kartu 5 headline: "RUSSIA 'STRUGGLING' ON THE FRONT" → "RUSSIA 'STRUGGLING'"
   (atribusi NATO tetap di deck).
4. Kartu 6 deck: "Nusseibeh gains ground; Ecuador's Espinosa pulls out."
   → "Nusseibeh gains; Espinosa pulls out."
5. Kartu 9 deck: "The first month ever more than 2°C above pre-industrial"
   → "First month ever above 2°C pre-industrial."
6. Kartu 10 deck: "Commercial oil flows in Turkana after a 15-year wait —
   about 20,000 barrels a day" → "Oil flows in Turkana after a 15-year wait."
   (angka 20.000 pindah ke kotak data "20,000".)
7. Kartu 12 deck: "Tata Sons approves a huge capital infusion after a ₹22,238
   crore annual loss" → "Tata Sons approves a huge capital infusion."
   (angka ₹11.500 CR ada di headline + kotak data.)
8. Kartu 13 deck: "Independent review of Israeli-Palestinian coverage"
   → "Review of Israeli-Palestinian reporting begins."
9. MORE: tiap item dipecah jadi headline (versi singkat fakta, tebal) + deck
   (fakta + "— sumber" + badge). Pemendekan deck (fakta utuh):
   14 "Putin meets Pakistan's prime minister in Moscow." → "Putin meets
   Pakistan PM in Moscow."; 15 "British runner Mike Humphries is critical
   after a road crash in Colombia." → "Runner critical after Colombia crash.";
   16 "Police fire tear gas at drivers on day 3 of a transport strike." →
   "Tear gas at drivers on strike day 3."; 17 "Hackers breach the U.S. Air
   Force's Cloud One platform." → "Hackers breach USAF Cloud One.";
   18 "Ousted leader Sheikh Hasina sets December 16 for her return to
   Bangladesh." → "Hasina to return Dec 16." (kota DHAKA ada di baris 1);
   19 "Canadian government networks hit by suspected AI-enabled
   cyberattacks." → "AI attacks hit Canada."; 20 "Tribunal rejects
   Argentina's bid to halt UK-led oil drilling near the Falklands." →
   "Falklands oil bid rejected."; 21 "Israeli settlers set fire to churches
   in the occupied West Bank." → "Settlers burn churches." (kota WEST BANK
   ada di baris 1); 22 "Vatican warns the Christian presence in the Holy
   Land is in danger." → "Holy Land Christians at risk."; 23 "UNESCO adds
   Lithuanian and Ukrainian Christmas Eve traditions to its heritage list."
   → "UNESCO lists Christmas traditions."; 24 "Federal judge halts Nidal
   Hasan's firing-squad execution." → "Judge halts Hasan execution.";
   25 "Kim Jong Un heads home as his first state visit to China ends." →
   "Kim heads home as visit ends."; 26 "ESA's Hera shows the crater left on
   Dimorphos by NASA's DART impact." → "Hera shows Dimorphos crater.";
   27 "Kenya confirms new mpox cases, a third Ebola case and a cholera
   outbreak in Kitui." → "Mpox, Ebola, cholera cases." (kota NAIROBI ada di
   baris 1); 28 "Pacific albacore catch limit set at 56,096 tonnes." →
   "Albacore limit set at 56,096 t."; 29 "HSBC Sevens heads to Cape Town for
   its 10th anniversary." → "Sevens in Cape Town, 10th year."; 30 "Philippines
   tracks 33 Chinese vessels in its claimed waters." → "33 Chinese vessels
   tracked." (kota MANILA ada di baris 1); 31 "Four Indian women boxers reach
   the World Cup finals." → "Boxers in World Cup finals." (headline baris 1
   "Indian boxers reach finals"); 32 "Gukesh trails Sindarov in their
   ongoing chess contest." → "Gukesh trails Sindarov."
10. Baris sumber memakai nama sumber terkunci apa adanya (termasuk "tafs" —
    nama feed riset di qc-konten.md — dan "Air Media", "jagranjosh",
    "educationtimes", "phys.org", "Republika PH", "Adriel Media", "PINA",
    "East African", "Reuters", "Jabulani Radio", "NASA", "WSJ").
    Dateline kota untuk kartu tanpa venue eksplisit memakai kursi lembaga
    (BRUSSELS = markas NATO; NEW YORK = markas PBB; PORT MORESBY = ibu kota
    PNG; LONDON = BBC; INDIA = Tata Sons).
11. DATE CHECK = prosa 2 baris seperti referensi (aturan tanggal + catatan
    jam Clipper). Daftar 5 cerita yang sengaja TIDAK dimasukkan (Buffett 1 Des,
    Caine 1 Des, gempa Alaska/Meksiko 30 Nov, MSF 27 Nov) TIDAK ada di halaman
    — tetap terdokumentasi di research/daftar-buangan.md + build-log.md ini.
12. Judul koran "THE WORLD" (referensi), bukan "THE WORLD TODAY" (V1).
    Tanggal "THURSDAY 3 DECEMBER 2026" — tanpa koma, seperti referensi
    ("SUNDAY 29 NOVEMBER 2026"); koma dihapus di fix round 4 Des 05:07 WIB.
13. H1 headline: "PEACE TALKS GET “VERY POSITIVE”" → "PEACE TALKS
    “VERY POSITIVE”" (buang "GET" supaya muat 1 baris 19px di slot 315px —
    diukur 304px; fakta sama, "GET" bukan isi berita). H2/H3 tidak berubah.
