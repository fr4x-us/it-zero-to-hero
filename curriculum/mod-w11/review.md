---
module_id: mod-w11
content_version: "1.0"
template: TPL-19, TPL-20
review_type: "Review dokumentasi oleh penyusun (Claude), 2026-12-06, CB-3.3 (Issue #68). Belum direview independen; belum diterima owner"
---

# W11 — Review Kualitas, Kesetaraan Varian, dan Bukti

## 1. Status (dibedakan tegas)

| Status | Nilai |
|---|---|
| Dokumentasi diproduksi | **YA** (CB-3.3) |
| Review mandiri penyusun | **YA** (dokumen ini) |
| Review independen (ChatGPT) | **BELUM** |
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
| Spesifikasi lab | **6** (3 aktivitas × 2 varian), `lab_kind: python`; 11 test per varian (3 + 5 + 3); 3/4/5 contoh negatif per varian |
| Mini-project | 1 (`spec.md` + `rubric.yaml`, `project_kind: python`, 10 test I/O, 9 contoh negatif, 1 contoh bentuk setara, 15 contoh evaluasi) |
| Remedial / review | 1 (6 bagian) / 1 |
| Data cakupan QC-13 | 18 konsep wajib, 6 entri register kesetaraan, di `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` (pemilik Claude, I54:K-5); data W9 dan W10 tidak diubah |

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
proyek 10 × 300 = 3000 (≤ 3000, KA-02.5). Solusi acuan proyek berjalan di
bawah 100 ms per test di CPython desktop termasuk memulai interpreter
(diukur generator); itu catatan perencanaan, bukan pengukuran Android.

Posisi kunci (TF-1/TF-4 tunggal, CE-S1, koreksi CE-S5)
`{a: 8, b: 7, c: 8, d: 7}`. Kunci CE-S2 berbeda antarvarian
(s05 `[a,b,d]`/`[c,d,e]`; s06 `[b,c,e]`/`[a,d,e]`); kunci K4 proyek
`c, a, d, b, c`.

## 5. Verifikasi (CPython desktop, I54:K-4)

Generator penyusun (`gen_w11.py` dan modulnya, di luar repo) membangkitkan
YAML penilaian dan menjalankan **1591 asersi**. Generatornya deterministik:
dua kali dijalankan, berkasnya identik. Setiap kunci **dan setiap pengecoh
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
| Solusi acuan lab (6 varian, 22 test) dan proyek (10 test) → `expected_stdout`; ekspresi/opsi teori s01, s04, s06, s08; program teori lain identik antarversi | 72 | 288/288 |
| Contoh negatif (lab 24, proyek 9) gagal ≥ 1 test | 33 | 132/132 |
| Semua blok `python` pelajaran (keluaran tertulis; `SENGAJA-SALAH`: jenis + baris), klaim tabel, latihan, pembahasan, kesetaraan logika di pelajaran, `IndentationError` subkelas `SyntaxError` | 137 | 548/548 |
| Contoh remedial, contoh spec lab/proyek, F2/F3, program bernilai teori/concept | 63 | 252/252 |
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
| E05 | Urutan kategori dari ambang terkecil | 35 | 20 | 10 | 10 | 75 |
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
| 1 (terlihat) | 82/90 → B, LULUS |
| 2 | 74/95 → C (batas lulus 74/75 dari bawah), nama berspasi |
| 3 | 75/80 → B, LULUS (kedua batas tepat) |
| 4 | 85/79 → A, kehadiran kurang |
| 5 | 84/100 → B (satu di bawah A) |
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
| s19 | validasi sebelum konversi (D3) | tanda minus ↔ titik desimal; pengecoh: lolos isdigit lalu ditolak rentang, spasi tepi, digit valid |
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
| `isdigit()` True → `int()` berhasil | Hanya untuk ASCII (`"²"`); domain semua spec ASCII | les-04 §3; spec |
| Prioritas = urutan pengelompokan | Urutan perhitungan tetap dari kiri; operand kanan `and`/`or` dapat dilewati | les-02 §3, §5 |
| IndentationError | Subkelas `SyntaxError`; nama jenis ini tidak dinilai (KA-08.2) | les-03 §3 |

## 8. Tumpang-tindih dan visibilitas (QC-06, QC-11)

