# Board Layout — news-image-20261203 V1 (Sketsa A, final)
# Kanvas 1024×1024 | margin luar 16px | garis bingkai 3px
# Semua koordinat (x0, y0, x1, y1) dalam piksel file. Diukur, bukan ditebak.
# REVISI L3 (lihat build-log.md K1–K9): masthead 78px, strip angka 2 baris 58px,
# kartu 5×54px, bawah 204px, MORE 2×272px pitch 18, peta 262px, DATE CHECK 146px,
# pin Ø18px/12px, #32 di legenda WORLD.

| Blok | y0–y1 | x0–x1 | Isi |
|------|-------|-------|------|
| Masthead | 0–78 | 0–1024 | "THE WORLD TODAY" 46px + tanggal 19px merah |
| H1 banner | 78–268 | 16–1008 | Teks 16–576; gambar hero 1: 600–992 × 94–252 |
| H2 hero | 268–428 | 16–496 | Gambar hero 2: 16–496 × 268–350; teks 354–428 |
| H3 hero | 268–428 | 528–1008 | Gambar hero 3: 528–1008 × 268–350; teks 354–428 |
| Strip angka | 428–486 | 0–1024 | 5 angka 30px di atas + label 16px di bawah, tiap sel ~198px |
| Strip region | 486–518 | 0–1024 | 9 zona + jumlah, 17px |
| Kartu 4–13 | 518–788 | 16–1008 | 2 kolom (16–496 / 528–1008), 5 baris × 54px |
| — baris kartu | 518, 572, 626, 680, 734 | — | tiap baris 54px (thumb 54×54 kiri + teks kanan) |
| Peta | 788–992 | 16–278 | Judul 16px + peta + legenda SPACE/WORLD |
| MORE STORIES | 788–992 | 294–846 | Judul 18px + 19 butir, 2 kolom × 272px, pitch 18px |
| DATE CHECK | 788–992 | 862–1008 | Judul 18px + 5 butir 1 baris + footer 2 baris |
| Footer | 992–1008 | 0–1024 | 1 baris 16px, tengah |

## Peta — posisi pin (kotak peta 16–278 × 810–958; legenda 1 baris y 966)
# Revisi L3b (QC visual ronde 1): poligon benua digambar ulang (siluet lebih
# setia: Hudson Bay, Florida, Baja, India, Semenanjung Malaya); kotak peta
# ditinggikan 116→148px; legenda 2 baris → 1 baris ("SPACE ③⑥  WORLD ⑨㉜").
- Peta digambar sebagai benua sederhana; pin = lingkaran merah Ø18px + nomor putih 12px bold.
  (K3: Ø22px/16px tidak muat untuk 28 pin — penyimpangan tercatat di build-log.)
- Pin geografis (28): NA: Washington (H1), Washington (4), New York (6), California (7), Texas (24), Washington (17), Ottawa (19);
  SA: Medellín (15), La Paz (16); EU: Kyiv (H2), Brussels/NATO (5), Moscow (14), London (13), London (20), Paris (23);
  AF: Botswana (8), Turkana (10), Nairobi (27), Cape Town (29); ME: West Bank (21), Jerusalem (22);
  AS: New Delhi (12), Dhaka (18), Beijing (25), Manila (30), Tashkent (31);
  OC: Bougainville (11), Pasifik (28).
- Legenda bawah peta: pin SPACE (H3, 26) + pin WORLD (9, 32) — total penanda 32. ✓
- Jumlah per zona di peta HARUS = strip region: NA 7, SA 2, EU 6, AF 4, ME 2, AS 5, OC 2, SPACE 2, GLOBAL 2.
  (K4: #32 catur tanpa venue → legenda WORLD; strip AS 6→5, GLOBAL 1→2.)

## Cek ruang (jumlah)
- 78 + 190 + 160 + 58 + 32 + 270 + 204 + 16 = 1008 + bingkai 16 = 1024. ✓
- Kartu: 5 baris × 54 = 270 ✓. MORE: judul 18 + 10 baris × 18 = 198 ≤ 204 ✓.
