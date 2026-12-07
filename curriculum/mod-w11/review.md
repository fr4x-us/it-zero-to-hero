---
module_id: mod-w11
content_version: "1.2"   # TPL-17 minor: 1.1 revisi review batch 1 (W11-F02, F03, F05), §19; 1.2 revisi batch 2 (fixture bernilai W11-F05), §20
template: TPL-19, TPL-20
review_type: "Review dokumentasi oleh penyusun (Claude), 2026-12-06, CB-3.3 (Issue #68); revisi batch 1 atas review ChatGPT (W11-F02, F03, F05), §19. Belum diterima owner"
---

# W11 — Review Kualitas, Kesetaraan Varian, dan Bukti

## 1. Status (dibedakan tegas)

| Status | Nilai |
|---|---|
| Dokumentasi diproduksi | **YA** (CB-3.3) |
| Review mandiri penyusun | **YA** (dokumen ini) |
| Review independen (ChatGPT) | **Putaran 1: NO-GO** (W11-F01 ditutup; F02, F03, F05 direvisi di §19; F04 ditunda ke tugas INT). **Putaran 2 (HEAD `0686c14`): NO-GO**; F02 diterima secara statis, F03 belum dieksekusi independen, F05 direvisi lewat fixture bernilai (§20). Putaran berikutnya **BELUM** |
| Diterima owner | **BELUM** (penerimaan dicatat tugas INT jangkar, MULTI_AGENT_PROTOCOL MA-P8) |
| Runtime Python aplikasi (O-04, LB-2) | **NOT VERIFIED**. Kunci, fixture, dan contoh hanya diverifikasi di **CPython desktop** 3.10.20, 3.11.18, 3.12.3, 3.13.18 (I54:K-4), bukan runtime Android |
| Durasi diuji dengan pelajar | **TIDAK** |

Acuan struktur: W9–W10 (diterima owner), kontrak antarmodul KA-01–KA-10
([CURRICULUM_INTERMODULE_CONTRACT.md](../../docs/CURRICULUM_INTERMODULE_CONTRACT.md)),
dan temuan review W09-F01–F04 serta W10-F01–F04 (§16). Isi W11 tidak
menyalin isi modul lain.

## 2. Inventaris (dihitung dari berkas)

| Bagian | Jumlah |
|---|---|
| Pelajaran / set latihan | 4 / 4 (40 + 40 + 35 + 35 = 150 menit) |
| Soal teori | **40** (20 slot × 2) |
| Soal concept | **12** (6 slot × 2) |
| Spesifikasi lab | **6** (3 aktivitas × 2 varian), `lab_kind: python`; 11 test bernilai per varian (3 + 5 + 3); 3/4/6 contoh negatif per varian; act-03: 11 test panjang **tidak dinilai** per varian (W11-F05) |
| Mini-project | 1 (`spec.md` + `rubric.yaml`, `project_kind: python`, 10 test I/O bernilai, 10 contoh negatif, 1 contoh bentuk setara, 16 contoh evaluasi, 13 test panjang **tidak dinilai**) |
| Remedial / review | 1 (6 bagian) / 1 |
| Data cakupan QC-13 | 18 konsep wajib, 6 entri register kesetaraan, di `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` (pemilik Claude, I54:K-5); data W9 dan W10 tidak diubah |
| Paket verifikasi penyusun | `verification/` (generator, skrip lintas versi, README); dapat dijalankan dari checkout PR (§19.4) |

## 3. Tujuan belajar (6 LO ↔ 6 kompetensi ↔ 6 slot concept)

| LO | Kompetensi | Pelajaran | Teori | Lab | Proyek | Concept |
|---|---|---|---|---|---|---|
| LO1 perbandingan | `comp-w11-compare-01` | les-01 | s01, s02, s04 | act-01, act-02 | K1 (batas), K4.q4 | s01 |
| LO2 logika | `comp-w11-logic-01` | les-02 | s05, s06, s07, s08, s09 | act-02, act-03 | K1, K1.c11, K4.q1, K4.q3 | s02 |
| LO3 if/else | `comp-w11-if-01` | les-03 | s03, s10, s12 | act-01 | K1 | s03 |
| LO4 elif | `comp-w11-elif-01` | les-03 | s11, s13, s14, s15, s16 | act-02 | K1, K1.c12, K4.q2, K4.q5 | s04 |
| LO5 bersarang | `comp-w11-nested-01` | les-04 | s17, s18 | act-03 | K1 | s05 |
| LO6 validasi | `comp-w11-validate-01` | les-04 | s19, s20 | act-03 | K1.c09–c10, K4.q1 | s06 |

Cakupan subset KA-01 W11: `if`, `if`–`else`, `if`–`elif`–`else`, kondisi
bersarang; perbandingan `==` `!=` `<` `<=` `>` `>=` (termasuk berantai);
`and`, `or`, `not`; `not in`. Semua diajarkan dan dinilai. Validator AST
memastikan setiap solusi acuan, blok `code`, dan blok pelajaran memakai
subset W9–W11: tanpa perulangan, `def`, `a if c else b`, `is`, `None`,
`round`, `import`, `try`, `break`/`continue`/`pass`.

## 4. Skor yang dapat dicapai, durasi, dan XP

| Komponen | Maks. dinyatakan | Dapat dicapai | Bukti |
|---|---|---|---|
| Teori | 56 | **56** | Kunci setiap slot ada di opsi / `accepted_answers` / `accepted_sequences` (validator); D1 8 × 2 + D2 8 × 3 + D3 4 × 4 |
| Lab | 100 | **100** | 30 + 40 + 30; solusi acuan setiap varian `PASS` di semua test (validator; CPython 3.10–3.13) |
| Proyek | 100 | **100** | Contoh E01 dihitung evaluator = 60 + 20 + 10 + 10 |
| Concept | 20 | **20** | 4 + 3 + 4 + 3 + 3 + 3; CE-S2 maks = jumlah kunci; CE-S3 maks = n − 1; CE-S4 k = 4 |

Durasi teori (rumus A.4, dihitung dari blueprint W11): format TF-1 10 ·
TF-2 3 · TF-3 3 · TF-4 3 · TF-5 1; kesulitan D1 8 · D2 8 · D3 4 (TP-B
40/40/20). S = 1680 detik → S_buffer = 1848 → standar ⌈1848/60⌉ + 2 =
**33 menit**; review 12; TA-B 50 (di luar 480). HA-A fase 3 (D-32):
M 150 · U 45 · L 150 · P 90 · C 30 · R 15 = 480; lab 3 × 50 menit.
XP = 305 (13 identitas). Σ `t_ms` per varian lab: 1800 / 3000 / 1800;
proyek 10 × 300 = 3000 (≤ 3000, KA-02.5). Waktu jalan solusi acuan proyek
di CPython desktop hanya dicetak generator sebagai informasi (bukan asersi;
12–15 ms per test pada run penyusun, termasuk memulai interpreter). Itu
catatan perencanaan, bukan pengukuran Android. Test panjang tidak dinilai
tidak dijalankan pemeriksa aplikasi, sehingga tidak memakai anggaran ini.

Posisi kunci (TF-1/TF-4 tunggal, CE-S1, koreksi CE-S5)
`{a: 8, b: 7, c: 8, d: 7}`. Kunci CE-S2 berbeda antarvarian
(s05 `[a,b,d]`/`[c,d,e]`; s06 `[b,c,e]`/`[a,d,e]`); kunci K4 proyek
`c, a, d, b, c`.

