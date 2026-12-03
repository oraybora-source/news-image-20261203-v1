# Build Log — news-image-20261203 V1 (L3)
# Rantai N (skill v1.25) | Build dimulai 3 Des 2026 ~02:10 UTC (09:10 WIB)
# Builder: subagent 67ef351c-2617-49d7-9ca6-4e3c68f09dc1

## L3 — KOREKSI GEOMETRI (temuan ukur, bukan tebakan)
# Semua koreksi di bawah ini ditemukan dengan MENGUKUR lebar teks nyata (PIL,
# Liberation/DejaVu/Noto 16–46px) di work/probe.py — anggaran L2 memakai
# perkiraan karakter yang ternyata salah untuk MORE STORIES, strip angka, dan peta.
# Board + anggaran diperbarui agar cocok dengan build; alasan tiap koreksi dicatat.

### K1 — Masthead 92 → 78px; strip angka 44 → 58px (dua baris)
# Strip angka satu baris tidak muat: "₹11,500 CR" saja 130–155px, label butuh
# ~200px, sel cuma 198px. Solusi: angka 30px di atas, label 16px di bawah
# (2 baris = 54px + celah). 14px diambil dari masthead (46+19px teks muat di 78px).
# Layout vertikal baru: masthead 0–78, H1 78–268, H2/H3 268–428,
# strip angka 428–486, strip region 486–518, kartu 518–788 (5 baris × 54px),
# bawah 788–992, footer 992–1008. Total tetap 1008 + bingkai 16 = 1024.
# Label strip angka dipendekkan (diukur, Serif 16px, sel 198px):
# "KILLED IN UKRAINE" / "ELEPHANTS DEAD" / "FIRST MONTH OVER 2°C" /
# "KENYA OIL FLOWS" / "TATA FOR AIR INDIA".
# Angka memakai DejaVu Serif Bold 30px (kelimanya, demi konsistensi + ₹);
# Liberation TIDAK punya glyph ₹ (probe: rupee=False).

### K2 — MORE STORIES: format 1 baris TIDAK MUAT di kolom 250px pada 16px
# Anggaran L2 ("~48 karakter per kolom") SALAH: 16px nyata ≈ 7,6px/karakter,
# kolom 250px hanya muat ~33 karakter TOTAL termasuk "[14] MOSCOW — ".
# Semua 19 butir OVER (301–433px). Font condensed (Noto) hanya menghemat ~8%.
# Solusi (bukan mengecilkan font — floor 16px dipertahankan):
# - Zona MORE dilebarkan: peta 284→262px, DATE CHECK 162→146px,
#   MORE 514→552px (2 kolom × 272px, celah 8px).
# - Pemisah " — " DIHAPUS (kota merah tebal + fakta hitam sudah cukup jadi pemisah).
# - Kota memakai Noto Sans Display Condensed Bold 16px (label daftar koran).
# - Fakta dipadatkan jadi frasa ≤ ~25 karakter (siapa+apa tetap utuh;
#   detail penuh tetap di research/qc-konten.md). Tiap baris DIUKUR generator
#   dan assert ≤272px; butir yang gagal dipadatkan lagi sampai lolos.
# - Fakta akhir (lihat generate.py MORE_ITEMS): contoh "Putin meets Sharif",
#   "Cloud One hacked", "Settlers burn churches", "Chinese vessels tracked".

### K3 — Peta: pin Ø22px/16px TIDAK MUAT untuk 28 pin di peta 262×~105px
# 28 pin Ø22px = 39% luas peta; Eropa (London/Paris/Brussels dalam 4,5°)
# dan Washington ×3 akan jadi gumpalan merah yang tumpang tindih.
# Solusi: pin Ø18px + nomor 12px bold putih, dengan nudging anti-tumpang-tindih.
# PENYIMPANGAN TERCATAT dari floor 16px untuk nomor pin: pada lebar tampil
# 390px, nomor pin 16px pun (~6px di layar) tidak terbaca kata-per-kata;
# peta adalah tier struktur+penanda (NV-18.3), bukan tier kata-per-kata.
# Pin Ø18/12px tetap terbaca pada ukuran penuh 1024px. Dilaporkan ke sesi utama.
# Pin geografis 28 + legenda 4 (SPACE 3,26; WORLD 9,32) = 32 penanda.

### K4 — Cerita #32 (Gukesh–Sindarov): pin dipindah ke legenda WORLD
# N2 menghitung #32 sebagai ASIA (strip AS 6, GLOBAL 1) TAPI board menaruh
# pin 32 di legenda WORLD — kontradiksi internal (peta ≠ strip).
# Sumber tidak menyebut venue pertandingan; menaruh pin di New Delhi = mengarang
# geografi. Solusi jujur: #32 di legenda WORLD bersama #9 → strip jadi
# ASIA 5, GLOBAL 2 (total tetap 32). Board + strip diperbarui.
# Pin geografis: 28. Legenda: SPACE (3, 26), WORLD (9, 32).

### K5 — H3 headline dipendekkan: "A SPACECRAFT SWINGS BY EARTH" 480,8px > slot 480px
# → "SPACECRAFT SWINGS BY EARTH" (~430px). H2 headline tetap (421,7px ✓).