Pemindai penyusun membandingkan baris dan span kode pelajaran + remedial
dengan **semua** YAML bernilai. Hasil akhir: **11 hit**, semuanya pola umum
yang wajib diajarkan (`isdigit()`, `split(";")`, `len(bagian) == 2`,
`bagian[1]`, `teks = input().strip()`, `if teks.isdigit():`,
`kode = input().strip().upper()`, rumus De Morgan `not (p or q)` /
`not (p and q)`). Tinjauan semantik manual menemukan dan memperbaiki:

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
| Teori s08, s19 | setiap opsi dijalankan; hanya kunci tanpa error / hanya kunci mencetak target | jenis error pengecoh sesuai rasional |
| Teori s11 (TF-5) | keluaran + kondisi ketiga tidak dihitung (`1 // 0`) + kontrol | — |
| Teori s18 | setiap opsi dibandingkan dengan kode bersarang di 12 kombinasi | idem |
| Concept s01–s06 | setiap ekspresi/program/pernyataan dijalankan; pengelompokan setara (50 kombinasi) dan salah (berbeda di ≥ 1) | R5 s01 = model batas dijalankan |
| Lab | solusi acuan = `expected_stdout`; contoh negatif gagal ≥ 1 test, dengan kode hasil yang diharapkan (mis. tanpa `len` → c03 `FAIL_ERROR`) | — |
| Proyek | 10 test; 9 contoh negatif; bentuk setara lulus semua; F2/F3 dan model salahnya dijalankan | — |

## 10. QC-01–QC-13

| QC | Hasil penyusun | Bukti |
|---|---|---|
| QC-01 kebenaran teknis | Ya | §5; semua klaim dijalankan di 4 versi |
| QC-02 ramah pemula | Ya | Contoh berjenjang; diagram dengan deskripsi teks; miskonsepsi per pelajaran |
| QC-03 LO terukur | Ya | §3; 6 LO ↔ 6 kompetensi ↔ butir |
| QC-04 kesetaraan varian | Ya | §6; register matriks 6/6 |
| QC-05 model vs kenyataan | Ya | §7 |
| QC-06 tumpang-tindih | Ya | §8; 11 hit generik, 6 perbaikan |
| QC-07 kunci dan aturan kredit | Ya | Kunci eksplisit; CE-S2/S3/S4/S5 `credit_rule`; TF-2 TP-B |
| QC-08 aritmetika | Ya | §4; validator dan generator |
| QC-09 fixture deterministik | Ya | Tanpa keacakan/waktu/berkas; stdin ASCII; generator deterministik |
| QC-10 rubrik objektif | Ya | §5.1; MR-A; K1–K3 aturan mesin; K4 pilihan tunggal |
| QC-11 visibilitas | Ya | §8; D-36 HF-A |
| QC-12 durasi | Ya | §4; HA-A 480; ujian 33 menit |
| QC-13 cakupan kompetensi | Ya (anotasi penulis) | Matriks: 18/18 PASS, 0 OPEN, 0 GAP; kesetaraan 6/0. Anotasi `kuat`/`lemah` adalah penilaian penyusun, bukan review independen |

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
| F-60–F-70 | Akurasi pelajaran, remedial, konsistensi | Berlaku | Semua contoh dijalankan di 4 versi | 548 + 252 pemeriksaan lulus |
| F-71–F-72 | Dependensi validitas, koleksi rusak | Berlaku | Isian kosong → hanya pemeriksaan terkait 0; formulir kosong (MR-6) | E13, E14 |

## 14. Batas penilaian objektif dan bukti reviewer

Penilaian otomatis membuktikan keluaran program pada fixture tertulis dan
pilihan pada butir tertutup. Penilaian itu tidak membuktikan:

- bahwa pelajar menulis program dengan struktur tertentu (D-33 CR-2: hanya
  keluaran yang dinilai), sehingga bukti semantik lab/proyek untuk konsep
  struktural dicatat `lemah` (§15);
- perilaku di runtime Android (O-04, LB-2 NOT VERIFIED);
- durasi pada pelajar nyata.

Reviewer dapat mengulang semua bukti dengan `check_w09_w16.py --require 11`,
`run_all.py --official`, dan membaca `rubric.yaml` (solusi acuan, contoh
negatif, bentuk setara, contoh evaluasi).

## 15. Data cakupan dan anotasi semantik (QC-13)

Data W11 di matriks: 18 konsep wajib (s01 4, s02 3, s03 2, s04 3, s05 3,
s06 3), semuanya PASS (a) lewat slot concept AB `kuat`, ditambah lokasi
lain. Aturan anotasi (pelajaran W09-F04): lokasi lab/proyek hanya `kuat`
bila keluaran benar pada test itu **menuntut** konsep tersebut, apa pun
bentuk programnya. Contoh negatif membuktikan kegagalan tepat di test itu.