## 5. Verifikasi (CPython desktop, I54:K-4)

Generator penyusun (`verification/w11gen/gen_w11.py` dan modulnya; sejak
revisi batch 1 di-commit, §19.4) membangkitkan YAML penilaian dan spec lab,
lalu menjalankan **1721 asersi**. Mode bawaan `--check` membangkitkan
ulang ke salinan sementara dan membandingkan 34 berkas per byte dengan
repository: **34/34 identik** (hasil pengujian aktual). Setiap kunci **dan setiap pengecoh
bernilai** diturunkan dengan menjalankan kode atau model miskonsepsi yang
eksplisit, misalnya:

- pengecoh prioritas = ekspresi yang dikelompokkan salah;
- pengecoh batas = operator lawan (`>=` ↔ `>`);
- pengecoh hubung-singkat = urutan operand ditukar (error dijalankan).

Kesetaraan logika (teori s09, s16, s18; concept s02, s05) diperiksa
**menyeluruh** di seluruh domain. Kondisi yang "tidak dihitung" dibuktikan
dengan menggantinya dengan `1 // 0` lalu menjalankan program (teori s11,
concept s04, s05), disertai kontrol bahwa penggantian itu efektif.
Kemudian dilakukan verifikasi **lintas versi** di CPython 3.10.20, 3.11.18,
3.12.3, dan 3.13.18:

| Pemeriksaan | Kasus per versi | Hasil teramati (4 versi) |
|---|---|---|
| Solusi acuan lab (6 varian, 22 test) dan proyek (10 test) → `expected_stdout`; ekspresi/opsi teori s01, s04, s06, s08; program teori lain identik antarversi (`xver_graded.py`) | 72 | 288/288 |
| Contoh negatif (lab 26, proyek 10) gagal ≥ 1 test (`xver_graded.py`) | 36 | 144/144 |
| Semua blok `python` pelajaran (keluaran tertulis; `SENGAJA-SALAH`: jenis + baris), klaim tabel, latihan, pembahasan, kesetaraan logika, `IndentationError` subkelas `SyntaxError`, batas panjang (`xver_lessons.py`) | 154 | 616/616 |
| Contoh remedial, contoh spec lab/proyek, F2/F3, program bernilai teori/concept (`xver_remedial_spec.py`) | 65 | 260/260 |
| Batas `int()`, test panjang tidak dinilai (acuan, bentuk setara, model tanpa `len`), program 1.0 dari commit `ab9ef42`, model tanpa `len` gagal fixture bernilai, dan alternatif benar diterima (`f05_length.py`, W11-F05) | 160 | 640/640 |
| Bukti klasifikasi semantik: program alternatif dan model miskonsepsi (`f02_semantic.py`, W11-F02) | 48 | 192/192 |
| Aturan kutip sama di dalam f-string | 1 | `SyntaxError` di 3.10 dan 3.11; sah di 3.12 dan 3.13 |

Semua kode bernilai dan solusi acuan memakai tanda kutip berbeda di dalam
f-string, sehingga sah di 3.10–3.13. Versi aplikasi belum ditetapkan
(O-04, KA-08.3).

### 5.1 Evaluator dokumentasi proyek (dihitung, bukan ditulis tangan)

| Contoh | Kasus | K1 | K2 | K3 | K4 | Total |
|---|---|---|---|---|---|---|
| E01 | Isian acuan | 60 | 20 | 10 | 10 | 100 |
| E02 | Tanpa `isdigit` sebelum `int()` | 55 | 20 | 10 | 10 | 95 |
| E03 | Operand `and` ditukar (`int()` lebih dulu) | 55 | 20 | 10 | 10 | 95 |
| E04 | Tanpa batas atas 100 | 55 | 20 | 10 | 10 | 95 |
| E05 | Urutan kategori dari ambang terkecil | 40 | 20 | 10 | 10 | 80 |
| E06 | Status memakai `or` | 45 | 20 | 10 | 10 | 85 |
| E07 | Bentuk setara (bersarang, rentang berantai) | 60 | 20 | 10 | 10 | 100 |
| E08 | F2 = `true` (huruf kecil) | 60 | 20 | 5 | 10 | 95 |
| E09 | F2 = `False` | 55 | 20 | 10 | 10 | 95 |
| E10 | F3 = `"C"` (bertanda kutip) | 60 | 20 | 5 | 10 | 95 |
| E11 | F3 = `B` | 55 | 20 | 10 | 10 | 95 |
| E12 | Program memakai prompt di `input()` | 10 | 20 | 10 | 10 | 50 |
| E13 | Program kosong, isian lain benar | 10 | 14 | 10 | 10 | 44 |
| E14 | Semua isian kosong | 0 | 0 | 0 | 0 | 0 |
| E15 | K4 dua jawaban salah | 60 | 20 | 10 | 6 | 96 |
| E16 | Tanpa pemeriksaan panjang (solusi acuan 1.0) | 55 | 20 | 10 | 10 | 95 |

Setiap baris dihitung evaluator generator dan dibandingkan dengan harapan
yang ditulis tangan lebih dulu (keduanya sama). Kredit independen (MR-2):
F2/F3 dinilai terhadap kunci konstanta, bukan terhadap keluaran program
pelajar.

### 5.2 Test proyek dan nilai batas (D-33 A.3)

Sepuluh test memvariasikan setiap batas kategori dan nilai tepat di
bawahnya, batas kehadiran, keempat catatan, spasi tepi, dan dua jenis
nilai tidak valid:

| Test | Yang diuji |
|---|---|
| 1 (terlihat) | 84/90 → B, LULUS (satu di bawah A) |
| 2 | 74/95 → C (batas lulus 74/75 dari bawah), nama berspasi |
| 3 | 75/80 → B, LULUS (kedua batas tepat) |
| 4 | 85/79 → A, kehadiran kurang |
| 5 | `0085`/100 → nilai tidak valid (nol di depan; 4 karakter melebihi domain 1–3 digit) |
| 6 | 60/70 → C, nilai dan kehadiran kurang |
| 7 | 59/85 → D (satu di bawah C) |
| 8 | ` 100 `/80 → A (spasi di tepi nilai) |
| 9 | `8O` → nilai tidak valid (huruf O) |
| 10 | `101` → nilai tidak valid (di atas 100) |

Tidak ada keluaran `float`. Kehadiran dijamin bilangan bulat oleh domain,
sehingga hanya nilai yang divalidasi. Ini membedakan nilai yang **dijamin**
dari nilai yang **tidak dijamin** (pelajaran W10-F01).

## 6. Matriks kesetaraan varian (QC-04)