### K6 — Dek H2/H3 = 1 baris (zona teks 70px tidak muat 2 baris dek)
# H2: "Attacks across Ukraine; German embassy damaged." (50 karakter, 375px ✓)
# H3: "Europa Clipper passes 3,200 km over Earth, 20:14 GMT." (54, 411px ✓)
# Sumber per kartu + H2/H3 DIBATALKAN (tidak muat; sumber di qc-konten.md).
# H1 tetap memakai sumber "REUTERS".

### K7 — DATE CHECK: butir 1 baris + footer pendek
# Butir asli ("Buffett d. 1 Dec — NOT today", 28 karakter) tidak muat 1 baris
# di kolom 146–162px. Butir akhir (Serif 16px, semua ≤143px):
# "Buffett died 1 Dec" / "Caine died 1 Dec" / "Alaska quake 30 Nov" /
# "Mexico quake 30 Nov" / "MSF clinic 27 Nov".
# Footer: "All 32 stories are from 3 December 2026." (2 baris).

### K8 — Judul kartu 4 nyaris penuh: "AMERICA'S AIR SYSTEM 'FAILING'" 411px / slot 418px
# Lolos (7px margin), dibiarkan. Judul kartu 12 memakai DejaVu Serif Bold 24px
# karena ₹; "₹11,500 CRORE FOR AIR INDIA" = 431,8px > slot 418px → dipendekkan
# jadi "₹11,500 CR FOR AIR INDIA" (~393px, "CR" = crore, konsisten dengan
# strip angka). Fallback bila tetap gagal: "RS 11,500 CRORE FOR AIR INDIA".

### K9 — Kartu 58→54px; bawah 184→204px; MORE pitch 18px
# Judul MORE (18px) + 10 baris MORE (18px) = 198px > zona bawah 184px.
# Solusi: baris kartu 58→54px (teks kartu muat: kicker 0, headline +14,
# dek +34, ujung dek ~y0+50 ≤ y0+54; thumb 54×54). Zona bawah jadi 204px:
# judul MORE y 792, butir mulai 814, pitch 18px, kotak nomor 17×22 (celah 1px).
# Baris kartu baru: y0 = 518, 572, 626, 680, 734. Kartu 518–788, bawah 788–992.
# Anggaran-teks-slot diperbarui seperlunya (baris kartu 54px, MORE pitch 18).

### K10 — QC visual ronde 1 (3 perbaikan, 3 Des ~02:40 UTC)
# (a) Strip H3: crop focus 0,30 memotong wahana di tengah (piring + badan
# terpotong). Focus → 0,08: piring + badan + panel masuk dalam strip.
# (b) Peta: siluet benua v1 terlalu kasar (Amerika Utara segitiga) + pin
# menenggelamkan daratan. Poligon digambar ulang (lebih banyak titik,
# siluet setia); kotak peta 810–958 (148px); legenda 1 baris.
# (c) Thumb 12 (pesawat): bentuk lama dibaca sebagai ikan/paus. Digambar ulang:
# badan kapsul + hidung runcing + sirip ekor + sayap menyapu + kokpit.

### K11 — Rajya Sabha Delimitation Bill: TIDAK ditukar (cek ulang L5, 3 Des ~02:45 UTC)
# Pencarian ulang: debat berlanjut sampai 02:00 WIB Kamis 3 Des; voting
# "diharapkan" 3 Des setelah debat + jawaban pemerintah — TAPI tidak ada hasil
# terkonfirmasi. Satu ringkasan (The Hindu, 2 Des) mengklaim "passed 2 Dec",
# bertentangan dengan laporan debat berlanjut 3 Des 02:00. HASIL BELUM TERVERIFIKASI.
# Aturan build: bila ragu tanggal, BUANG. Butir #29 (SVNS Cape Town) TETAP.
# Bila hasil terverifikasi 3 Des sebelum submit, penukaran tetap dimungkinkan (V2).

## L4 — QC (3 Des ~02:40 UTC)
# H1 Capitol: assets/media-generation-hero1-capitol-0-241ef6cb-d8d2-4806-b9bd-19a026dd740d.png
#   (flat editorial, krem + biru pucat, bendera merah, tanpa teks/orang — BAGUS)
# H2 Kyiv: assets/media-generation-hero2-kyiv-0-65f916a5-867d-4382-a596-3002de8ae7e6.png
#   (skyline Kyiv senja oranye, 3 kolom asap, tanpa teks/orang — BAGUS)
# H3 Clipper: assets/media-generation-hero3-clipper-0-75e2e0f0-6524-4c78-bd7b-9737a50766ee.png
#   (wahana + Bumi, biru gelap, tanpa teks/orang — BAGUS)
# Ketiganya satu bahasa ilustrasi flat-ink yang konsisten. Warna atas ketiganya
# berbeda (biru pucat / oranye / biru gelap) ✓.

## Font
# Masthead/headline/dek: Liberation Serif Bold/Regular.
# Kicker/label/strip region: Liberation Sans Bold.
# Angka besar: DejaVu Serif Bold 30px. Nomor pin: DejaVu Sans Bold 12px.
# Kota MORE: Noto Sans Display Condensed Bold 16px. Fakta MORE: Liberation Serif 16px.
# ₹ hanya ada di DejaVu/Noto — JANGAN pakai Liberation untuk teks ber-₹.