| Lokasi `kuat` lab/proyek | Alasan |
|---|---|
| act-01.c02, act-02.c02, proyek K1.c03 (batas `<`/`>=`) | Nilai tepat di ambang; bentuk program apa pun harus memakai operator batas yang benar |
| act-03.c02, proyek K1.c09 (`isdigit` sebelum `int`) | Teks memuat huruf; tanpa pemeriksaan program berhenti dengan `ValueError`; satu-satunya pemeriksaan digit yang diajarkan adalah `isdigit()` |
| proyek K1.c11 (F2, perbandingan sebelum `not`) | Model `(not 74) >= 75` memberi jawaban lain |

| Lokasi `lemah` | Alasan |
|---|---|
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
| TPL-17 | Semua butir `1.0`; perubahan selama produksi (§18) terjadi sebelum PR dibuka untuk review |

## 17. Bukti pemasok capstone (KA-10.8, KA-08.4, KA-10.5)

Topik W11 yang dibutuhkan W16 dinilai di **kedua** varian (teori/concept AB)
**dan** dipakai produktif di lab/proyek. Kolom "Kuat" hanya memuat lokasi
yang menilai konsep secara semantik.

| Topik | Bukti kuat (semua jalur) | Produktif (lab/proyek) |
|---|---|---|
| Kondisi `if`/`elif`/`else` | concept s03, s04 AB; teori s10, s11, s12, s13, s14, s15 AB | lab act-01, act-02 (lemah untuk struktur); proyek K1 |
| `and`/`or`/`not` dan prioritas | concept s02 AB; teori s05, s06, s07, s09, s16 AB | lab act-02 (`and not`); proyek K1 status, K1.c11 (kuat) |
| Hubung-singkat sebagai pengaman | concept s06 AB; teori s08 AB | lab act-03, proyek K1.c09 (lemah: bersarang setara) |
| Validasi sebelum konversi (KA-08.4) | concept s06 AB; teori s19 AB | lab act-03.c02, proyek K1.c09 (kuat) |
| `if k in d` (KA-10.5) | concept s06 AB; teori s20 AB | lab act-03 (lemah) |
| Perbandingan batas | concept s01 AB; teori s10, s13, s16 AB | lab act-01.c02, act-02.c02, proyek K1.c03 (kuat) |

Pola capstone yang **diajarkan dan dinilai** di W11 (tanpa konstruksi
W12): `split` → `len(...) == n` → `isdigit()` sebelum `int()` → `> 0` →
`if k in d` (tambah atau nilai awal). Perulangan dan fungsi yang
melengkapi `parse_line`, `validasi`, dan `total_per_modul` tetap tugas W12.

## 18. Temuan audit penyusun selama produksi (sebelum review)

| Temuan | Tindakan |
|---|---|
| Teori s06: vA menilai `and` vs `or`, vB menilai `not` vs `and` (tidak setara; pola W09-F02) | Ditulis ulang: kedua varian memakai `not`, `and`, `or` (`not True and False or True` / `False and not True or True`). Nilai dipilih lewat pencarian menyeluruh agar dua model miskonsepsi (`or` sebelum `and`; `not` mengenai seluruh sisa) memberi pengecoh yang sama |
| Concept s02: item menulis kurung bersarang, mis. `(not (x > 5))` memuat `(x > 5)`, sehingga urutan dapat ditebak dari struktur (bukti semantik lemah) | Item ditulis per kelas operator tanpa kurung; vB meminta arah sebaliknya (paling lemah → paling kuat) |
| Concept s01: batas `>=`/`>` (inti brief D-33, uji 74/75) belum menjadi konsep wajib | Konsep wajib pertama diganti "`<=`/`>=` mencakup nilai sama, `<`/`>` tidak"; R5 kedua varian = model miskonsepsi batas yang dijalankan. Konsep "hasil perbandingan bool" tetap dinilai teori s01/s02 |
| Remedial R-ELIF soal 3 ambigu ("kondisi pertama ditulis …") | Soal menyatakan urutan dua cabang ditukar; jawaban diverifikasi (cabang 20% tidak tercapai, dibuktikan dengan `1 // 0`) |
| Test act-02 dengan keluaran kembar dan `case_description` yang memuat kata stdin (`tidak`, `aktif`, `mati`) | Fixture diganti agar setiap test berbeda keluarannya; deskripsi ditulis ulang (validator D-36 lulus) |
| Enam tumpang-tindih materi–butir (§8) | Diperbaiki |