| Slot | Konsep inti | vA ↔ vB |
|---|---|---|
| s01 | hasil `>=` / `!=` | `7 >= 7` → True ↔ `9 != 9` → False; pengecoh identik jenisnya (nilai lawan, bilangan, SyntaxError) |
| s02 | `int`/`float` menurut nilai | `10 == 10.0`, `!=` ↔ `3 < 3.0`, `<=` |
| s03 | `=` di kondisi → SyntaxError | baris 2 ↔ baris 3; distraktor "tidak ada error" dan baris sah lain |
| s04 | urutan teks per kode karakter (D3) | `"Zebra" < "apel"` ↔ `"10" < "9"`; pengecoh model "abjad"/"bilangan" dijalankan |
| s05 | jembatan W6 (KA-07.2) | lima pernyataan `and`/`or`/`not`; tiga benar, posisi berbeda (`[a,c,e]` / `[b,c,d]`) |
| s06 | prioritas `not` → `and` → `or` | `not True and False or True` ↔ `False and not True or True`; kedua varian memakai ketiga operator, dan dua model miskonsepsi memberi pengecoh yang sama (§18) |
| s07 | perbandingan sebelum `not` | `x > 5 and not y == 3` ↔ `a > 5 or not b == 4`; pengecoh model `(not y) == 3` |
| s08 | hubung-singkat sebagai pengaman (D3) | `isdigit` sebelum `int` ↔ `len` sebelum indeks; tiga pengecoh identik jenisnya (urutan ditukar, tanpa pengaman, `or`) |
| s09 | negasi kondisi gabungan (De Morgan) | `not (… or …)` dengan `in` ↔ `not (… and …)` dengan perbandingan; tiga opsi setara, dua tidak |
| s10 | if–else di nilai batas | `30 > 30` (else) ↔ `17 >= 17` (if); baris di luar blok |
| s11 | urutan if–elif (TF-5) | 72 pada `>=` 85/70/50 ↔ 25 pada `<` 20/30/40; langkah keempat "kondisi sesudahnya tidak dihitung" |
| s12 | blok if dua baris dilewati | stok 7 ↔ poin 90 |
| s13 | batas dalam rantai | 75 pada `>=` (B) ↔ 70 pada `>` (else) |
| s14 | urutan rantai salah (D3) | 90 pada `>= 60` dulu ↔ 20 pada `< 40` dulu |
| s15 | elif setelah normalisasi | ` b ` → Bengkel ↔ ` r` → Rabu |
| s16 | kondisi rentang | 75–84 ↔ 60–74; tiga setara (termasuk berantai dan negasi), dua tidak (`>`/`<`, `or`) |
| s17 | bersarang, `else` dalam | umur/kartu ↔ sandi/aktif |
| s18 | bersarang ≡ `and` | member/total ↔ hadir/tugas; pengecoh `or`, `>`, `not` |
| s19 | validasi sebelum konversi (D3) | tanda minus ↔ titik desimal; struktur identik `if not teks.isdigit()` → `elif len(teks) > 3 or int(teks) …` → `else` (TPL-17 2.0, W11-F05); pengecoh: lolos isdigit lalu ditolak nilai, spasi tepi, digit valid |
| s20 | `if k in d` menambah nilai lama | kunci pertama ↔ kunci kedua dari dua kunci |

Concept s01–s06: register kesetaraan di matriks (6/6 PASS). Lab: setiap
aktivitas punya struktur identik antarvarian (jumlah test, poin, `t_ms`,
visibilitas, jumlah contoh negatif, jenis kasus tersembunyi). Proyek
memakai satu versi (MPV-A).

## 7. Model sederhana vs kenyataan (QC-05)

| Model W11 | Kenyataan | Tempat disebut |
|---|---|---|
| `and`/`or` menghasilkan `True`/`False` | Python mengembalikan salah satu operand (`"" or "kosong"` → `"kosong"`); bool hanya bila operand bool. Kursus memakai `and`/`or` pada nilai bool | les-02 §1–§2 |
| Teks diurutkan menurut kode karakter | Berlaku untuk ASCII; huruf non-ASCII tidak dibahas | les-01 §4 |
| `True`/`False` hanya dibandingkan dengan bool | `True == 1` bernilai True (bool adalah bentuk khusus int); tidak dipakai | les-01 §5 |
| Kondisi `if` ditulis sebagai perbandingan eksplisit | Kondisi boleh nilai apa pun (aturan `bool()`, W10) | les-03 §6 |
| `isdigit()` True → `int()` berhasil | Tidak dijamin: di luar ASCII (`"²"`) dan untuk teks digit lebih dari 4300 digit (CPython 3.10.20–3.13.18: `ValueError`, nol di depan ikut dihitung). Domain spec ASCII dan setiap nilai yang tidak dijamin diperiksa panjangnya dengan `len()` sebelum `int()` (W11-F05) | les-04 §3, §8; spec; remedial R-VALIDATE |
| Prioritas = urutan pengelompokan | Urutan perhitungan tetap dari kiri; operand kanan `and`/`or` dapat dilewati | les-02 §3, §5 |
| IndentationError | Subkelas `SyntaxError`; nama jenis ini tidak dinilai (KA-08.2) | les-03 §3 |

## 8. Tumpang-tindih dan visibilitas (QC-06, QC-11)

Pemindai penyusun (`verification/xver/qc06_overlap.py`) membandingkan
baris dan span kode pelajaran + remedial dengan **semua** YAML bernilai.
Hasil setelah revisi batch 1: **10 hit**, semuanya pola umum yang wajib
diajarkan (`isdigit()`, `split(";")`, `len(bagian) == 2`, `len(b) == 2`,
`bagian[1]`, `bagian = input().split(";")`, `teks = input().strip()`,
`kode = input().strip().upper()`, rumus De Morgan `not (p or q)` /
`not (p and q)`). `if teks.isdigit():` tidak lagi sama karena teori s19
kini memakai `if not teks.isdigit():`. Daftar pola yang diterima adalah
klaim penyusun setelah tinjauan manual; pemindai gagal bila muncul hit di
luar daftar itu. Tinjauan semantik manual menemukan dan memperbaiki:

| Temuan | Tindakan |
|---|---|
| Program validasi les-04 §3 hampir sama dengan teori s19 (pesan dan rentang) | Teori s19 diganti domain umur dengan pesan berbeda |
| Contoh terbimbing les-04 (split + pengaman + `if k in d` + cetak dict) hampir menjadi templat lab act-03 | **Diganti** pendaftaran lomba (`not in` untuk menolak data ganda, tanpa akumulasi) |
| Remedial R-ELIF memakai `total >= 100000`, sama dengan kode teori s18 | Ambang diganti 150000/300000 |
| Label latihan les-03 `baik`/`cukup` sama dengan teori s13 vB | Diganti emas/perak/perunggu |
| `print("terima kasih")` les-04 sama dengan teori s12 vB | Diganti `layanan selesai` |
| Langkah `(False and False) or True` les-02 sama dengan penjelasan teori s06 | Diganti ekspresi konteks soal |
| Contoh pelajaran memakai perbandingan berbeda dari butir (mis. `15 <= 15`, `"Kucing" < "anjing"`, `"100" < "25"`) | Diterima: konsep sama, data berbeda, butir menuntut penerapan |

**Visibilitas.** `spec.md` lab dibangkitkan dari `checks.yaml` dan hanya
memuat test terlihat; test tersembunyi hanya dihitung jumlahnya (D-36 HF-A;
validator memeriksa `case_description` tidak membocorkan baris stdin atau
keluaran, termasuk kata pendek seperti `ya`). Kunci teori/concept, solusi
acuan, contoh negatif, dan contoh evaluasi hanya ada di YAML penilai. Stdin
terlihat tidak memuat spasi di akhir baris (aman untuk `git diff --check`).

## 9. Matriks bukti per butir (ringkas)

