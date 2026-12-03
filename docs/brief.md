# Brief — news-image-20261203 (V1, rantai N → L, skill v1.25)

## Pesan utama (1 kalimat)
Satu gambar koran 1024×1024 yang merangkum berita dunia hari Kamis 3 Desember 2026 — tanggalnya bernama jelas, ceritanya luas lintas region, dan setiap cerita bisa dibaca dari gambarnya.

## Fakta bounty (sumber utama: RULES.txt kit segar + router.md)
- Slug: news-image-20261203. Hadiah $100, 50 tempat (rank 1 $20), fee $0.
- Buka 2026-12-03T00:00:00Z (3 Des 2026 07:00 WIB); tutup 2026-12-05T00:00:00Z (5 Des 2026 07:00 WIB).
- Tugas: program (Node 22 main.ts / Python 3.13 main.py, stdlib only, tanpa network) menulis satu gambar ke /output/entry.png; PNG/JPEG ≤1 MiB, ≤1024×1024; 2 run byte-identik.
- Juri: AI z-ai/glm-5.3-flash, pairwise, dua arah. Kriteria berurutan: (1) satu hari + menamai tanggalnya (kejadian atau pertama dilaporkan 3 Des 2026 di zona waktu mana pun; gambar tentang hari sebelum 13 Nov 2026 kalah); (2) seleksi + keluasan (cerita paling berdampak, lintas region dan bidang); (3) terbaca (penonton yang ketinggalan hari itu bisa tahu apa yang terjadi dari gambar saja); (4) faithful (apa yang terjadi, seperti dilaporkan, tanpa hype/spekulasi sebagai fakta); (5) craft (satu komposisi jelas, terbaca di ~300px, tanpa smear/artefak/teks rusak).
- Dev: entry valid dinilai saat masuk vs 4 gambar house tetap + 8 house terdekat; final: 3 ronde Swiss + playoff 52 besar.
- Repo: publik, dibuat setelah bounty dibuka, lisensi OSI, .makefun/owner.json (wallet HBoMuuEjkLr5c9Pne2sYJsYnSMe5m2bsEvjm3hYrWfoS) — GitHub owner oraybora-source bukan login GitHub yang tertaut ke akun make.fun.
- Transkrip: bundle kit CLI; thinking_reproduces ≥30% authored; thinking_revised ≥2 writes; thinking_priced ≥1 baris usage Muse app (dilampirkan sesi utama sesudah subagent selesai — subagent tidak bisa melampirkan usage-nya sendiri).
- Kit segar diunduh 3 Des 2026 00:20 UTC dari https://make.fun/c/news-image-20261203/kit; verifikasi 11/11 file cocok manifest (bundle_sha256 9c122475…).
- Sesi build ini dimulai 3 Des 2026 07:19 WIB (00:19 UTC) — sesudah bounty dibuka (00:00 UTC). thinking_in_window aman.

## Jumlah cerita / region (brief diam → N2 menetapkan dengan alasan)
Brief tidak menetapkan jumlah cerita maupun region. Target N2: **36 cerita, 9 region** (pola ni26: 36 cerita / 9 region; acuan keluasan P0-1: median R1–R3 ni27 = 37 cerita; target layout L2: daftar teks bernomor ≥28 item; total minimum 28 cerita — bila di bawah 28, rantai BERHENTI per A-F3).

## Pack terverifikasi: 36/36 WAJIB, hash cocok
Perintah: `cd ~/workspace/makefun-profesi-chain-test && find pack-v3 -name '*.md' -exec sha256sum {} + | sort -k2` lalu bandingkan kolom SHA-256 registri §1. Hasil 3 Des 2026 00:20 UTC: 36 dokumen di registri, 36 di disk, 0 hilang, 0 berubah. (D1-03/D1-04/D1-05 LOLOS.)

