# Build Log — news-image-20261203 V1 REBUILD 2 (layout referensi ni29-v122-test)

Rebuild PENUH dari nol, Gas Kevin 4 Des 2026 04:50 WIB. Menggantikan ronde
revisi (dibatalkan) — rebuild 1 tidak dilanjutkan, dibangun ulang dari nol di
folder baru `build-v1-rebuild2/`. Skill rantai N (live v1.25): N1–N3 konten
SUDAH terkunci dari build-v1 (tidak diriset ulang), L2–L5 di sesi ini.
Referensi layout dilihat langsung + diukur piksel-per-piksel (profil baris
+ crop per zona) sebelum generator ditulis.

## L1 — Rantai + alat ukur

- SKILL.md v1.25 + mapping/news-image.md dibaca; urutan N1–N3 → L2–L5 diikuti.
  Konten N-side tidak diriset ulang (berita 3 Des, offline + deterministik).
- `work/probe.py`: ukur SEMUA string terhadap slotnya SEBELUM generate.py
  ditulis. Hasil awal: 1 gagal (headline kartu 5 "RUSSIA 'STRUGGLING' ON THE
  FRONT" tidak muat 2 baris 17px di 182px) → dipersingkat jadi "RUSSIA
  'STRUGGLING'" (atribusi NATO tetap di deck). Setelah itu PROBE LOLOS penuh.
  Cek glyph: ₹ ada di Liberation Sans Bold (dipakai kotak data kartu 12),
  tidak ada di Liberation Serif (tidak dipakai di sana); — – · ° ’ “ ” é ≈
  ada di semua font yang dipakai.
- Generator baru dari nol (`generate.py`, ~700 baris, PIL, deterministik,
  offline) — bukan salinan generate.py lama. Semua string diukur terhadap
  slotnya; script gagal keras bila ada yang meluber (pernah gagal 1× saat
  build: tagline 15px 354px > slot 349px → turun ke 14px, lalu lolos).

## L2 — Yang dibangun

- 3 hero digambar di PIL (1292×368, downscale LANCZOS ke 323×92, tempel 1:1
  full-bleed, tanpa crop/gap): Capitol (langit krem-biru + kubah + bendera),
  Kyiv senja oranye (kubah emas + monumen + asap), Clipper (angkasa biru
  gelap + Bumi + panel surya). Warna atas ketiganya berbeda.
- 10 thumbnail digambar di PIL (760×216 → 190×54): tower, shield, UN,
  bridge, elephant, thermometer, derrick, ballot, plane, tv. Latar 4 pastel
  bersiklus (tetangga selalu beda). Pesawat: sirip ekor + sayap + jendela.
- Timeline 6 penanda dari 8 jam terverifikasi (lihat board.md): 00:07
  WASHINGTON, 00:14 MOSCOW, 01:58 BOTSWANA, 02:06 CALIFORNIA, 03:18 MEDELLÍN,
  20:14 CLIPPER. Tidak dipakai: 02:11 (global, tanpa tempat), 02:33 LONDON
  (menjaga 6 penanda seperti referensi). TIDAK ADA jam yang dikarang.
- Peta: konvensi referensi — hanya 12 cerita bergambar yang punya venue
  di-pin (bukan 28 seperti rebuild 1); daftar bernomor 3 baris + catatan
  "9, 32 — no place on the map". Pin 3 Atlantic = titik flyby (perkiraan,
  "±3.200 km barat Afrika" menurut NASA). Geseran nudge maks 11px (pin 6).
- Baris sumber + jam di bawah deck tiap kartu (format referensi); MORE
  STORIES tiap item sumber + badge HOW SURE; DATE CHECK prosa 2 baris;
  HOW SURE grid 2×2; kotak "— END OF THE 3RD — / 32 stories • 9 regions •
  20 hours" (20 jam = rentang timeline 00:07–20:14).

## L3 — Verifikasi lokal rebuild 2 (sebelum fix; entry final sesudah fix ada di L6)

- 2 run byte-identical: sha256 `4e2135bfce0f82504c243f1e056e21445456a5da249da8dd7fe9e3a13a07eac4`,
  294.123 byte (≤1 MiB), 1024×1024 PNG. (Entry ini sekarang tersimpan sebagai
  `entry-before-fix-more.png`; entry final sesudah fix: sha 376a8990…, L6.)
- Hitungan: 3 hero + 10 kartu + 19 MORE = 32 cerita; strip region
  7+2+6+4+2+6+2+2+1 = 32; pin peta 12 + legenda "9, 32".
- Semua assert muat lolos di generator (wrap gagal keras bila meluber).
- Cek visual per zona di ukuran tampil (crop top/heroes/cards/more/bottom)
  + cek 390px (NV-18.3): masthead, tanggal, angka/jam timeline, headline
  hero/kartu terbaca kata-per-kata; deck/daftar/DATE CHECK/peta memenuhi tier
  structure+markers. Strip region di 390px kecil (~6px tampil) — skala yang
  sama dengan layout referensi; titik + angka zona masih bisa dibedakan.
- Cek profil piksel baris y990–1023 (zona paling padat): celah bersih 4px
  antara baris HOW SURE ke-2 dan footer, 3px antara footer dan bingkai —
  tidak ada tumpang-tindih teks.

## L4 — Cacat sisa (jujur, tidak disembunyikan)

1. Peta pendek (58px) — benua terbaca tapi pipih; klaster Eropa pin 2/5/13
   dan klaster Washington pin 1/4/6 di-nudge sampai 11px dengan garis
   penuntun (posisi pin 3 Atlantic perkiraan, bukan koordinat pasti).
2. Nomor pin peta 9px di pin Ø14 (tier structure+markers, skala referensi).
3. Deck MORE sangat dipersingkat (lihat board.md butir 9) — fakta utuh, kata
   dipangkas supaya muat 1 baris + badge; beberapa deck kehilangan detail
   (mis. 27 kehilangan "Kitui", 31 kehilangan "Four Indian women").
4. DATE CHECK tanpa daftar cerita yang sengaja tidak dimasukkan (mengikuti
   referensi yang hanya prosa) — daftar itu ada di research/daftar-buangan.md.
5. Motif gajah kartu 8 paling lemah dari 10 thumbnail (belalai kurva
   sederhana); masih terbaca sebagai gajah di ukuran tampil.
6. Langit atas hero 1 sangat pucat — tepi tile didefinisikan garis kartu,
   bukan kontras gambar (sama seperti gaya referensi).
7. Nama sumber "tafs" tampil apa adanya di beberapa kartu (nama feed riset
   terkunci di qc-konten.md — bukan nama outlet umum).
8. Deck H3 memangkas "on its way to Jupiter" (tidak muat 2 baris).

## L6 — FIX ROUND 4 Des 2026 05:07–05:2x WIB (perintah Kevin 05:05 + 05:07 WIB)

Perintah: "Masih beda win, perbaiki. Lalu karna more stories lebih banyak,
sesuaikan biar ga dempet. End of the 3rd boleh di hapus supaya storynya ga
terlalu dempet" + "Sama design nya harus bener bener mirip, please check
keseluruhan." Kerja di folder ini; backup entry rebuild 2 dibuat dulu
(`entry-before-fix-more.png`, sha 4e2135bf… = entry sebelum fix).
`build-v1/` dan `build-v1-rebuild/` tidak disentuh.

### Yang diubah (semua di generate.py + work/probe.py, lalu regenerate)

1. MORE STORIES — keluhan utama. Kotak "— END OF THE 3RD —" DIHAPUS
   (Kevin explicitly boleh hapus). Pitch 32 → 40 (celah visual antar-item
   ~5px → ~13px), kolom 7/7/5 → 7/6/6, judul naik ke y592, garis pindah ke
   BAWAH judul (y615) seperti referensi (sebelumnya garis di atas judul).
   19 item tetap semua; fakta + sumber + badge tidak berubah.
2. Hero — kartu 216 → 172px: headline 23px/2 baris → 19px/1 BARIS (seperti
   referensi); deck 15 → 14px; sumber 12 → 11px. H1 headline dipersingkat
   "PEACE TALKS GET “VERY POSITIVE”" → "PEACE TALKS “VERY POSITIVE”"
   (diukur 304px di slot 315px; "GET" bukan isi berita).
3. Masthead — garis 2px di bawah masthead DIHAPUS (referensi tidak punya);
   tanggal tanpa koma ("THURSDAY 3 DECEMBER 2026", seperti referensi).
4. Timeline — judul+label naik ke y78 (di ATAS garis y98, seperti
   referensi); penanda digeser ke x 265/400/530/660/795/945 (judul referensi
   177px, bukan 164px seperti perkiraan awal — generator gagal keras 1×
   karena tabrakan, lalu pusat digeser dan lolos).
5. Region strip — font 15 → 13, titik 10 → 8px (seperti referensi).
6. Kartu kecil — deck 14 → 13px; baris naik (R1 y286, R2 y438).
7. Bawah — garis y897; peta 58 → 62px (y903–965); DATE CHECK y901,
   HOW SURE y953, footer y1002.
8. probe.py diselaraskan ke ukuran font baru (headline hero 19px/1 baris,
   deck hero 14px, deck kartu 13px, region 13px, tanggal tanpa koma; cek
   endbox dibuang).

### Cacat yang ketangkap SELAMA fix (bukan dari Kevin)

- Versi pertama fix menaruh judul+label timeline di y94 — TERNYATA titik
  merah + garis y98 memotong glif teks (titik menutupi huruf tengah tiap
  label: "W**A**SHINGTON", "M**O**SCOW", dst.). Ketahuan dari crop top
  sebelum lapor; diperbaiki (judul+label ke y78), regenerate, verifikasi
  ulang. Entry dengan cacat ini TIDAK pernah dikirim ke Kevin (sha
  6451f5d2… hanya ada di disk sebagai run menengah; entry final 376a8990…).

### Verifikasi lokal (semua lolos, entry final)

- 2 run byte-identical: sha256 `376a8990cca383ea4ff4d509b1a07629770afa2980f0ff00d367cce81bfc2b8e`,
  281.394 byte (≤1 MiB), 1024×1024 PNG.
- Hitungan: 3 hero + 10 kartu + 19 MORE = 32 cerita; strip region
  7+2+6+4+2+6+2+2+1 = 32; pin peta 12 + legenda "9, 32".
- probe.py LOLOS penuh; semua assert muat lolos di generator.
- Cek visual per zona di ukuran tampil (crop fix-top/cards/more/bottom) +
  cek 390px (NV-18.3): masthead/tanggal/headline hero+kartu+MORE terbaca;
  timeline + strip region tier structure+markers (sama seperti referensi).
  MORE tidak dempet lagi (celah antar-item ~13px, tidak ada teks bersentuhan).
- Profil piksel: garis timeline y98, batas hero y280, batas kartu y434/586,
  garis MORE y615, garis bawah y897, peta y903–965 — semua di posisi yang
  direncanakan; kotak nomor MORE col 0 di y619/659/699/739/779/819/859
  (pitch 40).

### Cacat sisa (jujur — sebagian sudah ada di rebuild 2, tidak memburuk)

1. Pitch MORE 40 vs referensi 50 (19 item vs 17, format 2 baris vs 3) —
   tidak bisa ditutup tanpa buang item atau tambah baris deck (ruang tidak
   ada). Celah visual setara (~9px vs ~8px di referensi).
2. Kartu hero 172 vs 162px (gambar 92 vs 87px) — mengubahnya berarti
   menggambar ulang seni dengan aspek berbeda.
3. Peta 62 vs 65px (3px) — tidak terlihat di ukuran tampil.
4. Nomor pin peta 9px (tier structure+markers); deck MORE 27 kehilangan
   "Kitui", 31 kehilangan "Four Indian women"; motif gajah terlemah; langit
   hero 1 pucat; sumber "tafs" apa adanya; deck H3 tanpa "on its way to
   Jupiter" (semua sama seperti L4, tidak berubah).
5. DATE CHECK 2 baris tanpa daftar cerita yang dikeluarkan — SAMA seperti
   referensi (bukan selisih).

## L7 — Art pass (Gas Kevin 4 Des 2026 05:26 WIB, tap opsi "Perbaiki gambar dulu")

Perintah: gambar ulang 3 hero + thumbnail terlemah jadi SCENE yang lebih kaya
seperti referensi (referensi = adegan: subjek + lingkungan + pelaku), TANPA
mengubah layout/teks/fakta/geometri apa pun. Backup dulu entry sebelum art
pass ke `entry-before-fix-art.png` (sha 376a8990… terverifikasi sama).

Yang digambar ulang di `generate.py` (hanya 6 fungsi gambar; semua kode teks +
geometri tidak disentuh):
1. **Hero 1 Capitol** — langit sore hangat (biru baja -> krem keemasan,
   TIDAK pucat lagi) + matahari + halo + burung + siluet kota berjendela +
   pohon rindang kiri/kanan + tiang bendera di tepi jalan + kubah BER-RUSUK
   (garis kipas) + 4 orang kecil di halaman (siluet, seperti adegan pemilih
   di referensi) + tangga 3 anak (diperbaiki: loop lama menggambar 3 bar
   bertumpuk di y yang sama).
2. **Hero 2 Kyiv** — matahari + halo besar + 3 kolom asap + skyline lebih
   banyak gedung dengan JENDELA MENYALA + gereja ke-2 (2 kubah) + salib di
   kubah + monumen + atap depan + cerobong + lampu jalan menyala.
3. **Hero 3 Clipper** — nebula samar + bintang berkilau (salib) + halo
   atmosfer Bumi + sisi malam Bumi (bayangan kanan) + lintasan putus-putus
   menuju Bumi + wahana LEBIH BESAR dengan badan EMAS (seperti aslinya) +
   panel surya lebih lebar + boom magnetometer + kotak sensor.
4. **Thumbnail gajah (kartu 8)** — savana Kalahari lengkap: langit hangat +
   matahari + 2 akasia kanopi datar + tanah kering + rumpun rumput + ANAK
   GAJAH di belakang (kedalaman) + gajah besar: telinga kipas berlipat,
   belalai tebal melengkung ke tanah (ujung menekuk), 2 gading, mata +
   highlight, 4 kaki + kuku, ekor + debu di kaki.
5. **Thumbnail jembatan (kartu 7)** — langit + bukit + jalan raya (aspal +
   garis putus + 2 mobil) + lengkung ecoduct (mahkota diturunkan ke y~90
   supaya ada ruang langit di atasnya — versi pertama menaruh rusa/pohon
   melayang di lubang lengkung, ketahuan saat cek visual, diperbaiki) +
   semak + pohon DI ATAS dek + RUSA bertanduk menyeberang di tengah dek.
6. **Thumbnail menara (kartu 4)** — langit senja + awan + landasan (aspal +
   garis tengah + lampu tepi kuning) + menara (kolom + kabin kaca menyala +
   beacon merah + antena radar) + PESAWAT di landasan (badan + garis biru +
   jendela + ekor + sayap + roda) + windsock oranye.

Verifikasi L7:
- 2 run byte-identical: sha256
  `534fefe6031cfafafd935053e07d97a3612739d990644273480d820b999b610c`,
  308.602 byte (<=1 MiB).
- Hitungan: 3 hero + 10 kartu + 19 MORE = 32 cerita; pin peta 12 (assert +
  cetak generator lolos; tidak ada string yang diubah jadi tidak ada yang
  bisa meluber — assert ukur tetap jalan saat generate).
- Cek visual per zona di ukuran tampil (`work/art-heroes.png`,
  `work/art-cards1.png`, `work/art-cards2.png`): ketiga hero jelas lebih
  kaya dan tetap terbaca (subjek utuh, tidak ada elemen menutupi subjek
  utama); gajah terbaca sebagai gajah (telinga + belalai + gading); rusa
  terlihat di tengah jembatan; pesawat + menara jelas.
- Cek 390px (`work/art-390px.png`, NV-18.3): masthead/tanggal/headline
  hero+kartu+MORE terbaca kata-per-kata; deck/daftar/peta tier
  structure+markers — sama seperti L6 (teks tidak berubah).

Cacat sisa (jujur):
1. Langit hero 1 masih lebih terang dari referensi (tetap hangat, tidak pucat).
2. Bumi hero 3 hanya terlihat sebagai sabit tipis di tepi bawah tile
   (busur besar, puncak di y~75 dari 92px) — awan + daratan tetap terbaca.
3. Rusa di jembatan kecil (tampilkan ~19px) — terbaca sebagai hewan,
   tanduk hanya samar di ukuran tampil.
4. Belalai gajah: garis tepi gelap (bayangan) masih terlihat sebagai garis,
   bukan gradasi halus.
5. Sumber "tafs" + stempel jam sama di beberapa kartu + deck MORE yang
   dipangkas + nomor pin 9px — TIDAK diubah (urusan konten, bukan gambar;
   sesuai perintah).

## L8 — Kotak DATE CHECK + perbaikan header (Kevin 4 Des 2026 05:29 + 05:30 WIB)

Dua temuan Kevin yang luput dari cek sebelumnya — keduanya BENAR setelah
diukur langsung dari referensi:

### L8a — DATE CHECK dalam kotak (05:29 WIB)
Referensi: DATE CHECK di dalam KOTAK border 1px hitam (diukur: x444–1012,
y925–968; judul merah 16px + prosa Serif 13px 2 baris di dalam, padding
~8px). Kita sebelumnya polos tanpa kotak. Perbaikan: kotak border 1px
(x444–1012, y901–961) mengelilingi DATE CHECK; prosa dirapatkan ke leading
13 (y927/940); HOW SURE digeser +14/+13/+12 (judul y967, grid y979/991);
footer digeser ke y1006. Judul + prosa + HOW SURE + footer TIDAK diubah
isinya. Kotak tidak menabrak garis pembatas y897 (celah 4px) atau HOW SURE
(celah ~6px ke judul). Catatan: kotak kita 60px vs referensi 43px (konten
lebih longgar) dan posisinya lebih tinggi karena MORE kita berakhir lebih
tinggi (878 vs ~920). Bonus temuan saat mengukur: referensi JUGA punya kotak
peta (x12–432, y925–991) — TIDAK ditambahkan (di luar scope perintah;
dicatat di sini supaya tidak luput lagi).

### L8b — Header (05:30 WIB, "beda banget")
Diukur dari referensi sebelum mengubah (semua angka di bawah hasil ukur):
1. **Region strip**: referensi rata KIRI x12–992, font ~12 REGULAR (bukan
   bold), titik Ø8, garis 1px di bawah strip (y29). Kita sebelumnya TERPUSAT,
   Sans Bold 13, tanpa garis. Perbaikan: Sans 12 regular, rata kiri +
   justified penuh x12–1012 (celah antar-item diratakan), titik Ø8,
   garis 1px di bawah strip. Strip digeser naik (teks y9, garis y21)
   supaya masthead muat — margin atas 9px vs referensi ~17px (dicatat).
2. **Masthead**: ukuran SAMA (glif referensi y42–96 lebar 334; kita y38–89
   lebar 346) — yang beda BOBOT: densitas referensi ~16.2% vs kita 23.3%
   (SERIF_B(56) terlalu tebal). Perbaikan: Noto Serif Display
   CondensedLight 68 (densitas ~16.7%, lebar 333 — hampir persis). Ukuran
   70 sempat dicoba dulu (glif y42–92) tapi MENABRAK label timeline y78
   (ketahuan dari crop sebelum lapor; diperbaiki ke 68 + strip digeser
   naik). Glif akhir y25–74: posisi vertikal lebih tinggi dari referensi
   (42–96) karena layout kita tidak punya ruang 17px ekstra di header —
   timeline kita di y78, referensi ~y103. Ukuran + bobot sudah sama.
3. **Bingkai halaman**: kita punya garis hitam 3px mengelilingi SELURUH
   halaman (terdeteksi di tepi 0–2px dan 1021–1023px); referensi TIDAK
   punya. Dihapus.
4. **Timeline**: penanda menumpuk kiri (00:07–03:18) + gap besar ke 20:14
   — TIDAK diubah: 6 jam itu jam terverifikasi yang memang menumpuk pagi
   + Clipper malam. Referensi tersebar merata karena jamnya tersebar.
   JANGAN karang jam baru. Garis timeline 1px abu-abu y98 dibiarkan
   (referensi sedikit lebih tebal — beda ≤1px, tidak diubah).

Verifikasi L8:
- 2 run byte-identical: sha256
  `dfec97ec9c08b58a298bcae2a28c64bf7ef3936523c5d5894c644c86af318394`,
  307.919 byte (<=1 MiB).
- Hitungan: 3 hero + 10 kartu + 19 MORE = 32 cerita; pin peta 12 (assert
  generator lolos; tidak ada string yang diubah).
- Cek visual per zona (`work/new-header2.png`, `work/new-bottom2.png`):
  strip rata kiri penuh + garis; masthead ringan Didone, tidak ada
  tumpang-tindih (strip 9–17, garis 21, glif masthead 25–74, label
  timeline 80–89 — celah 4px/4px/6px); kotak DATE CHECK bersih; HOW SURE
  + footer tidak bertabrakan (kotak bawah 961, judul HOW SURE ~970,
  grid berakhir ~1005, footer 1008–1017).
- Cek 390px (`work/new-390px2.png`, NV-18.3): masthead/tanggal/headline
  hero+kartu+MORE terbaca kata-per-kata; deck/daftar/peta tier
  structure+markers — sama seperti L6/L7 (teks tidak berubah).

Cacat sisa (jujur, tambahan dari L7):
1. Masthead vertikal lebih tinggi (glif y25–74 vs referensi 42–96) + margin
   atas strip 9px vs ~17px — lihat butir L8b-2 di atas.
2. Kotak DATE CHECK 60px vs referensi 43px (lihat L8a).
3. Peta referensi punya kotak sendiri (x12–432, y925–991) — kita tidak
   (di luar scope; dicatat).
4. Garis timeline kita 1px abu-abu vs referensi sedikit lebih tebal.
5. Sisa dari L7 tidak berubah (langit hero 1 masih lebih terang; Bumi hero 3
   sabit tipis; rusa kecil; garis tepi belalai; "tafs"; deck MORE 27/31;
   pin 9px).

## L5 — Batas yang dipatuhi

TIDAK commit, TIDAK bundle, TIDAK check, TIDAK submit. Repo `repo-v1/` tidak
disentuh. `build-v1/` (R2) dan `build-v1-rebuild/` (rebuild 1) tidak ditimpa —
keduanya utuh sebagai cadangan. Entry baru hanya ada di folder rebuild 2 ini.
Langkah selanjutnya ada di tangan parent: tunjukkan entry.png ini ke Kevin
dulu sebelum submit apa pun.

## Berkas

- `entry.png` — entry baru SESUDAH art pass + kotak DATE CHECK + header (sha256 dfec97ec…, 307.919 byte)
- `entry-before-fix-art.png` — backup entry sebelum art pass (sha256 376a8990…, 281.394 byte)
- `entry-before-fix-more.png` — backup entry rebuild 2 sebelum fix MORE (sha256 4e2135bf…, 294.123 byte)
- `generate.py` — generator (diperbarui: 6 fungsi gambar + strip/masthead/box)
- `board.md` — geometri as-built + tabel perbandingan per zona vs referensi
- `build-log.md` — log ini
- `work/probe.py` + crop cek visual (`fix-top.png`, `fix-cards.png`,
  `fix-more.png`, `fix-bottom.png`, `entry-390px.png`,
  `ref-*.png` = crop referensi untuk pengukuran; `art-heroes.png`,
  `art-cards1.png`, `art-cards2.png`, `art-390px.png` = cek visual art pass;
  `ref-header.png`, `ours-header.png`, `ref-masthead-zoom.png`,
  `ref-datecheck-box.png`, `new-header2.png`, `new-bottom2.png`,
  `new-390px2.png` = cek visual L8)