| Butir | Bukti kunci | Bukti pengecoh |
|---|---|---|
| Teori ekspresi (s01, s04, s06, s07) | `print(...)` dijalankan | model miskonsepsi dijalankan (≠ kunci) |
| Teori penelusuran (s10, s12, s13, s14, s17) | program dijalankan dengan `input_lines` | setiap opsi ≠ keluaran; model operator batas di s10/s13 |
| Teori TF-2 (s05, s09, s16) | setiap pernyataan / kesetaraan dievaluasi (menyeluruh) | idem |
| Teori s03 | `compile()` → `SyntaxError` di baris kunci; tanpa keluaran | dengan `==` program sah |
| Teori s08, s19 | setiap opsi dijalankan; hanya kunci tanpa error / hanya kunci mencetak target; s19: masukan digit panjang ditolak tanpa error, model tanpa `len` → `ValueError` | jenis error pengecoh sesuai rasional |
| Teori s11 (TF-5) | keluaran + kondisi ketiga tidak dihitung (`1 // 0`) + kontrol | — |
| Teori s18 | setiap opsi dibandingkan dengan kode bersarang di 12 kombinasi | idem |
| Concept s01–s06 | setiap ekspresi/program/pernyataan dijalankan; pengelompokan setara (50 kombinasi) dan salah (berbeda di ≥ 1) | R5 s01 = model batas dijalankan |
| Lab | solusi acuan = `expected_stdout`; contoh negatif gagal ≥ 1 test, dengan kode hasil yang diharapkan (mis. tanpa `len(b) == 2` → c03 `FAIL_ERROR`); act-03: 11 test panjang tidak dinilai per varian, keluaran ditulis tangan = acuan | — |
| Proyek | 10 test; 10 contoh negatif; bentuk setara lulus semua; F2/F3 dan model salahnya dijalankan; 13 test panjang tidak dinilai (acuan dan bentuk setara) | — |

## 10. QC-01–QC-13

| QC | Hasil penyusun | Bukti |
|---|---|---|
| QC-01 kebenaran teknis | Ya | §5; semua klaim dijalankan di 4 versi |
| QC-02 ramah pemula | Ya | Contoh berjenjang; diagram dengan deskripsi teks; miskonsepsi per pelajaran |
| QC-03 LO terukur | Ya | §3; 6 LO ↔ 6 kompetensi ↔ butir |
| QC-04 kesetaraan varian | Ya | §6; register matriks 6/6 |
| QC-05 model vs kenyataan | Ya | §7 |
| QC-06 tumpang-tindih | Ya | §8; 10 hit generik (daftar diterima), 6 perbaikan |
| QC-07 kunci dan aturan kredit | Ya | Kunci eksplisit; CE-S2/S3/S4/S5 `credit_rule`; TF-2 TP-B |
| QC-08 aritmetika | Ya | §4; validator dan generator |
| QC-09 fixture deterministik | Ya | Tanpa keacakan/waktu/berkas; stdin ASCII; generator `--check` 34/34 identik; waktu jalan tidak ditulis ke berkas |
| QC-10 rubrik objektif | Ya | §5.1; MR-A; K1–K3 aturan mesin; K4 pilihan tunggal |
| QC-11 visibilitas | Ya | §8; D-36 HF-A |
| QC-12 durasi | Ya | §4; HA-A 480; ujian 33 menit |
| QC-13 cakupan kompetensi | Ya (anotasi penulis) | Matriks: 18/18 PASS, 0 OPEN, 0 GAP; kesetaraan 6/0. Setelah W11-F02, setiap `kuat` teori yang dipertahankan dan setiap penurunan didukung model yang dijalankan (`f02_semantic.py`); anotasi tetap penilaian penyusun, bukan review independen |

## 11. Kepatuhan kontrak antarmodul KA-01–KA-10

| KA | Berlaku | Bukti |
|---|---|---|
| KA-01 | Ya | Subset W9–W11 (validator AST pada solusi acuan, `code`, blok pelajaran); `KA-PRATINJAU` tidak dipakai; `SENGAJA-SALAH` hanya untuk contoh error |
| KA-02 | Ya | stdin per baris; `input()` tanpa prompt; normalisasi; Σ `t_ms` ≤ 3000; `case_description` tanpa nilai; solusi acuan + ≥ 3 contoh negatif per varian lab dan 9 di proyek; tanpa float di keluaran yang diharapkan |
| KA-03 | Tidak | Fungsi buatan mulai W12 |
| KA-04, KA-05 | Tidak | SQL/HTML/Git W13–W15 |
| KA-06 | Tidak wajib di W11 | Jembatan indeks W8 ada di W9/W10 |
| KA-07 | Ya | les-02 `bridges: [KA-07]`; KA-07.2: tabel W6 AND/OR/NOT ↔ `and`/`or`/`not`, tabel kebenaran True/False, prioritas `not` → `and` → `or` (ditambah: perbandingan di atas `not`); teori s05 menilai jembatan itu |
| KA-08 | Ya | Tanpa `try`; error dinilai dari jenis (`SyntaxError`, `ValueError`, `TypeError`, `IndexError`) + baris; **KA-08.4**: validasi otomatis sebelum konversi dengan `if` + `isdigit`/`len`/perbandingan (les-04, lab act-03, proyek, teori s19, concept s06); domain ASCII (W10-F01) |
| KA-09 | Ya | Glosarium keempat pelajaran memakai istilah kanonik (`kondisi`, `percabangan`, `nilai Boolean`, `kunci`, `galat (error)`); validator |
| KA-10 | Ya (pemasok) | **KA-10.5** `if k in d` + pemberian nilai (les-04 §5, teori s20, concept s06, lab act-03); **KA-10.8** kondisi dan `and`/`or`/`not` dinilai (§17) |

## 12. CA-01–CA-11 (CURRICULUM_PRODUCTION_PLAN)

| CA | Hasil | Catatan |
|---|---|---|
| CA-01 13 bagian templat | Ya | module.yaml (TPL-01–03, 15, 17, 18), pelajaran (TPL-04), teori/concept/lab/proyek/remedial/review |
| CA-02 empat komponen, poin bulat | Ya | 56 / 100 / 100 / 20 |
| CA-03 kunci dan aturan kredit eksplisit | Ya | §10 QC-07 |
| CA-04 test lab deterministik | Ya | Dijalankan di CPython desktop; tidak ada klaim runtime Android |
| CA-05 varian remedial | Ya | 2 varian per slot/aktivitas (VR-B); proyek MPV-A |
| CA-06 materi inti offline | Ya | Tanpa video/server |
| CA-07 bahasa Indonesia, istilah Inggris dijelaskan | Ya | `english_terms` dan glosarium |
| CA-08 diagram punya deskripsi teks | Ya | 8 diagram dengan `alt` dan `long_description` |
| CA-09 durasi HA-A 480 | Ya | §4 |
| CA-10 tanpa AI grading/tutor | Ya | Penilaian mesin deterministik |
| CA-11 review manusia dan penerimaan owner | **BELUM** | Menunggu review independen ChatGPT dan penerimaan owner |

## 13. Regresi F-01–F-72 (penerapan pada modul baru)