## Dokumen Pack tahap ini (E36 — G-4; kolom "2D visual (L)" matriks registri §2)
- WAJIB: PK-01, PK-02, PK-03, PK-04, PK-05, PK-06, PK-22, PK-23, PK-24, PK-25, PK-26, PK-27, PK-28, PK-30, PK-31, PK-32, PK-33, PK-34, PK-35, PK-36.
- BERSYARAT (bila flag menyala): PK-10, PK-11, PK-13, PK-14, PK-15, PK-16, PK-17, PK-18, PK-19, PK-20, PK-21 — flag untuk build ini: HAS_ABILITIES=tidak, HAS_COMBAT=tidak, HAS_VFX=ya (efek visual kartu: bayangan/chip — dicatat sebagai VFX ringan, bukan sistem VFX game), HAS_ANIMATED_CHARS=tidak (gambar statis 1 frame), HAS_DESTRUCTION=tidak, HAS_ENVIRONMENT=ya (latar/peta).
- TIDAK BERLAKU: PK-07, PK-08, PK-09 (dokumen 3D — gambar ini 2D), PK-12 (balancing combat — tidak ada combat), PK-29 (destruksi interaktif — tidak ada).
- Fase A (konten News) tidak memakai dokumen Pack visual; manifest tetap 36 baris (N/A dicatat beralasan, bukan dihilangkan).

## Sitasi bacaan Tahap 1 (D1-08 — sitasi + satu kalimat penerapan)
- `PK-35 §1` — Fase 1 dibaca sebagai "baca SKILL.md + prompt rantai + registri" sebelum pekerjaan apa pun: saya membaca SKILL.md, mapping/news-image.md, prompts/news.md, checklist N, dan registri sampai habis sebelum seleksi cerita.
- `PK-35 §2` — Fase 2 analisis proyek: saya memeriksa brief bounty, type-card, RULES.txt, kit, competition.yaml, dan referensi rank 1 sebelum memilih cerita.
- `PK-36 A1` — Read all relevant existing skills: SKILL.md + prompt News + prompt Lead 2D + checklist N/L dibaca.
- `PK-36 A2` — Inspect the project structure: folder build-v1/ + kit segar + router.md diperiksa.
- `PK-36 A3` — Inspect existing assets: starter entry.png kit + gambar rank 1 ni20/ni21 di news-image-references diperiksa.
- `PK-36 A4` — Understand the game requirements: RULES.txt (kriteria juri 1–5, format, transkrip) + router.md dibaca 2×.
- `PK-36 A5` — Identify the target platform: output PNG 1024×1024 ≤1 MiB; program Node 22/Python 3.13 tanpa network, 60 detik, 512 MB.
- `PK-36 A6` — Define the art direction: ditetapkan L2 Tahap 3 dan dikunci di konsep.md + art-direction.md (13 elemen).
- `PK-36 A7` — Identify missing systems: belum ada — daftar cerita 3 Des 2026 terverifikasi, gambar final, program entry, repo.
- `PK-36 A8` — Create a dependency-aware plan: N1 riset → N2 seleksi → N3 fact-check → L2 konsep → L3 build → L4 QC → L5 finalisasi; tiap langkah butuh output langkah sebelumnya (handoff), tidak ada yang diloncat.

## Pertanyaan / ambiguitas (jangan ditebak)
1. Brief diam soal jumlah cerita/region → N2 menetapkan 36/9 dengan alasan di atas (bukan tebakan — preseden + median tercatat).
2. "First reported in any time zone" — bacaan default = bunyi aturan (P0-2): kejadian atau pertama dilaporkan 3 Des 2026 di zona waktu mana pun. Tidak ada bacaan STRICT pemilik untuk bounty ini.
3. Jam 00:21 UTC saat riset dimulai: hari 3 Des baru 21 menit berjalan di UTC; sebagian besar berita "3 Des" adalah kejadian 2 Des malam waktu Amerika (= 3 Des UTC/Asia) + pagi 3 Des Asia-Pasifik. Verifikasi tanggal memakai sumber primer + jam + zona waktu, bukan stempel agregator (pelajaran ni26).

## Catatan proses (kejujuran)
- Kritikus independen per langkah (agent terpisah, buta) TIDAK tersedia di sesi subagent tunggal ini. Verdict kritikus per langkah dijalankan oleh sesi yang sama dengan verifikasi ulang dari disk/render + skrip ukur, dan keterbatasan ini dicatat sebagai celah yang diketahui di laporan akhir (bukan disembunyikan).
- Kunci pemilik atas konsep/AD/board TIDAK tersedia di sesi ini (pemilik tidak hadir di sesi subagent). Konsep/AD/board dicatat "belum dikunci pemilik" + rubrik + tie-break yang dipakai (pola N5) — bukan setara kunci pemilik. Lock Gas diminta sesi utama sebelum submit (submit sendiri butuh Gas terpisah).