| Temuan | Makna historis | Berlaku? | Metode | Hasil teramati |
|---|---|---|---|---|
| F-01–F-06 | Kebenaran fungsional, dependensi, batas skor | Berlaku | Test I/O per test; F2/F3 terhadap kunci; `depends_on`; tanpa gerbang nol global | E01–E15 dihitung |
| F-07–F-08 | Bukti per butir dan visibilitas | Berlaku | §9; pemindai QC-06 + tinjauan semantik | 6 tumpang-tindih diperbaiki |
| F-09–F-23 | Maksimum, normalisasi, kesetaraan, input rusak | Berlaku | Validator; KA-02.3; fixture spasi dan nilai rusak; program kosong → `FAIL_ERROR` | 56/100/100/20 |
| F-24–F-27 | Keamanan skill, bukti aktivasi | Berlaku (proses) | Tidak diubah | — |
| F-28–F-48 | Asumsi eksplisit, akurasi, kredit independen | Berlaku | Domain per varian, termasuk domain karakter ASCII dan pembedaan nilai dijamin/tidak dijamin | — |
| F-49–F-59 | Temuan asli yang dipulihkan | Berlaku | Semua bentuk setara diterima (test I/O, bukan struktur kode) | E07 = 100 |
| F-60–F-70 | Akurasi pelajaran, remedial, konsistensi | Berlaku | Semua contoh dijalankan di 4 versi | 616 + 260 pemeriksaan lulus |
| F-71–F-72 | Dependensi validitas, koleksi rusak | Berlaku | Isian kosong → hanya pemeriksaan terkait 0; formulir kosong (MR-6) | E13, E14 |

## 14. Batas penilaian objektif dan bukti reviewer

Penilaian otomatis membuktikan keluaran program pada fixture tertulis dan
pilihan pada butir tertutup. Penilaian itu tidak membuktikan:

- bahwa pelajar menulis program dengan struktur tertentu (D-33 CR-2: hanya
  keluaran yang dinilai), sehingga bukti semantik lab/proyek untuk konsep
  struktural dicatat `lemah` (§15);
- perilaku di runtime Android (O-04, LB-2 NOT VERIFIED);
- durasi pada pelajar nyata.

Reviewer dapat mengulang semua bukti dari checkout PR dengan
`python3 -B curriculum/mod-w11/verification/run_all_w11.py --gates`
(§19.4), atau per langkah: `check_w09_w16.py --require 11`,
`run_all.py --official`, generator `--check`, skrip `xver/`, dan membaca
`rubric.yaml` (solusi acuan, contoh negatif, bentuk setara, contoh
evaluasi, test panjang tidak dinilai).

Batas panjang (W11-F05): sejak revisi batch 2, test bernilai lab act-03
c01 (kedua varian) dan proyek c05 membedakan program yang lupa batas
panjang (`FAIL_OUTPUT`), lewat masukan bernol di depan yang melebihi
panjang domain. Masukan 5000 digit tetap di test tidak dinilai (§20).

## 15. Data cakupan dan anotasi semantik (QC-13)

Data W11 di matriks: 18 konsep wajib (s01 4, s02 3, s03 2, s04 3, s05 3,
s06 3), semuanya PASS (a) lewat slot concept AB `kuat`, ditambah lokasi
lain.

**Aturan anotasi (diperketat W11-F02).** Sebuah lokasi hanya `kuat` bila
model miskonsepsi konsep itu, atau program alternatif yang **tidak**
memakai konstruksi konsep itu, memberi hasil yang **berbeda** dari kunci
pada fixture tersebut. Keluaran benar pada nilai batas atau penolakan
masukan berhuruf hanya membuktikan perilaku keluaran. Contoh negatif yang
gagal di sebuah test membuktikan kekuatan test, bukan pemahaman konsep.
Aturan ini tidak menambah pemeriksaan struktur kode pada penilaian (D-33
CR-2 tetap: hanya keluaran yang dinilai); ia hanya mengatur klasifikasi
bukti di matriks. Setiap penurunan dan setiap `kuat` teori yang
dipertahankan dibuktikan dengan menjalankan model atau alternatifnya
(`verification/xver/f02_semantic.py`, 48 kasus × 4 versi).

Setelah revisi tidak ada lagi lokasi lab/proyek yang `kuat` di W11. Bukti
kuat berasal dari concept AB dan teori (§19.3).

| Lokasi `lemah` | Alasan |
|---|---|
| act-01.c02, act-02.c02, proyek K1.c03 (batas `<`/`>=`) | `usia <= 11`, `berat <= 4`, `persen > 79`, `persen > 89`, `nilai > 74`/`hadir > 79` lulus test yang sama (bilangan bulat) |
| act-03.c02, proyek K1.c09 (`isdigit` sebelum `int`) | Program dengan `isdecimal()` lulus test yang sama; penolakan huruf tidak membuktikan `isdigit()` secara khusus |
| proyek K1.c11 (F2, perbandingan sebelum logika) | Jawaban satu nilai Boolean; model `not (74 >= 75 and 90 >= 80)` juga memberi `True` |
| teori s17 untuk "if dalam hanya diperiksa bila luar True" | Kondisi luar True di kedua varian; model "if dalam selalu diperiksa" memberi kunci. s17 tetap `kuat` untuk pasangan `else` |
| teori s20 untuk `if k in d` | Hanya cabang kunci lama; program tanpa `if k in d` (selalu menambah) memberi kunci |
| teori s06 vA untuk "`not` sebelum `and`" | Model "`and` sebelum `not`, `or` terakhir" memberi kunci; hanya model "`not` atas seluruh sisa" yang dibedakan |
| Lab act-01 untuk "blok if hanya bila True" | Keluaran dapat dicapai tanpa `if` (indeks list dengan bool, tidak diajarkan); lulus test tidak menunjukkan pemahaman blok |
| Lab act-02, proyek untuk "kondisi diperiksa dari atas" | `if` terpisah dengan rentang lengkap memberi keluaran sama |
| Lab act-03, proyek untuk "hubung-singkat" | `if` bersarang memberi keluaran sama |
| Lab act-03 untuk "else berpasangan…" dan "if k in d" | Bersarang dapat diganti `and`; dict awal hanya satu kunci, sehingga perbandingan dengan kunci literal memberi keluaran sama |

Data W9 dan W10 di matriks tidak diubah; paragraf status matriks
diperbarui (W10 diterima, W11 diisi). W12 tetap kosong.

## 16. Penerapan temuan review W9 dan W10

| Temuan | Penerapan di W11 |
|---|---|
| W09-F01 / W10-F02–F04 definisi tepat | `and`/`or` mengembalikan operand (hanya bool bila operand bool); prioritas dibedakan dari urutan perhitungan; perbandingan teks menurut kode karakter (ASCII); `elif` tidak menghitung kondisi sesudahnya; `IndentationError` subkelas `SyntaxError`; "tidak pernah"/"selalu" hanya untuk klaim yang dijalankan |
| W09-F02/F03 kesetaraan varian | Setiap varian concept menilai semua konsep slotnya; teori s06 ditulis ulang agar kedua varian memakai ketiga operator logika (§18) |
| W09-F04 bukti semantik | §15: lab/proyek `kuat` hanya bila test menuntut konsep; konsep struktural `lemah`; concept s02 ditulis ulang agar urutan tidak dapat ditebak dari kurung bersarang (§18) |
| W10-F01 batas domain ASCII | Semua spec, lab `io_contract`, module.yaml, pelajaran 4, remedial; stdin semua test diperiksa ASCII; nilai dijamin vs tidak dijamin dibedakan di setiap tabel domain |
| W10-F01 lanjutan pemeriksaan manual vs otomatis | Pelajaran 4 §3 (tabel W10 manual ↔ W11 otomatis); KA-08.4 kini dipenuhi dengan `if` |
| TPL-17 | Semua butir `1.0`; perubahan selama produksi (§18) terjadi sebelum PR dibuka untuk review. Revisi review batch 1 memakai `1.1`/`2.0` (§19.5) |

## 17. Bukti pemasok capstone (KA-10.8, KA-08.4, KA-10.5)

Topik W11 yang dibutuhkan W16 dinilai di **kedua** varian (teori/concept AB)
**dan** dipakai produktif di lab/proyek. Kolom "Kuat" hanya memuat lokasi
yang menilai konsep secara semantik.

| Topik | Bukti kuat (semua jalur) | Produktif (lab/proyek; semuanya `lemah` sejak W11-F02) |
|---|---|---|
| Kondisi `if`/`elif`/`else` | concept s03, s04 AB; teori s10 (vA blok if, vB else), s11 AB, s12 AB, s13 (vA cabang pertama dan else; AB batas), s14 AB | lab act-01, act-02; proyek K1 |
| `and`/`or`/`not` dan prioritas | concept s02 AB; teori s05, s06 (`and` sebelum `or`), s07, s09, s16 AB | lab act-02 (`and not`); proyek K1 status, K1.c11 |
| Hubung-singkat sebagai pengaman | concept s06 AB; teori s08 AB | lab act-03, proyek K1.c09 (bersarang setara) |
| Validasi sebelum konversi (KA-08.4) | concept s06 AB; teori s19 AB (keduanya kini memeriksa panjang sebelum `int()`) | lab act-03.c02, proyek K1.c09 (`isdecimal()` setara pada fixture) |
| `if k in d` (KA-10.5) | concept s06 AB | lab act-03; teori s20 (hanya cabang kunci lama) |
| Perbandingan batas | concept s01 AB; teori s10, s13, s16 AB | lab act-01.c02, act-02.c02, proyek K1.c03 (operator lain setara pada fixture) |

Pola validasi yang **diajarkan dan dinilai** di W11 (tanpa konstruksi
W12): `split` → `len(...) == n` → `isdigit()` dan batas panjang dengan
`len()` sebelum `int()` → `> 0` → `if k in d` (tambah atau nilai awal).
Perulangan dan fungsi yang melengkapi `parse_line`, `validasi`, dan
`total_per_modul` tetap tugas W12. Kontrak capstone KA-10.2 sendiri tidak
memuat batas panjang untuk `menit`; itu temuan di luar lingkup W11 yang
dilaporkan untuk keputusan owner (§19.6), bukan diubah di sini.

## 18. Temuan audit penyusun selama produksi (sebelum review)

| Temuan | Tindakan |
|---|---|
| Teori s06: vA menilai `and` vs `or`, vB menilai `not` vs `and` (tidak setara; pola W09-F02) | Ditulis ulang: kedua varian memakai `not`, `and`, `or` (`not True and False or True` / `False and not True or True`). Nilai dipilih lewat pencarian menyeluruh agar dua model miskonsepsi (`or` sebelum `and`; `not` mengenai seluruh sisa) memberi pengecoh yang sama |
| Concept s02: item menulis kurung bersarang, mis. `(not (x > 5))` memuat `(x > 5)`, sehingga urutan dapat ditebak dari struktur (bukti semantik lemah) | Item ditulis per kelas operator tanpa kurung; vB meminta arah sebaliknya (paling lemah → paling kuat) |
| Concept s01: batas `>=`/`>` (inti brief D-33, uji 74/75) belum menjadi konsep wajib | Konsep wajib pertama diganti "`<=`/`>=` mencakup nilai sama, `<`/`>` tidak"; R5 kedua varian = model miskonsepsi batas yang dijalankan. Konsep "hasil perbandingan bool" tetap dinilai teori s01/s02 |
| Remedial R-ELIF soal 3 ambigu ("kondisi pertama ditulis …") | Soal menyatakan urutan dua cabang ditukar; jawaban diverifikasi (cabang 20% tidak tercapai, dibuktikan dengan `1 // 0`) |
| Test act-02 dengan keluaran kembar dan `case_description` yang memuat kata stdin (`tidak`, `aktif`, `mati`) | Fixture diganti agar setiap test berbeda keluarannya; deskripsi ditulis ulang (validator D-36 lulus) |
| Enam tumpang-tindih materi–butir (§8) | Diperbaiki |

## 19. Revisi review batch 1 (W11-F02, W11-F03, W11-F05)

Review ChatGPT putaran 1: **NO-GO**. Owner mengizinkan revisi pada branch
dan PR yang sama (#69), dengan lingkup `curriculum/mod-w11/` dan
`docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md`. HEAD sebelum revisi
`ab9ef42`.

### 19.1 Disposisi

| Temuan | Disposisi |
|---|---|
| W11-F01 | Ditutup reviewer; tidak diubah |
| W11-F02 klaim semantik `kuat` berlebih | **Diperbaiki** (§15, §19.3); audit horizontal 18 konsep menemukan 4 klaim varian teori tambahan |
| W11-F03 bukti tambahan tidak dapat diulang | **Diperbaiki**: generator dan skrip verifikasi di-commit di `verification/` (§19.4) |
| W11-F04 integrasi jangkar penerimaan | **Ditunda** sesuai instruksi; mengikuti tugas INT, tidak didahului |
| W11-F05 batas digit `int()` | **Diperbaiki** dengan pemeriksaan panjang sesuai domain sebelum `int()` (§19.2) |

### 19.2 W11-F05: batas panjang sebelum `int()`

**Fakta (hasil pengujian aktual, CPython 3.10.20, 3.11.18, 3.12.3,
3.13.18):** `sys.int_info.default_max_str_digits` = 4300. `int("9" * 4300)`
berhasil; `int("9" * 4301)` dan `int("0" * 4301)` → `ValueError` (nol di
depan ikut dihitung). Spasi tepi tidak dihitung. Untuk `"9" * 5000`,
`isascii()` dan `isdigit()` sama-sama `True`. Jadi klaim "lolos
`isdigit()` → `int()` pasti berhasil" salah juga untuk masukan ASCII.

**Penyelesaian.** Setiap nilai yang **tidak dijamin** diperiksa panjangnya
dengan `len()` sebelum `int()`, dengan batas dari domain data, bukan dari
batas interpreter. Konstruksinya hanya `len`, perbandingan, `and`/`or`,
dan `if`/`elif` (subset W11). Tidak ada `import`, `try`/`except`,
perubahan konfigurasi interpreter, atau konstruksi W12. Nilai yang
**dijamin** domain kini ditulis dengan jumlah digit terbatas.

| Tempat | Sebelum (1.0) | Sesudah |
|---|---|---|
| Proyek: nilai | `isdigit() and int(...) <= 100` | `isdigit() and len(nilai_teks) <= 3 and int(...) <= 100`; spec: nilai sah 1–3 digit |
| Proyek: kehadiran (dijamin) | "bilangan bulat 0–100" | "0–100, ditulis 1–3 digit" |
| Lab act-03 menit / harga | `isdigit() and int(...) > 0` | `+ len(b[1].strip()) <= 3` (menit) / `<= 7` (harga) |
| Lab act-01/02 (dijamin) | "0–99", "1–50", "0–100" | ditambah "ditulis 1–2/1–3 digit" |
| Teori s19 | `if teks.isdigit(): int(teks)` lalu rentang | `if not teks.isdigit()` → `elif len(teks) > 3 or int(teks) …` → `else` (`or` berhenti sebelum `int()`) |
| Concept s06 | `len(bagian) == 2 and isdigit()` | `+ len(bagian[1].strip()) <= 3` / `<= 7`; pernyataan dan kunci tetap |
| les-04 §3, §4, §7, latihan 3–4, miskonsepsi, ringkasan | tanpa batas panjang; pembahasan latihan 4: "hanya (b) aman" | batas panjang di setiap contoh; latihan 4 opsi (d) baru, pembahasan "hanya (d)" |
| les-02 §5, remedial R-VALIDATE | tanpa batas panjang | kalimat batas panjang; latihan remedial `len(...) <= 2` dan soal (f) `Senin;003` |
| `io_contract` (module, lab), spec lab/proyek | "lolos `isdigit()` selalu dapat diubah `int()`" | klaim dicabut; batas 4300 digit dan batas panjang domain dinyatakan |

**Representasi yang kini ditolak (diungkap eksplisit, tidak diam-diam).**
Menurut teks spec 1.0, nilai proyek seperti `0085`, menit seperti `1000`
atau `0045`, dan harga seperti `10000000` atau `00005000` sah; begitu
juga teks berisi ribuan digit. Teks digit yang sangat panjang tidak dapat
diproses `int()` di CPython yang diuji, sehingga batas domain tidak dapat
dihindari. Spec 2.0 menuliskan batasnya beserta contoh sah dan tidak sah
(mis. `085` sah, `0085` tidak). Aturan kategori, status, catatan, dan
kelulusan (D-33) **tidak berubah**. Tidak ada masukan test bernilai yang
terdampak: semua `checks` lab dan kriteria K1–K3 proyek identik per isi
dengan `ab9ef42` (dibandingkan otomatis). Batas 3/7 digit adalah keputusan
penyusun untuk konten W11, bukan perubahan kebijakan global. Bila owner
menghendaki batas lain, cukup konstanta yang diubah.

**Keterbatasan (diungkap; diselesaikan di batch 2, §20).** Jumlah test bernilai, bobot, anggaran waktu,
dan kesetaraan varian dipertahankan. Akibatnya tidak ada test bernilai
yang membedakan program tanpa batas panjang: solusi acuan 1.0 lulus semua
test bernilai. Pemeriksaan panjang dibuktikan lewat **test tidak dinilai**
(`nongraded_length_tests`): lab act-03 11 per varian, proyek 13. Test itu
mencakup batas panjang, digit panjang (5000 digit, 5000 nol di depan),
kosong, spasi tepi dan spasi di tengah, nol di depan, tanda minus, dan
nilai batas. Keluaran harapannya ditulis tangan lalu dicocokkan dengan
acuan. Menjadikannya test bernilai akan mengubah kontrak fixture dan
memerlukan keputusan owner.

**Bukti sebelum/sesudah (hasil pengujian aktual, 4 versi):**

| Program | Sebelum (1.0, `ab9ef42`) | Sesudah |
|---|---|---|
| Solusi acuan proyek, act-03 vA/vB (identik per byte dengan model `without_length_check`) | 5000 digit → `ValueError` (`FAIL_ERROR`); `0085`/`1000`/`0045` diterima | ditolak tanpa error |
| Teori s19 vA/vB, concept s06 vA/vB (kode 1.0 dari git) | 5000 digit → `ValueError` | ditolak tanpa error |
| les-04 latihan 4 (b) | dinyatakan aman, padahal 5000 digit → `ValueError` | pembahasan dikoreksi; (d) aman |

### 19.3 W11-F02: klasifikasi semantik

Aturan baru di §15. Hasil audit 18 konsep, dibuktikan dengan menjalankan
model/alternatif (`f02_semantic.py`):

| Konsep | Lokasi | Sebelum | Sesudah | Bukti dijalankan |
|---|---|---|---|---|
| `<=`/`>=` mencakup nilai sama | lab act-01.c02, act-02.c02, proyek K1.c03 | kuat | **lemah** | operator setara (`<= 11`, `> 79`, `> 74` …) lulus test yang sama |
| perbandingan sebelum logika | proyek K1.c11 | kuat | **lemah** | `not (74 >= 75 and 90 >= 80)` juga `True` |
| `not` sebelum `and` | teori s06 vA | kuat | **lemah** | model "`and` sebelum `not`" = kunci |
| blok if hanya bila True | teori s10 | AB | **A** | vB: model "blok selalu jalan" = kunci |
| hanya cabang True pertama | teori s13 | AB | **A** | vB: tidak ada kondisi True; model elif → if = kunci |
| else hanya bila semua False | teori s10 A + s13 B | (klaim varian salah) | **s10 B + s13 A** | model "else selalu jalan": = kunci di s10 vA/s13 vB, ≠ di s10 vB/s13 vA |
| if dalam hanya bila luar True | teori s17 | kuat | **lemah** | kondisi luar True di kedua varian |
| `isdigit()` sebelum `int()` | lab act-03.c02, proyek K1.c09 | kuat | **lemah** | `isdecimal()` lulus test yang sama |
| `if k in d` | teori s20 | kuat | **lemah** | tanpa `if k in d` = kunci |

Bukti `kuat` yang **dipertahankan** juga dijalankan, dan semuanya memberi
hasil berbeda dari kunci: c1 (s10, s13 AB), c3 (s04 AB), c5 (s07 AB), c7
(s06 AB), c8 (s10 vA, s12 AB), c9 (s12 AB), c10 (s14 AB), c11 (s11 AB,
s13 vA, s14 AB), c12 (s10 vB, s13 vA), c16 (s19 AB), dan c17 (s08 AB).
Bukti teori lain (s02 vA, s16, s18, s17 untuk `else`) sudah diverifikasi
generator. Setelah revisi, **18/18 konsep tetap PASS (a)** lewat concept
AB `kuat`, dan **6/6 pasangan register kesetaraan tetap PASS** (validator
`check_w09_w16.py --require 11`). Register s06 menyebut batas panjang
yang setara antarvarian. Tidak ada pemeriksaan struktur kode yang
ditambahkan pada penilaian (D-33 CR-2).

### 19.4 W11-F03: prosedur reproduksi

Semua berkas ada di dalam reservasi (`curriculum/mod-w11/verification/`).
Validator repository tidak diubah. Dari akar checkout PR:

```text
python3 -B curriculum/mod-w11/verification/run_all_w11.py            # verifikasi penyusun
python3 -B curriculum/mod-w11/verification/run_all_w11.py --gates    # + gate repository (hanya baca)
W11_PYTHONS="3.10=/jalur/python3.10" python3 -B …/run_all_w11.py     # bila 3.10 tidak ada di PATH
```

Rincian perintah, keluaran yang diharapkan, dan kebutuhan
(`python3` + PyYAML; `git` untuk bukti "sebelum") ada di
`verification/README.md`. Versi CPython yang tidak ditemukan dilaporkan
**NOT RUN**, bukan PASS. Skrip tidak menulis berkas repository:
`--check` membangkitkan ke direktori sementara, bytecode dimatikan
(`-B`, `sys.dont_write_bytecode`, `.gitignore`), dan `run_all_w11.py`
membandingkan `git status` sebelum dan sesudah.

| Jenis bukti | Isi |
|---|---|
| **Hasil pengujian aktual** (dapat diulang) | validator dan gate repository; generator `--check` (1721 asersi, 34/34 berkas identik); `xver_graded.py`, `xver_lessons.py`, `xver_remedial_spec.py`, `f05_length.py`, `f02_semantic.py` di 4 versi CPython; `qc06_overlap.py`; perbandingan `checks` dengan `ab9ef42` |
| **Review statis penyusun** | QC-01–QC-12, CA-01–CA-10, KA-01–KA-10 (§10–§12), kualitas bahasa dan pedagogi, durasi (rumus, bukan uji pelajar), pemilihan batas 3/7 digit |
| **Klaim penyusun, belum diverifikasi** | runtime Android (O-04, LB-2 NOT VERIFIED); durasi pada pelajar; daftar pola tumpang-tindih yang diterima (§8); kesetaraan tingkat kesulitan antarvarian di luar yang diuji; CA-11 |

### 19.5 Versi (TPL-17)

| Berkas | Versi | Alasan |
|---|---|---|
| teori s19 (vA, vB, berkas) | `1.0` → `2.0` | kode stem dan rasional pengecoh berubah; kunci tetap |
| concept s06 (vA, vB, berkas) | `1.0` → `2.0` | kode stem berubah; pernyataan dan kunci tetap |
| lab act-03 (`checks.yaml`, `spec.md`) | `1.0` → `2.0` | solusi acuan dan aturan baris sah berubah; test bernilai tetap |
| proyek (`spec.md`, `rubric.yaml`) | `1.0` → `2.0` | aturan nilai sah, solusi acuan, bentuk setara, stem K4.q1 berubah; kunci, poin, test bernilai, E01–E15 tetap |
| lab act-01, act-02 | `1.0` → `1.1` | klarifikasi `io_contract` dan jumlah digit domain |
| les-02, les-04, remedial, `module.yaml`, review | `1.0` → `1.1` | klarifikasi dan contoh |

`item_id` tetap (XI-6). Poin, bobot, `t_ms`, posisi kunci
`{a: 8, b: 7, c: 8, d: 7}`, kunci CE-S2, dan kunci K4 tidak berubah.

### 19.6 Temuan di luar lingkup (dilaporkan, tidak diubah)

| Temuan | Lokasi | Alasan tidak diubah |
|---|---|---|
| Klaim "dalam domain ASCII, lolos `isdigit()` → `int()` berhasil" masih ada di W10 yang sudah diterima | `curriculum/mod-w10`: `lab/act-01..03/{checks.yaml, spec.md}`, `module.yaml`, les-01 §6 dan §8; catatan W10 di matriks (konsep s02 W10) | Di luar reservasi; data W9–W10 wajib dipertahankan. Perlu tugas terpisah dari owner |
| Kontrak capstone KA-10.2: `menit` sah bila `isdigit` dan > 0, tanpa batas panjang. Dengan `int()`, menit berisi lebih dari 4300 digit → `ValueError`, padahal kontrak menyatakannya `True` | `docs/CURRICULUM_INTERMODULE_CONTRACT.md` KA-10.2 (W16) | Mengubahnya berarti mengubah kontrak capstone, yang menurut instruksi adalah keputusan owner. W11 tidak memerlukan perubahan itu, dan les-04 §6 (pratinjau capstone) tetap mengutip kontrak apa adanya |

## 20. Revisi review batch 2 (W11-F05: fixture bernilai)

Review ChatGPT putaran 2 atas HEAD `0686c14`: **NO-GO**. Owner
mengotorisasi revisi terbatas fixture bernilai agar evaluator membedakan
solusi yang mematuhi batas panjang dari solusi lama tanpa pemeriksaan
panjang. Jumlah fixture, bobot, durasi, `t_ms`, cakupan nilai batas, dan
kesetaraan varian wajib dipertahankan.

### 20.1 Penggantian fixture

Satu test berisi nilai tidak sah tidak dapat sekaligus membedakan "tanpa
batas atas" dan "tanpa batas panjang". Untuk nilai digit 101–999, model
tanpa batas panjang sudah menolak lewat `> 100`. Karena itu sebuah test
dengan nilai sah yang perannya rangkap dipakai ulang, dan perannya
dipindahkan ke test lain.

| Fixture | Sebelum | Sesudah | Peran lama dipindah ke |
|---|---|---|---|
| Proyek c01 (terlihat) | `Rina Wijaya` / `82` / `90` → B, LULUS, `-` | `84` / `90` → keluaran sama | — (82 bukan nilai batas) |
| Proyek c05 | `Nia` / `84` / `100` → B (satu di bawah A) | `Nia` / `0085` / `100` → `nilai tidak valid` | Batas 84 → c01. Kehadiran 100 bukan nilai batas |
| Lab act-03 vA c01 (terlihat) | `W10;45`, `W09;30` | `W10;0045`, `W09;30` → `{'W09': 90}`, 1 | Kunci baru → c02 (`W10`). Penambahan kunci lama tetap di c01 (`W09`) |
| Lab act-03 vB c01 (terlihat) | `sayur;12000`, `buah;8000` | `sayur;00012000`, `buah;8000` → `{'buah': 33000}`, 1 | Kunci baru → c02 (`sayur`). Penambahan kunci lama tetap di c01 (`buah`) |

Cakupan yang **dipertahankan**:
- 10 test proyek × 5 poin × 300 ms; 3 test lab per varian × 10 poin × 600 ms; total 3000 / 1800 ms.
- Batas 85/84, 75/74, 60/59, dan kehadiran 80/79; keempat catatan; spasi tepi; nilai berhuruf; nilai di atas 100.
- Lab: tanpa pemisah, nilai nol, huruf, spasi di sekitar bagian, kunci baru, dan penambahan kunci lama.
- Varian A dan B setara: nol di depan menambah panjang tepat satu karakter di atas batas (3 → 4; 7 → 8).

Setiap test lab per varian tetap punya keluaran berbeda. D-33 A.3 (batas 74/75) tidak tersentuh.

### 20.2 Pembuktian (hasil pengujian aktual)

- **Model tanpa batas panjang** (= solusi acuan 1.0, identik per byte) kini masuk `negative_examples`:
  - lab act-03 menjadi 6 per varian, gagal tepat di c01 (`FAIL_OUTPUT`);
  - proyek menjadi 10, gagal tepat di c05 (`FAIL_OUTPUT`; `0085` diterima sebagai 85).
- **E16** (contoh evaluasi baru) = 55/20/10/10. **E05** berubah dari 75 menjadi 80: test 5 yang lama (84) adalah salah satu test yang gagal, dan kini diganti masukan tidak sah yang ditolak dengan benar. Semua nilai dihitung tangan lebih dulu, lalu dibandingkan dengan evaluator generator.
- **Solusi alternatif yang benar tetap diterima** di semua test bernilai:
  - bentuk setara bersarang;
  - `len(...) < 4` / `< 8`;
  - `len` diperiksa sebelum `isdigit`;
  - perbandingan berantai `0 < len(...) <= 3` / `1 <= len(nilai_teks) <= 3`.

  Yang diuji adalah perilaku, bukan struktur kode (D-33 CR-2).
- **Contoh negatif lain** tetap gagal di test yang sama seperti sebelumnya. Contoh "tanpa isdigit" dan "operand ditukar" proyek tetap tepat c09 (`FAIL_ERROR`).
- **Test tidak dinilai** 5000 digit (dan nol di depan 5000) dipertahankan. Model tanpa batas panjang tetap `ValueError` di sana.

### 20.3 Versi (TPL-17)

| Berkas | Versi |
|---|---|
| Lab act-03 (`checks.yaml`, `spec.md`) | `2.0` → `3.0` (test bernilai dan contoh negatif berubah) |
| Proyek (`spec.md`, `rubric.yaml`) | `2.0` → `3.0` (test bernilai, contoh negatif, contoh evaluasi berubah) |
| review | `1.1` → `1.2` |

Kunci, poin, posisi kunci, dan `item_id` tidak berubah. W10 dan kontrak
KA-10.2 tidak diubah (§19.6 tetap berlaku).
