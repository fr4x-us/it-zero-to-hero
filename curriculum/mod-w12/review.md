---
module_id: mod-w12
content_version: "6.0"   # 6.0 revisi putaran 5 (W12-N14, N10-R), §25. 5.0 revisi putaran 4 (W12-N10–N13 dan audit mandiri), §24. TPL-17 mayor: 2.0 revisi putaran 1 (W12-F01–F05, R01–R04, audit), §20; 3.0 revisi putaran 2 (W12-N01–N05), §21; 4.0 revisi putaran 3 (W12-N06–N09, L-5), §23
template: TPL-19, TPL-20
review_type: "Review dokumentasi oleh penyusun (Claude), 2026-12-07, CB-3.4 (Issue #74); revisi atas review independen ChatGPT putaran 1 (HEAD 9e506c3, NO-GO), §20, putaran 2 (HEAD d451957, NO-GO), §21, putaran 3 (HEAD cb40e2a, NO-GO), §23, putaran 4 (HEAD 6d9a2d9, NO-GO; audit teknis independen Codex RV-01, Issue #76), §24, dan putaran 5 (HEAD 23ef701, NO-GO, revisi terfokus), §25. Belum diterima owner"
---

# W12 — Review Kualitas, Kesetaraan Varian, dan Bukti

## 1. Status (dibedakan tegas)

| Status | Nilai |
|---|---|
| Dokumentasi diproduksi | **YA** (CB-3.4) |
| Review mandiri penyusun | **YA** (dokumen ini) |
| Review independen (ChatGPT) | **Putaran 1 (HEAD `9e506c3`): NO-GO**; koreksi W12-F01–F05 dan W12-R01–R04 dikerjakan dalam satu batch (§20). Register F06–F08 tidak dapat dipulihkan dan **tidak** diklaim selesai (NOT VERIFIED). **Putaran 2 (HEAD `d451957`): NO-GO**; koreksi W12-N01–N05 dan addendum H01–H04 (§21, §22). **Putaran 3 (HEAD `cb40e2a`): NO-GO**; koreksi W12-N06–N09 dan L-5 (opsi A owner: fixture proyek tambahan) (§23). **Putaran 4 (HEAD `6d9a2d9`): NO-GO**; audit teknis independen Codex (RV-01, Issue #76) memverifikasi N06–N09 dan L-5 CLOSED; koreksi W12-N10–N13 (§24). **Putaran 5 (HEAD `23ef701`): NO-GO, revisi terfokus**; audit Codex memverifikasi N06–N09, L-5, dan N11–N13 CLOSED serta N10 PASS di mode resmi; koreksi N14 dan N10-R (§25). Putaran berikutnya **BELUM** |
| Diterima owner | **BELUM** (penerimaan dicatat tugas INT jangkar, MULTI_AGENT_PROTOCOL MA-P8) |
| Runtime Python aplikasi (O-04, LB-2) | **NOT VERIFIED**. Kunci, fixture, dan contoh hanya diverifikasi di **CPython desktop** 3.10.20, 3.11.18, 3.12.3, 3.13.18 (I54:K-4), bukan runtime Android |
| Durasi diuji dengan pelajar | **TIDAK** |

Acuan struktur: W9–W11 (diterima owner; W11 lewat PR #69, koreksi FIX-01
lewat PR #73), kontrak antarmodul KA-01–KA-10
([CURRICULUM_INTERMODULE_CONTRACT.md](../../docs/CURRICULUM_INTERMODULE_CONTRACT.md)),
dan temuan review W09–W11 (§16). Isi W12 tidak menyalin isi modul lain.
Kontrak global KA-10.2, blueprint, validator, dan berkas bersama tidak
diubah; tidak ditemukan konflik dengan kebijakan LOCKED.

## 2. Inventaris (dihitung dari berkas)

| Bagian | Jumlah |
|---|---|
| Pelajaran / set latihan | 4 / 4 (40 + 40 + 35 + 35 = 150 menit) |
| Soal teori | **40** (20 slot × 2) |
| Soal concept | **12** (6 slot × 2) |
| Spesifikasi lab | **6** (3 aktivitas × 2 varian). act-01 dan act-02 `python_io` (KA-02; 3 dan 5 test); act-03 `python_call` (KA-03; 3 test fungsi). 11 test bernilai per varian; 3/4/10 contoh negatif per varian; act-03: 5 test panjang **tidak dinilai** per varian |
| Mini-project | 1 (`spec.md` + `rubric.yaml`, `project_kind: python`, 3 fungsi, 14 test fungsi bernilai = 50 poin (7 `nilai_valid` × 2, 3 `rekap_nilai` × 6, 2 regresi `hitung_remedial` × 5, 2 `hitung_remedial` lain × 4; putaran 3, §23), versi rusak `buggy_program_given`, 21 contoh negatif, 1 bentuk setara, 16 contoh evaluasi, 4 test `hitung_remedial` **tidak dinilai**) |
| Remedial / review | 1 (6 bagian) / 1 |
| Data cakupan QC-13 | 18 konsep wajib, 6 entri register kesetaraan, di `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` (pemilik Claude, I54:K-5); data W9–W11 tidak diubah |
| Paket verifikasi penyusun | `verification/` (generator `w12gen/`, 16 skrip `xver/`, `run_all_w12.py`, README) |

## 3. Tujuan belajar (6 LO ↔ 6 kompetensi ↔ 6 slot concept)

| LO | Kompetensi | Pelajaran | Teori | Lab | Proyek | Concept |
|---|---|---|---|---|---|---|
| LO1 while | `comp-w12-while-01` | les-01 | s01–s04 | act-01 | K1.c12 (F3) | s01 |
| LO2 for/range | `comp-w12-for-01` | les-02 | s05–s08 | act-02, act-03 | K1.c06–c10 | s02 |
| LO3 akumulasi | `comp-w12-accum-01` | les-01, les-02 | s09–s12 | act-01, act-02 | K1.c06–c08, K4.q3 | s03 |
| LO4 fungsi | `comp-w12-func-01` | les-03 | s13–s15 | act-03 | K1.c01–c10, K4.q2 | s04 |
| LO5 fungsi atas koleksi | `comp-w12-collection-01` | les-03 | s16–s18 | act-03 | K1.c01–c08, K4.q1 | s05 |
| LO6 debugging | `comp-w12-debug-01` | les-04 | s19, s20 | act-03 | K1.c09–c11, K4.q4, K4.q5 | s06 |

Cakupan subset KA-01 W12: `while`; `for` atas list, teks, dan `range()`
(1, 2, dan 3 argumen); `+=` dan `-=`; `def` tingkat modul dengan parameter
posisi, pemanggilan, dan `return`; debugging dengan penelusuran balik,
`print`, dan kasus uji. Semua diajarkan dan dinilai. Validator AST
memastikan setiap solusi acuan, blok `code`, dan blok pelajaran memakai
subset W9–W12: tanpa `break`/`continue`/`pass`, fungsi bersarang,
parameter bawaan/kata kunci, `lambda`, comprehension, tuple/unpacking,
`a if c else b`, `is`, literal `None`, `sum`/`max`/`min`/`sorted`/
`round`/`enumerate`/`zip`, `import`, atau `try`. `None` hanya muncul
sebagai **keluaran** fungsi tanpa `return` (teori s14, les-03), tidak
sebagai literal.

## 4. Skor yang dapat dicapai, durasi, dan XP

| Komponen | Maks. dinyatakan | Dapat dicapai | Bukti |
|---|---|---|---|
| Teori | 56 | **56** | Kunci setiap slot ada di opsi / `accepted_answers` / `accepted_sequences` (validator); D1 8 × 2 + D2 8 × 3 + D3 4 × 4 |
| Lab | 100 | **100** | 30 + 40 + 30; solusi acuan setiap varian lulus semua test (CPython 3.10–3.13) |
| Proyek | 100 | **100** | Contoh E01 dihitung evaluator = 60 + 20 + 10 + 10 |
| Concept | 20 | **20** | 4 + 3 + 4 + 3 + 3 + 3; CE-S2 maks = jumlah kunci; CE-S3 maks = n − 1; CE-S4 k = 4; CE-S5 P = 4 |

Durasi teori (rumus A.4, dihitung dari blueprint W12): format TF-1 10 ·
TF-2 3 · TF-3 3 · TF-4 3 · TF-5 1; kesulitan D1 8 · D2 8 · D3 4 (TP-B
40/40/20). S = 1680 detik → S_buffer = 1848 → standar ⌈1848/60⌉ + 2 =
**33 menit**; review 12; TA-B 50 (di luar 480). HA-A fase 3 (D-32):
M 150 · U 45 · L 150 · P 90 · C 30 · R 15 = 480; lab 3 × 50 menit.
XP = 305. Σ `t_ms` per varian lab: 1800 / 3000 / 1800; proyek
10 × 300 = 3000 (≤ 3000, KA-02.5). Waktu jalan acuan proyek di CPython
desktop hanya dicetak generator sebagai informasi (sekitar 20 ms per test
pada run penyusun, termasuk memulai interpreter), bukan pengukuran Android.

Posisi kunci (TF-1/TF-4 tunggal, CE-S1, koreksi CE-S5)
`{a: 8, b: 7, c: 8, d: 7}` (selisih maks − min = 1). Kunci CE-S2 berbeda
antarvarian (s02 `[a,c,e]`/`[b,c,d]`; s05 `[a,c,e]`/`[a,d,e]`); kunci K4
proyek `b, d, a, c, b`.

## 5. Verifikasi (CPython desktop, I54:K-4)

Generator penyusun (`verification/w12gen/gen_w12.py`) membangkitkan YAML
penilaian dan spec lab, lalu menjalankan **716 asersi** (539 produksi, 589 setelah §20, 623 setelah N01–N05, 630 setelah H01–H04, 655 setelah putaran 3, 711 setelah putaran 4, 716 setelah putaran 5). Mode bawaan
`--check` membangkitkan ulang ke salinan sementara dan membandingkan 34
berkas per byte dengan repository: **34/34 identik** (hasil pengujian
aktual). Setiap kunci **dan setiap pengecoh bernilai** diturunkan dengan
menjalankan kode atau model miskonsepsi yang eksplisit, misalnya:

- pengecoh nilai akhir `while` = model "berhenti sebelum melewati batas";
- pengecoh `range` = model batas akhir ikut;
- pengecoh fungsi = model "`print` sama dengan `return`", argumen tertukar,
  operasi pemanggil masuk ke argumen;
- pengecoh akumulasi = nilai awal di dalam/di luar perulangan, `=+`.

Verifikasi **lintas versi** di CPython 3.10.20, 3.11.18, 3.12.3, 3.13.18
(semua hasil pengujian aktual, `run_all_w12.py`: `HASIL: PASS`):

| Pemeriksaan | Kasus per versi | Hasil teramati (4 versi) |
|---|---|---|
| Solusi acuan lab (6 varian, 22 test) dan proyek (14 test), bentuk setara proyek, test tidak dinilai proyek, program teori/concept identik antarversi, TF-3 ∈ `accepted_answers`, F2/F3, serta contoh negatif (lab 34, proyek 21) yang masing-masing gagal ≥ 1 test (`xver_graded.py`) | 163 | 652/652; negatif 220/220 |
| Semua blok `python` pelajaran, klaim tabel, latihan, pembahasan, 4 tabel/teks penelusuran, banyak bilangan `range`, lima keadaan berhenti `while` dan `for` yang diakhiri `return` (`xver_lessons.py`) | 91 | 364/364 |
| Remedial, contoh spec lab/proyek, contoh terlihat spec proyek = rubric, versi rusak di spec = `rubric.yaml`, aturan kutip f-string (`xver_remedial_spec.py`) | 26 | 104/104 |
| Batas `int()`, model tanpa batas panjang vs fixture bernilai, alternatif benar, test panjang tidak dinilai, `nilai_valid` pada teks ekstrem (`xver_length.py`) | 199 | 796/796 |
| Bukti klasifikasi semantik `kuat`/`lemah` (`semantic.py`, termasuk concept s06 model A–D, N11) | 95 | 380/380 |
| Model miskonsepsi tambahan, fungsi yang tidak saling bergantung, tipe nilai kembali (gagal), dan bentuk benar yang setara (lulus) (`misconceptions.py`) | 57 | 228/228 |
| Sebelum/sesudah: model yang ditutup lulus fixture lama (`9e506c3`, `d451957`, `cb40e2a`) dan gagal fixture baru; concept s06 `6d9a2d9` vs baru; redaksi K4.q1 `23ef701` vs baru (`before_after.py`) | 46 | 184/184 |
| Red-green evaluator isian F2/F3: 31 kasus ekstrem, evaluator `6d9a2d9` vs baru (N12/N13); instrumentasi `int()` untuk kunci K4.q1 (N14) (`xver_fields.py`) | 43 | 172/172 |
| Aturan kutip sama di dalam f-string | 1 | `SyntaxError` di 3.10 dan 3.11; sah di 3.12 dan 3.13 |

Status setiap skrip dilaporkan per versi (`@@STATUS`); versi yang tidak
ditemukan berstatus NOT RUN dan tidak pernah dihitung PASS (W12-R03, §20).

Semua kode bernilai dan solusi acuan memakai tanda kutip berbeda di dalam
f-string, sehingga sah di 3.10–3.13. Versi Python aplikasi belum
ditetapkan (O-04, KA-08.3).

### 5.1 Evaluator dokumentasi proyek (dihitung, bukan ditulis tangan)

| Contoh | Kasus | K1 | K2 | K3 | K4 | Total |
|---|---|---|---|---|---|---|
| E01 | Isian acuan | 60 | 20 | 10 | 10 | 100 |
| E02 | Versi rusak `hitung_remedial` tidak diperbaiki | 50 | 20 | 10 | 10 | 90 |
| E03 | Hanya `range` yang diperbaiki | 51 | 20 | 10 | 10 | 91 |
| E04 | `nilai_valid` tanpa pemeriksaan panjang | 52 | 20 | 10 | 10 | 92 |
| E05 | `rekap_nilai` dengan `return` di dalam perulangan | 42 | 20 | 10 | 10 | 82 |
| E06 | `rekap_nilai` memakai `> 75` | 48 | 20 | 10 | 10 | 88 |
| E07 | Bentuk setara (bersarang, `while`, indeks) | 60 | 20 | 10 | 10 | 100 |
| E08 | F2 = `baris 5` | 60 | 20 | 5 | 10 | 95 |
| E09 | F2 = `4` (baris `while`) | 55 | 20 | 10 | 10 | 95 |
| E10 | F3 = `"81 4"` (bertanda kutip) | 60 | 20 | 5 | 10 | 95 |
| E11 | F3 = `27 3` | 55 | 20 | 10 | 10 | 95 |
| E12 | `print` di tingkat modul (test fungsi tetap lulus) | 60 | 20 | 10 | 10 | 100 |
| E13 | Program kosong, isian lain benar | 10 | 14 | 10 | 10 | 44 |
| E14 | Semua isian kosong | 0 | 0 | 0 | 0 | 0 |
| E15 | K4 dua jawaban salah | 60 | 20 | 10 | 6 | 96 |
| E16 | F2 tidak terbaca (`lima`) | 55 | 13 | 5 | 10 | 83 |

Setiap baris dihitung evaluator generator dan dibandingkan dengan harapan
yang ditulis tangan lebih dulu (keduanya sama; satu harapan tangan, E05,
dikoreksi 45 → 40 saat produksi karena `rekap_nilai([])` dengan `return`
di dalam perulangan mengembalikan `None` dan juga gagal test daftar kosong,
sekarang c07). Setelah revisi §20 semua total E01–E16 tetap sama; setelah N02 (§21.3) hanya E05 berubah 80 → 85 karena `rekap_nilai` kini memiliki tiga test, bukan empat. Setelah putaran 3 (§23.4) poin per test berubah (2/6/5/4), sehingga E03 95 → 91, E04 90 → 92, E05 85 → 82, dan E06 90 → 88; E02 tetap 90 dan E01, E07–E16 tetap. Kredit
independen (MR-2): F2/F3 dinilai terhadap kunci konstanta, bukan terhadap
keluaran program pelajar.

### 5.2 Test proyek dan nilai batas (D-33 A.3)

Domain: nilai berupa teks yang **tidak dijamin**; sah bila setelah
`strip()` berisi 1–3 digit ASCII dan bernilai 0–100. Nilai `hitung_remedial`
adalah list bilangan bulat yang **dijamin** domain (tanpa validasi).

| Test | Yang diuji |
|---|---|
| c01 (terlihat) | `nilai_valid(" 100 ")` → `True`: spasi tepi **dan** batas atas inklusif (N02) |
| c02 | `nilai_valid("000")` → `True`: nol di depan yang sah (3 karakter, R01) **dan** batas bawah inklusif 0 (N02) |
| c03 | `nilai_valid("0085")` → `False`: nol di depan melebihi panjang domain; membedakan solusi tanpa batas panjang |
| c04 | `nilai_valid("101")` → `False`: satu di atas batas atas |
| c05 (terlihat) | `nilai_valid("+5")` → `False`: non-digit yang dapat diubah `int()`; menangkap tanpa `isdigit()` dan model "tanda plus diterima" langsung |
| c06 (terlihat) | rekap `["80", " 75 ", "74", "8O"]`: batas lulus 75/74, spasi, huruf O |
| c07 | daftar kosong → semua 0 |
| c08 | `["60", "100", "075", "0", "101", "", "-5", "0085", "+5", "90"]`: lima sah (0 dan 100 inklusif, `075` tepat pada batas lulus, tertinggi 100 tidak di awal maupun akhir) dan lima tidak sah (di atas 100, kosong, minus, plus, terlalu panjang) |
| c09 | `([40, 95, 78, 70, 99], 100)` → 5: regresi bug "elemen pertama dilewati" saja; batas atas domain 100; elemen terakhir di bawah batas |
| c10 | `([90, 60, 61, 59], 60)` → 1: regresi bug `<=` saja (nilai tepat 60); elemen terakhir di bawah batas |
| c13 (putaran 3, N06) | `nilai_valid("-5")` → `False`: tanda minus ditolak langsung di `nilai_valid` |
| c14 (putaran 3, N07) | `nilai_valid("085")` → `True`: nol di depan sah pada nilai bukan nol, panjang tepat 3 |
| c15 (putaran 3, N08) | `hitung_remedial([], 75)` → 0: daftar kosong, nilai kembali `int` |
| c16 (putaran 3, N08) | `hitung_remedial([0, 80, 50], 0)` → 0: batas bawah domain 0, nilai tepat sama dengan batas di posisi pertama |

ID c11 dan c12 tetap F2 dan F3; test fungsi baru memakai ID c13–c16 agar
rujukan lama tidak bergeser (`test_index` tetap 1–14 berurutan, KA-02.5).
Nilai 75 **tidak** diuji langsung di `nilai_valid`; batas lulus 75/74 diuji
lewat `rekap_nilai` (c06, c08). Spec proyek kini menyatakannya demikian (N09).

Setiap fungsi kini dinilai sendiri: setiap model `nilai_valid` yang salah
gagal pada test `nilai_valid` langsung, walaupun `rekap_nilai` memvalidasi
dengan caranya sendiri (`misconceptions.py`, 11 model × 2 arah).

Test tidak dinilai `hitung_remedial` (rubric `nongraded_function_tests`):
contoh rekan guru `([80, 60, 70], 75)` → 2 (versi rusak juga 2),
`([0, 100, 50], 0)` → 0, `([0, 100, 100], 100)` → 1 (versi rusak 2),
`([100, 0], 1)` → 1. Spasi di tengah (`"1 0"`) dan teks 5000 digit diuji di
`xver_length.py`; teks 5000 digit ditolak tanpa error oleh acuan,
sedangkan model tanpa batas panjang menimbulkan `ValueError`.

## 6. Matriks kesetaraan varian (QC-04)

| Slot | vA | vB | Kesetaraan |
|---|---|---|---|
| Teori s01–s04 | `n += 3` sampai ≥ 10; "10 5"; 0 putaran; urutan pemeriksaan 2, 5, 8 | `n -= 4` sampai ≤ 5; "3 2"; 0 putaran; 9, 5, 1 | Arah perubahan dibalik; struktur dan model pengecoh sama |
| Teori s05–s08 | `range(3, 8)`; TF-2 `range`; hitung "a" di banana; segitiga `range(1, 4)` | `range(10, 15)`; idem; "s" di mississippi; `range(2, 5)` | Data berbeda, langkah penelusuran sama banyak |
| Teori s09–s12 | `+=`/`-=` → 6; 165; reset → 5; nilai awal 0 untuk suhu negatif | → 13; 27000; reset → 2; nilai awal 0 untuk terkecil jarak positif | Model pengecoh identik jenisnya; penjelasan s12 kedua varian menyatakan prasyarat list tidak kosong (F02) |
| Teori s13–s15 | `dobel(4) + 1`; tanpa `return`; `luas` | `kurangi(10, 3) * 2`; idem; `selisih` | s13 vA satu parameter (konsep posisi hanya dicatat untuk vB di matriks) |
| Teori s16–s18 | hitung per kunci; `posisi`; `lulus` | idem; `cari_huruf`; `panjang` | s16 vA: urutan kemunculan = urutan abjad (model abjad tidak dibedakan; dicatat di matriks) |
| Teori s19–s20 | `IndexError` baris 4; kasus uji `jumlah_positif` | idem; `hitung_huruf` | Bug kurang satu di awal (vA) dan di akhir (vB) |
| Lab act-01–03 | target tabungan; jadwal latihan; `rekap_menit` (≤ 3 digit; c02 memuat `045` sah, `0045` tidak sah, catatan tiga bagian) | daya baterai; stok harian; `rekap_belanja` (≤ 7 digit; c02 memuat `0012000` sah, `00012000` tidak sah, catatan tiga bagian) | Test dan contoh negatif identik jenisnya (10 per varian); kedua varian c02 menangkap model yang sama |
| Concept s01–s06 | register 6/6 PASS di matriks; s05 kedua varian memakai model abjad yang sama (F03) | — | `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` §3 |

## 7. Model sederhana vs kenyataan (QC-05)

| Model W12 | Kenyataan | Tempat disebut |
|---|---|---|
| `for` mengubah variabel perulangan "otomatis" | Variabel perulangan diberi elemen berikutnya di awal setiap putaran; mengubahnya di badan tidak mengubah putaran berikutnya | les-02 §1, §9 |
| Fungsi tanpa `return` "tidak mengembalikan apa-apa" | Mengembalikan `None`; literal `None` tidak diajarkan (KA-01), hanya terlihat sebagai keluaran | les-03 §3 |
| Variabel di dalam fungsi tidak terlihat di luar | Variabel lokal; aturan cakupan lengkap (global, closure) tidak dibahas | les-03 §5 |
| Penelusuran balik dibaca jenis + baris | Penelusuran balik lengkap memuat semua pemanggilan; hanya jenis dan baris terakhir yang dinilai (KA-08.2) | les-04 §2 |
| `isdigit()` True → `int()` berhasil | Tidak dijamin: di luar ASCII dan untuk teks lebih dari 4300 digit (`ValueError`, nol di depan ikut dihitung). Domain ASCII dan setiap nilai tidak dijamin diperiksa panjangnya sebelum `int()` (W11-F05, FIX-01) | les-03; spec lab act-03; spec proyek |
| Perulangan tak berhenti "hang" | Di aplikasi dihentikan batas waktu (`FAIL_TIMEOUT`); di komputer dihentikan Ctrl+C | les-01 §5 |
| `while` berhenti hanya bila badan mengubah variabel kondisi | Berlaku untuk perulangan yang berhenti lewat kondisinya; `return` di dalam fungsi dan error juga mengakhiri perulangan (F01) | les-01 §5, les-03 §4, remedial R-WHILE |
| Banyak bilangan `range(awal, akhir)` = `akhir - awal` | Hanya bila `awal < akhir` (langkah 1); bila `awal >= akhir` tidak ada bilangan; `range(n)` kosong bila n ≤ 0 (F05) | les-02 §2 |
| Elemen pertama selalu aman sebagai nilai awal terbesar/terkecil | Mensyaratkan list tidak kosong (F02) | les-02 §6, teori s12, remedial R-AKUM |

## 8. Tumpang-tindih dan visibilitas (QC-06, QC-11)

Pemindai penyusun (`verification/xver/qc06_overlap.py`) membandingkan kode
pelajaran + remedial dengan **semua** YAML bernilai di dua tingkat:

1. **Jendela 3 baris** kode berurutan yang sama persis → GAGAL kecuali
   diterima. Hasil akhir: **0** jendela sama (162 jendela materi, 406
   jendela bernilai setelah revisi §20); daftar jendela yang diterima kosong.
2. **Baris tunggal** yang sama → INFO (39 baris). Semuanya pola idiomatis
   yang wajib diajarkan (`total = 0`, `total += n`, `for x in data:`,
   `hasil = []`, `jumlah += 1`, `print(hasil)`, `range(len(x))`, dan
   sejenisnya). Tinjauan manual penyusun: tidak satu pun membuka kunci
   butir karena data, nama, atau struktur programnya berbeda. Ini klaim
   penyusun, bukan hasil otomatis.

Tinjauan semantik manual (sebelum dan sesudah pemindai) menemukan dan
memperbaiki:

| Temuan | Tindakan |
|---|---|
| Contoh `while` tak berhenti les-01 (`n = 0`, `while n < 3:`, `print(n)`, dan `n -= 1`) sama dengan baris kiri L2/L4 concept s01 vA | Diganti `k = 10`, `while k > 0:`, `k += 1` |
| Contoh bersarang les-02 §7 (segitiga `range(1, 5)`) hampir sama dengan teori s08; latihan 3 memberi pola jawaban s08 vB | Diganti tabel `i`, `j` (2 × 3 baris); latihan 3 disesuaikan |
| Tabel miskonsepsi les-02 memakai `range(3, 8)` → 3 sampai 7 (= kunci teori s05 vA) | Diganti `range(1, 10)` |
| Contoh "hari" `range(1, 4)` les-02 §2 sama dengan perulangan luar teori s08 vA | Diganti `range(1, 6)` |
| Contoh terbesar les-02 §6 dan tabelnya memakai suhu negatif (domain teori s12 vA) | Diganti selisih skor; K4.q3 proyek tidak lagi merujuk "soal suhu" |
| Latihan remedial R-AKUM (jumlah nilai ≥ 75) sama 3 baris dengan teori s10 vA | Diganti jarak ≥ 10 |
| Selama produksi: contoh les-01/les-02 yang memakai data butir teori, contoh tabungan les-01 §6 (terlalu mirip lab act-01), rekap nilai les-02 §8 (terlalu mirip proyek), `hitung_huruf` di latihan les-03 (= teori s20 vB) | Diganti (pertumbuhan bakteri, rekap waktu lari, `jumlah_karakter`) |
| les-04 memakai bug `range(1, len(data))` (`total_genap`), jenis bug yang sama dengan teori s20 vA | **Diterima**: kompetensi yang diajarkan adalah memilih kasus uji yang menunjukkan bug; s20 memakai fungsi dan data berbeda dan menuntut evaluasi keempat kasus |

**Visibilitas.** `spec.md` lab dibangkitkan dari `checks.yaml` dan hanya
memuat test terlihat (satu per aktivitas); test tersembunyi hanya dihitung
jumlahnya (D-36 HF-A). Proyek menampilkan c01, c04, c08. Kunci
teori/concept, solusi acuan, contoh negatif, dan contoh evaluasi hanya ada
di YAML penilai. Versi rusak `hitung_remedial` sengaja terlihat (bagian
tugas debugging) dan identik dengan `rubric.yaml` (diuji).

## 9. Matriks bukti per butir (ringkas)

| Butir | Bukti kunci | Bukti pengecoh |
|---|---|---|
| Teori penelusuran (s01–s05, s07, s09–s13, s16) | program dijalankan | model miskonsepsi dijalankan (≠ kunci) |
| Teori TF-4 (s08, s14, s17) | setiap opsi = keluaran program atau model | idem |
| Teori TF-2 (s06, s15, s18) | setiap pernyataan dievaluasi dengan menjalankan kode (`OUT`/`NOTIN`/`ERR`) | idem |
| Teori s19 | penelusuran balik: jenis + baris dari CPython | baris `for` dan jenis lain sebagai pengecoh |
| Teori s20 | hanya kasus uji kunci membedakan versi rusak dari versi benar | ketiga pengecoh memberi hasil sama di kedua versi |
| Concept s01–s06 | setiap baris kiri / pernyataan / langkah / baris CE-S5 dijalankan | R5 s01 = model do-while dijalankan |
| Lab | solusi acuan lulus; contoh negatif gagal ≥ 1 test, dan test yang harus gagal diasersikan (mis. act-03 nol depan ditolak → tepat c02); act-03: 5 test panjang tidak dinilai | — |
| Proyek | 14 test (putaran 3); 21 contoh negatif dengan test gagal yang diasersikan; bentuk setara lulus; F2/F3 dari CPython; 4 test tidak dinilai | test regresi c09/c10 masing-masing mengisolasi satu bug; konstanta 75 gagal c09, c10, c16; c15/c16 daftar kosong dan batas 0 |

## 10. QC-01–QC-13 (definisi resmi CURRICULUM_TEMPLATES_CB0 §3b)

Disusun ulang atas W12-N04: setiap baris memakai **definisi resmi** §3b,
bukan kategori buatan penyusun. Kolom "Metode" membedakan **dijalankan**
(hasil pengujian aktual, skrip disebut), **validator** (pemeriksaan
struktural `check_w09_w16.py`), dan **review statis** (penilaian
penyusun). Lolos validator struktural tidak dihitung sebagai bukti
semantik.

| QC | Definisi resmi (§3b) | Lokasi bukti | Metode | Hasil aktual | Keterbatasan | Status |
|---|---|---|---|---|---|---|
| QC-01 | Setiap maksimum yang dinyatakan dapat dicapai (contoh jawaban yang mencapai maksimum untuk setiap pemeriksaan berkredit parsial dan setiap komponen) | §4; `reachable_values` 12 varian concept; `xver/qc_static.py` (QC-01); `xver_graded.py`; contoh E01 | Dijalankan: jawaban kunci setiap varian concept dinilai ulang dengan `credit_rule` → maksimum; acuan lab lulus semua test (100); E01 = 100 dihitung evaluator generator; Σ teori 56 | 56 / 100 / 100 / 20 dapat dicapai; semua kunci concept mencapai `max_points` = nilai tertinggi `reachable_values` | Evaluator proyek adalah implementasi penyusun atas `rubric.yaml`, bukan evaluator aplikasi | PASS (aktual) |
| QC-02 | Setiap contoh skor cocok dengan aturan skor yang berlaku | §5.1 (E01–E16); `reachable_values` | Dijalankan: setiap contoh E01–E16 dihitung ulang dari aturan K1–K4 oleh generator dan dibandingkan dengan harapan tangan; nilai yang dapat dicapai concept dihitung dari enumerasi semua jawaban menurut `credit_rule` (dua implementasi terpisah: generator dan `qc_static.py`) | 16/16 contoh cocok; E05 berubah 80 → 85 karena pembagian test N02 (§21.3), lalu E03/E04/E05/E06 = 91/92/82/88 karena poin per test putaran 3 (§23.4); 12/12 `reachable_values` cocok | Idem QC-01 | PASS (aktual) |
| QC-03 | Setiap rumus konversi satuan benar ke dua arah | `xver/qc_static.py` (QC-03) | Dijalankan: pemindaian materi V-L untuk rumus konversi satuan | Tidak ada konversi satuan di W12 | — | TIDAK BERLAKU (alasan: W12 tidak mengajarkan atau menilai konversi satuan; dibuktikan pemindaian) |
| QC-04 | Varian setara menilai konsep wajib yang setara | §6; register kesetaraan matriks (6/6); `semantic.py`; concept s05 (F03) | Validator: register dan `concept_elements` setiap konsep di kedua varian. Dijalankan: model miskonsepsi yang sama memberi hasil berbeda dari kunci di kedua varian (`semantic.py`, termasuk concept s05 vA/vB dan concept s06 vA/vB: model print dan perbaikan tanpa error yang sama, strategi A–D sama hasilnya, N11). Review statis: tuntutan kognitif sebanding | Register 6/6 PASS; 380 pemeriksaan semantik lulus di 4 versi | Kesetaraan tuntutan kognitif adalah penilaian penyusun; s13 dan s16 teori hanya dihitung untuk varian yang terbukti (§15) | PASS (validator + aktual); kesetaraan kognitif: review statis |
| QC-05 | Model teknis yang disederhanakan diberi label | §7 | Review statis; klaim yang dapat dijalankan diuji `xver_lessons.py` (mis. lima keadaan berhenti `while`, banyak bilangan `range`) | 9 model sederhana dengan kenyataannya | Kelengkapan daftar adalah penilaian penyusun | PASS (review statis; klaim teknis dijalankan) |
| QC-06 | Contoh pengajaran tidak memuat jawaban lengkap tugas bernilai | §8; `xver/qc06_overlap.py` | Dijalankan: jendela 3 baris yang sama persis → FAIL; baris tunggal → INFO ditinjau manual | 0 jendela sama; 39 baris idiomatis INFO | Kemiripan semantik tanpa teks yang sama hanya ditinjau manual | PASS (aktual untuk jendela; review statis untuk INFO) |
| QC-07 | Instruksi pelajar dan metadata penilai sesuai (perbandingan spec.md vs YAML) | `xver/qc_static.py` (QC-07); generator `--check` (spec lab dibangkitkan dari `checks.yaml`); `xver_remedial_spec.py` (contoh terlihat spec proyek = test terlihat rubric; versi rusak di spec = rubric) | Dijalankan | Tanda tangan fungsi, banyak dan pembagian test (7/3/4; putaran 3), 3 terlihat, poin K1–K4, poin per test di tabel penilaian (7×2, 3×6, 2×5, 2×4 = 50; N09), klaim batas spec = fixture yang ada (75 hanya lewat `rekap_nilai`, minus, daftar kosong, batas 0; N09), domain 1–3 digit 0–100, Σ `t_ms` 2800 (200 ms per test), versi dan `t_ms` spec lab = YAML | Pemeriksaan teks spec memakai frasa tetap; redaksi lain yang setara perlu review statis | PASS (aktual) |
| QC-08 | Aturan normalisasi dan ketergantungan deterministik (contoh diterima/ditolak) | `xver/qc_static.py` (QC-08); `rubric.yaml` `field_rules`; teori TF-3 `normalization`; E08–E11, E13, E14, E16 | Dijalankan: contoh F2/F3 diterima/ditolak dihitung dari `text_readable`/`text_strict` (implementasi ulang terpisah dari generator); setiap pemeriksaan isian memiliki `depends_on` | 16 contoh diterima/ditolak sesuai (putaran 4: 4301 digit, nol panjang, tanda, spasi tengah, kutip tidak berpasangan/di tengah; N12/N13); 7/7 pemeriksaan isian punya `depends_on`; 31 kasus ekstrem dihitung evaluator di 4 versi (`xver_fields.py`) | Sebelum putaran 4, implementasi ulang ini membawa cacat N13 yang sama (§24.7) | PASS (aktual) |
| QC-09 | Semua nama field mengikuti §3a | `xver/qc_static.py` (QC-09) | Dijalankan: tidak ada nama lama (`answer_normalization`, `expected_sequence`, `needs`); `reachable_values` ada di setiap butir berkredit parsial dan sama dengan enumerasi ulang | 0 nama lama; 12/12 `reachable_values` (ditambahkan pada batch ini, temuan N04) | Test lab/proyek memakai `expected_stdout`/`expected_return` menurut kontrak KA-02/KA-03 (I54:K-2), bukan `expected` §3a; nama itu ditetapkan kontrak antarmodul dan diperiksa validator | PASS (aktual) dengan catatan |
| QC-10 | Fixture batas mencakup batas yang dapat dicapai | §5.2; `xver/qc_static.py` (QC-10); `before_after.py`; `misconceptions.py` | Dijalankan: pasangan batas ada di fixture **bernilai** (act-01 tepat di target dan 0 putaran; act-02 hari 0 dan 1; act-03 panjang L dan L+1; proyek `000`/` 100 `/`085` sah dan `101`/`0085`/`-5` tidak sah langsung di `nilai_valid`, 75/74 dan 0/100/101 di `rekap_nilai`, nilai tepat = batas, batas 100 dan batas 0, serta daftar kosong di `hitung_remedial`) | Semua pasangan ada; model yang salah di setiap batas gagal ≥ 1 test bernilai | L-5 ditutup putaran 3 (c15, c16; §23). Cakupan tidak diklaim mutlak (L-2) | PASS (aktual) |
| QC-11 | Berkas V-L mematuhi kontrak visibilitas §1a (VC-1–VC-5) | §8; `xver/qc_static.py` (QC-11); validator (D-36 HF-A: `case_description` tidak membocorkan nilai) | VC-1 dijalankan (tidak ada field V-E di berkas V-L) dan validator; VC-2 dijalankan (`display_order` ≠ urutan diterima); VC-3, VC-4 review statis; VC-5 `qc06_overlap.py` | VC-1, VC-2 PASS; validator menolak deskripsi c09 yang memuat `100` saat revisi dan diperbaiki | Test terlihat bernilai (3 per proyek, 1 per varian lab) ditampilkan di spec mengikuti D-36 HF-A, sama dengan W9–W11 yang diterima; §1a menyebut "contoh terlihat bernilai 0" | PASS (aktual + review statis) dengan catatan |
| QC-12 | Satuan desimal vs biner dinyatakan; desimal bawaan | `xver/qc_static.py` (QC-12) | Dijalankan: pemindaian satuan data | Satu-satunya satuan: "64 KB", batas keluaran platform yang dikutip dari D-10/PY:F-13 | Dokumen sumber tidak menetapkan apakah KB desimal atau biner; W12 tidak mengubah konstanta global itu sepihak | TIDAK BERLAKU untuk materi W12; konstanta platform: NOT VERIFIED |
| QC-13 | Cakupan D-39: setiap konsep wajib dijamin di setiap jalur penilaian yang sah; varian setara; bukti semantik dicatat terpisah dari bukti jalur | §15; matriks `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md`; `semantic.py` | Validator: bukti jalur (18/18). Dijalankan: model miskonsepsi untuk setiap `kuat` dan program alternatif untuk setiap `lemah`. Anotasi `kuat`/`lemah`: penilaian penulis | 18 PASS, 0 OPEN, 0 GAP; kesetaraan 6/0; 380 pemeriksaan semantik lulus | Anotasi semantik bukan review independen. Putaran 4: concept s06 penelusuran balik diturunkan ke lemah; penelusuran `print` hanya satu jalur kuat (L-11) | PASS jalur (validator); semantik: anotasi penulis didukung model yang dijalankan |

## 11. Kepatuhan kontrak antarmodul KA-01–KA-10 (diverifikasi ulang N04)

| KA | Berlaku | Bukti |
|---|---|---|
| KA-01 | Ya | Subset W9–W12 (validator AST pada solusi acuan, `code`, blok pelajaran); `SENGAJA-SALAH` hanya untuk contoh error/tak berhenti; `KA-PRATINJAU` tidak dipakai (pratinjau capstone les-04 §7 tanpa blok kode) |
| KA-02 | Ya | Lab act-01/act-02: stdin per baris, `input()` tanpa prompt, normalisasi, Σ `t_ms` ≤ 3000, `case_description` tanpa nilai, solusi acuan + ≥ 3 contoh negatif per varian; tanpa float di keluaran yang diharapkan |
| KA-03 | Ya | Lab act-03 dan proyek: kode hanya definisi fungsi bertanda tangan tetap (`function_signature`); test membandingkan nilai kembali, tipe, dan urutan kunci dict (KA-03.2); `print` di dalam fungsi diabaikan pemeriksa (E12); tanpa `input`/`print` tingkat modul di solusi acuan. Diverifikasi ulang (N04): setiap test dijalankan di proses baru (`xver_graded.py`), tipe dibuktikan dengan model yang mengembalikan `1/0`, `float`, atau teks (gagal, `misconceptions.py`), urutan kunci dict dengan model urutan lain (gagal), tanda tangan di spec = rubric (`qc_static.py`) |
| KA-04, KA-05 | Tidak | SQL/HTML/Git W13–W15 |
| KA-06, KA-07 | Tidak wajib di W12 | Jembatan W8/W6 sudah di W9–W11 |
| KA-08 | Ya | Tanpa `try`; error dinilai dari jenis + baris (`IndexError`, `NameError`, `KeyError`, `TypeError`); perulangan tak berhenti → `FAIL_TIMEOUT`; **KA-08.4**: validasi `isdigit` + `len` + rentang sebelum `int()` di dalam fungsi (lab act-03, proyek); domain ASCII |
| KA-09 | Ya | Glosarium keempat pelajaran memakai istilah kanonik (perulangan, fungsi, parameter, argumen, nilai kembali, penelusuran balik, awakutu (debugging), kasus uji, galat (error), kunci); validator |
| KA-10 | Ya (pemasok) | **KA-10.5** `if k in d` (teori s16, concept s05, lab act-03); **KA-10.8** `for` dan `def`/`return` dinilai (§17). Pratinjau capstone les-04 §7 hanya merujuk KA-10 (tanpa merumuskan ulang aturannya); kontrak KA-10.2 tidak diubah |

## 12. CA-01–CA-11 (CURRICULUM_PRODUCTION_PLAN, diverifikasi ulang N04)

| CA | Definisi | Metode | Hasil | Status |
|---|---|---|---|---|
| CA-01 | Seluruh 13 bagian templat terisi | Validator (berkas wajib, front matter, glosarium) + review statis | module.yaml (TPL-01–03, 15, 17, 18), pelajaran (TPL-04), teori, concept, lab, proyek, remedial, review | PASS (validator + review statis) |
| CA-02 | Empat komponen; poin bilangan bulat; total per komponen ≤ 10.000 | Validator + `qc_static.py` (QC-01) | 56 / 100 / 100 / 20 | PASS (aktual) |
| CA-03 | Kunci, jawaban alternatif, aturan kredit eksplisit | Validator (kunci ada di opsi/`accepted_*`); generator (kunci dan pengecoh dijalankan); `qc_static.py` (`reachable_values` dari `credit_rule`) | 40 + 12 butir berkunci; `credit_rule` dan `reachable_values` di 12 varian concept; `accepted_answers` + `normalization` TF-3 | PASS (aktual) |
| CA-04 | Rencana test lab deterministik dengan fixture; tidak ada klaim sudah dijalankan (di aplikasi) | Generator `--check`; `xver_graded.py` | Fixture tanpa keacakan/waktu/berkas; dijalankan di CPython desktop 3.10–3.13 (izin I54:K-4), **bukan** klaim runtime aplikasi | PASS (aktual); runtime aplikasi NOT VERIFIED |
| CA-05 | Varian remedial sesuai minimum (CU-5) | Validator + review statis | 2 varian per slot/aktivitas (VR-B); proyek MPV-A; remedial 6 bagian | PASS |
| CA-06 | Materi inti offline; video opsional | Review statis | Tanpa video/server | PASS (review statis) |
| CA-07 | Bahasa Indonesia; istilah Inggris dijelaskan | Validator (glosarium KA-09) + review statis | `english_terms` dan glosarium keempat pelajaran | PASS |
| CA-08 | Diagram punya deskripsi teks | Validator + review statis | 6 diagram dg-w12-01–06 dengan `alt` dan `long_description` | PASS |
| CA-09 | Durasi HA-A; modul 480 menit | Validator (rumus A.4) | 480 menit; ujian 33 menit | PASS (validator) |
| CA-10 | Tanpa AI grading/tutor; tanpa server wajib | Review statis | Penilaian mesin deterministik | PASS (review statis) |
| CA-11 | Review manusia dan penerimaan owner tercatat | — | Review independen putaran 1 dan 2: NO-GO; penerimaan owner belum ada | **BELUM** |

## 13. Regresi F-01–F-72 (penerapan pada modul baru)

| Temuan | Makna historis | Berlaku? | Metode | Hasil teramati |
|---|---|---|---|---|
| F-01–F-06 | Kebenaran fungsional, dependensi, batas skor | Berlaku | Test fungsi per test; F2/F3 terhadap kunci; `depends_on`; tanpa gerbang nol global | E01–E16 dihitung |
| F-07–F-08 | Bukti per butir dan visibilitas | Berlaku | §9; pemindai QC-06 + tinjauan semantik | 8 tumpang-tindih diperbaiki |
| F-09–F-23 | Maksimum, normalisasi, kesetaraan, input rusak | Berlaku | Validator; fixture spasi, kosong, bertanda, huruf, terlalu panjang; program kosong → `FAIL_ERROR` | 56/100/100/20 |
| F-24–F-27 | Keamanan skill, bukti aktivasi | Berlaku (proses) | Tidak diubah | — |
| F-28–F-48 | Asumsi eksplisit, akurasi, kredit independen | Berlaku | Domain per varian, nilai dijamin vs tidak dijamin, batas panjang dari domain | — |
| F-49–F-59 | Temuan asli yang dipulihkan | Berlaku | Bentuk setara diterima (test perilaku, bukan struktur kode) | E07 = 100 |
| F-60–F-70 | Akurasi pelajaran, remedial, konsistensi | Berlaku | Semua contoh dan tabel penelusuran dijalankan di 4 versi | 332 + 104 pemeriksaan lulus |
| F-71–F-72 | Dependensi validitas, koleksi rusak | Berlaku | Isian kosong/tidak terbaca → hanya pemeriksaan terkait 0 (E16); formulir kosong (MR-6) | E13, E14, E16 |

## 14. Batas penilaian objektif dan bukti reviewer

Penilaian otomatis membuktikan perilaku program pada fixture tertulis dan
pilihan pada butir tertutup. Penilaian itu tidak membuktikan:

- bahwa pelajar menulis program dengan konstruksi tertentu (D-33 CR-2:
  hanya keluaran/nilai kembali yang dinilai). Karena itu setiap lokasi
  lab/proyek di matriks QC-13 dicatat `lemah`, dan `semantic.py`
  membuktikannya dengan program alternatif yang lulus tanpa konstruksi
  konsep (mis. act-01 tanpa `while`, act-02 tanpa `for`/`range`, act-03
  tanpa `if k in d`);
- bahwa `hitung_remedial` benar untuk daftar kosong dan batas 0: kedua
  kasus hanya ada di test tidak dinilai, karena dua slot test bernilai
  dipakai untuk test regresi (L-5, §21.6). Sejak N02, setiap sifat domain
  `nilai_valid` (spasi, nol depan sah, 0 dan 100 inklusif, panjang, batas
  atas, non-digit) diuji langsung pada test `nilai_valid` bernilai;
- perilaku di runtime Android (O-04, LB-2 NOT VERIFIED);
- durasi pada pelajar nyata.

**Validasi manual vs otomatis.** Di W12, validasi masukan dilakukan
**otomatis** oleh program pelajar (`nilai_valid`, `rekap_menit`/
`rekap_belanja`: `isdigit()`, `len()`, rentang, sebelum `int()`), dan
dinilai otomatis lewat test fungsi. Validasi **manual** (oleh reviewer)
hanya untuk bukti dokumentasi: membaca `rubric.yaml`, contoh evaluasi, dan
hasil skrip. Tidak ada bagian skor yang bergantung pada penilaian manusia.

Reviewer dapat mengulang semua bukti dari checkout PR dengan
`python3 -B curriculum/mod-w12/verification/run_all_w12.py --gates`, atau
per langkah (`verification/README.md`).

## 15. Data cakupan dan anotasi semantik (QC-13)

Data W12 di matriks: 18 konsep wajib (3 per slot), 6 entri register.
Aturan W11-F02 diterapkan sejak produksi: lokasi dicatat `kuat` **hanya**
bila model miskonsepsi konsep itu, yang **dijalankan**, memberi hasil
berbeda dari kunci pada butir itu. Ringkasan:

| Konsep (slot) | Bukti `kuat` selain concept | Dicatat `lemah` / tidak dihitung |
|---|---|---|
| s01 nol putaran | teori s03 AB (model do-while) | lab act-01.c02 lemah |
| s01 badan mengubah kondisi (dibatasi pada perulangan yang berhenti lewat kondisinya, F01) | — (hanya concept AB) | — |
| s01 banyak putaran | teori s01, s02 AB (model berhenti sebelum batas) | lab act-01 lemah |
| s02 kiri ke kanan | teori s17 AB (model kecocokan terakhir) | — |
| s02 `range` batas akhir | teori s05, s06, s08 AB (model batas ikut) | lab act-02 lemah |
| s02 berhenti sendiri | — (hanya concept AB) | — |
| s03 nilai awal sekali | teori s11 AB | — |
| s03 `+=`/`-=` | teori s09 AB (model `=+`) | — |
| s03 nilai antara | teori s10 AB (model hanya nilai terakhir) | lab act-02 lemah |
| s04 argumen menurut posisi | teori s13 **vB saja**, s15 AB (model tertukar) | s13 vA (satu parameter) tidak dihitung |
| s04 `return` menghentikan | teori s14, s15, s17 AB | — |
| s04 nilai kembali menggantikan | teori s13 AB | — |
| s05 `return` dan nilai kembali | teori s14 AB | teori s18 lemah (tidak ada model yang dijalankan); lab act-03 lemah |
| s05 `if k in d` | teori s16 AB (model selalu nilai awal) | lab act-03 lemah (alternatif tanpa `in` lulus) |
| s05 urutan sisipan | concept s05 AB (model abjad dijalankan ≠ urutan sisipan, F03); teori s16 **vB saja** | s16 vA tidak dihitung: model abjad = kunci (dibuktikan) |
| s06 penelusuran balik | teori s19 AB (baris `for` ≠ baris error) | concept s06 **lemah** sejak putaran 4 (semua opsi menyebut penelusuran balik yang sama, N11); proyek K1.c11 (F2) lemah |
| s06 penelusuran `print` | concept s06 AB (putaran 4, N11): urutan `print(i)` model 'range ikut batas akhir, print melewati error' dijalankan ≠ urutan nyata; model B memilih opsi ≠ kunci | satu-satunya jalur kuat (§24.9) |
| s06 kasus uji | concept s06 AB (N11: 'error hilang = bukti' dibantah perbaikan lain yang dijalankan; model C ≠ kunci); teori s20 AB (hanya kasus kunci membedakan) | proyek K1.c09–c10 lemah |

Hasil validator matriks: **18 PASS, 0 OPEN, 0 GAP**; register 6/0. Data
W09–W11 tidak diubah (diff matriks hanya paragraf status dan blok W12).

## 16. Penerapan temuan review W9–W11 dan FIX-01

| Temuan | Penerapan di W12 |
|---|---|
| W09-F02 (kedua varian menilai konsep yang sama) | Setiap klaim AB diperiksa per varian; s13 dan s16 dicatat hanya untuk varian yang terbukti |
| W10-F01 (domain `isdigit` ASCII) | Domain karakter ASCII di `module.yaml`, spec lab act-03, dan spec proyek |
| W11-F02 (keluaran benar ≠ bukti konstruksi) | Lab/proyek `lemah` sejak awal; `semantic.py` menjalankan model dan alternatif |
| W11-F03 (bukti dapat diulang) | `verification/` dengan generator `--check`, `run_all_w12.py`, README |
| W11-F05 / FIX-01 (batas panjang sebelum `int()`) | `len(...) <= L` sebelum `int()` di acuan act-03 (L = 3 / 7) dan proyek (L = 3); fixture **bernilai** membedakan solusi tanpa batas (act-03 c02, proyek c03/c08, nol di depan melebihi panjang domain) **dan** solusi yang menolak semua nol depan (act-03 c02, proyek c02/c08; R01); 5000 digit di test tidak dinilai |
| W11-F04 (ditunda ke INT) | Tidak disentuh (di luar lingkup) |

## 17. Bukti pemasok capstone (KA-10.8, KA-10.5, KA-03, KA-08.4)

| Kebutuhan capstone | Dinilai di | Bukti |
|---|---|---|
| `for` atas list/teks/`range` | teori s05–s08, concept s02, lab act-02/act-03, proyek K1.c06–c10 | kuat: teori s05/s06/s08/s17; lab/proyek lemah |
| `def`/`return` parameter posisi | teori s13–s15, s17, concept s04/s05, lab act-03, proyek K1.c01–c10, K4.q2 | kuat: teori s13/s14/s15/s17 |
| Akumulasi per kunci `if k in d` (KA-10.5) | teori s16, concept s05, lab act-03 | kuat: teori s16 AB; urutan sisipan: concept s05 AB |
| Validasi sebelum konversi di dalam fungsi (KA-08.4) | lab act-03, proyek K1.c01–c05, c08, K4.q1 | fixture bernilai membedakan solusi tanpa batas panjang (`xver_length.py`), tanpa `isdigit` (c05), dan yang menolak nol depan sah (`before_after.py`) |
| Kontrak test fungsi (KA-03) | lab act-03, proyek K1.c01–c10 | `python_call`, tipe dan urutan kunci dibandingkan |
| Debugging dengan kasus uji | teori s19, s20, concept s06, proyek K1.c09–c11, K4.q4 | kuat: teori s19/s20 |

## 18. Temuan audit penyusun selama produksi (sebelum review)

| Temuan | Tindakan |
|---|---|
| Logika pernyataan TF-2 teori ditulis sebagai klaim | Dirombak menjadi bukti yang dijalankan (`OUT:`/`NOTIN:`/`ERR:`) |
| Harapan tangan E05 proyek salah (45) | Dikoreksi 40 setelah evaluator menunjukkan c05 juga gagal |
| Kasus `([1, 2, 3], 3)` les-04 §6 tidak menunjukkan bug | Diganti `([3, 1, 8], 3)`; klaim teks dikoreksi |
| Spec lab mencetak `{{'a': 1}}` (kurung ganda) | Generator `labspec_w12.py` diperbaiki |
| Tumpang-tindih pelajaran/remedial ↔ butir | §8 |
| K4.q3 merujuk "soal suhu" (hanya ada di teori s12 vA) | Dirumuskan ulang tanpa merujuk butir lain |

## 19. Keterbatasan dan jenis bukti

| Jenis | Isi |
|---|---|
| Hasil pengujian aktual | §5 dan §20 (generator 589 asersi, 34/34 identik; lintas versi 3.10–3.13 dengan status per versi), gate repository di PR |
| Review statis penyusun | QC/CA/KA, bahasa, pedagogi, durasi rumus, batas 3/7 digit, tinjauan INFO QC-06, kesetaraan varian |
| Klaim penyusun, belum diverifikasi | Runtime Android (O-04, LB-2 NOT VERIFIED), durasi pada pelajar, anotasi `kuat`/`lemah` sebagai penilaian semantik (didukung model yang dijalankan, tetapi bukan review independen), kelengkapan daftar model miskonsepsi (audit tidak dapat membuktikan tidak ada model lain), CA-11 |

## 20. Revisi review terkonsolidasi (HEAD `9e506c3` → batch ini)

Review independen ChatGPT atas HEAD `9e506c3`: **NO-GO merge, GO
revision**. Semua koreksi dikerjakan dalam satu batch di branch dan PR yang
sama (PR #75, Issue #74), dengan baseline main `7f85a57` yang tidak
berubah. Lingkup tetap `curriculum/mod-w12/` dan
`docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md`. Tidak ada perubahan pada
validator, blueprint, kontrak global (termasuk KA-10.2), atau modul lain,
dan tidak ditemukan konflik kebijakan LOCKED.

Register audit independen **F06–F08 tidak dapat dipulihkan**. Isinya tidak
dikarang dan **tidak** diklaim selesai. Sebagai mitigasi, dilakukan audit
mandiri menyeluruh (§20.4).

### 20.1 Register koreksi wajib

| ID | Temuan | Sebelum | Sesudah | Bukti (hasil pengujian aktual) |
|---|---|---|---|---|
| W12-F01 | Generalisasi `while` | "Badan harus mengubah variabel kondisi …; bila tidak, perulangan tidak pernah berhenti" berlaku umum (les-01 §5, cek, pembahasan, ringkasan, glosarium; concept s01 konsep wajib dan umpan balik; `module.yaml` LO1; remedial R-WHILE; spec act-01; matriks) | Dibatasi pada perulangan yang berhenti **lewat kondisinya**; `return` di dalam fungsi dan error juga mengakhiri perulangan (les-01 §5 paragraf baru; les-03 §4 kalimat penghubung; miskonsepsi "badan selesai dulu" dan glosarium dikoreksi). Concept s01: keempat program di luar fungsi tanpa `return`, jadi kunci dan perilaku tidak berubah | Generator: concept s01 L1–L4 dijalankan dengan batas pengaman (berhenti / tidak berhenti sesuai R); `xver_lessons.py`: SENGAJA-SALAH dan `k += 1` tidak berhenti (batas waktu); teori s17 (return lebih awal di dalam `for`) tetap kuat |
| W12-F02 | Prasyarat list tidak kosong | Penjelasan teori s12 vA/vB: "nilai awal yang aman … adalah elemen pertama" tanpa syarat | s12 kedua varian: "dengan syarat list tidak kosong (… `[0]` menimbulkan IndexError …)"; les-02 §6 kalimat pengantar, miskonsepsi, ringkasan; remedial R-AKUM (c) | Generator: asersi baru, penjelasan s12 memuat prasyarat **dan** `suhu[0]`/`jarak[0]` pada list kosong → `IndexError` (dijalankan); les-04 latihan 3 dan remedial ringkasan sudah menyatakan list tidak kosong (diaudit) |
| W12-F03 | Pengecoh urutan dict concept s05 | vA `["kopi", "teh", "kopi"]`: urutan sisipan **sama** dengan abjad, dan pengecoh "abjad" menulis `{'teh': 1, 'kopi': 2}` (bukan urutan abjad); vB memakai model lain ("menurut banyaknya") | vA `["teh", "kopi", "teh"]` → `{'teh': 2, 'kopi': 1}`; pengecoh abjad `{'kopi': 1, 'teh': 2}`. vB tetap `{'pena': 2, 'buku': 3}`; pengecoh kini model **abjad** `{'buku': 3, 'pena': 2}`. Kunci `[a,c,e]`/`[a,d,e]` dan ID opsi tetap | Generator: model abjad **dijalankan** (kunci diurutkan), hasilnya = teks pengecoh dan ≠ urutan sisipan, untuk kedua varian; `semantic.py` c15 concept s05 vA/vB; matriks: catatan c15 dan register kesetaraan s05 diperbarui, `concept_elements` tetap sah |
| W12-F04 | Judul tabel penelusuran | les-01 §2: kolom `n < 10`, padahal program `n < 15` | Kolom `n < 15`, tabel menyebut program bagian 1; baris tabel tidak berubah (sudah cocok) | `xver_lessons.py` kini memeriksa **semua** tabel penelusuran (`\| \`v\` sebelum diperiksa \| \`kondisi\` \|`) dan teks "`v` diperiksa dengan nilai …": kondisi harus ada di tepat satu program, dan setiap baris = pemeriksaan kondisi yang dijalankan. 4 penelusuran (les-01 ×3, remedial ×1) cocok. Red-green: pemeriksa dijalankan pada les-01 `9e506c3` → GAGAL ("program dengan while n < 10 ditemukan 0") |
| W12-F05 | Banyak bilangan `range` | "Banyak bilangan dari `range(awal, akhir)` adalah `akhir - awal`" tanpa syarat | Tabel: `awal < akhir` → `akhir - awal`; `awal >= akhir` → 0; `range(n)` → n bila n > 0, selain itu 0; langkah lain ditulis deretnya; tabel `range(1, n + 1)` mencatat kosong bila n = 0. Kode pelajar tidak memakai builtin di luar KA-01 | `xver_lessons.py`: kasus `range(4, 9)`, `range(5, 5)`, `range(8, 3)`, dan pemeriksaan menyeluruh awal/akhir −3…12 serta `range(n)` −3…9 (di skrip verifikasi, bukan kode pelajar) |
| W12-R01 | Fixture nol depan yang sah | Fixture bernilai hanya memuat nol depan **tidak sah** (`0045`, `00012000`, `0085`); model "menolak semua nol depan" lulus semua test | act-03 c02: `W11;045` (vA), `roti;0012000` (vB); proyek c01 `" 075 "` (`nilai_valid`), c08 `"075"` (`rekap_nilai`) | Contoh negatif baru di act-03 (kedua varian) dan proyek; generator mengasersikan act-03 → tepat c02 `FAIL_OUTPUT`, proyek → tepat c01 dan c08. `before_after.py`: lulus semua fixture lama (3 dan 10 test), gagal fixture baru |
| W12-R02 | Parameter batas proyek | Semua test `hitung_remedial` memakai batas 75 dan tiga nilai; model konstanta 75 lulus | c09 `([40, 90, 78, 70, 95], 80)` → 3; c10 `([90, 60, 61, 59], 60)` → 1; test tidak dinilai: `[]`, batas 0 dan 100, contoh rekan guru | Generator: versi rusak gagal c09 dan c10; perbaikan sebagian gagal **tepat** satu (range → c09, `<=` → c10); konstanta 75 gagal c09 dan c10; menghitung yang lulus gagal keduanya; elemen terakhir dilewati gagal c10. `before_after.py`: konstanta 75 lulus fixture lama, gagal fixture baru |
| W12-R03 | Propagasi NOT RUN | Skrip lintas versi keluar 0 bila ≥ 1 interpreter ada; ringkasan menggabungkan versi | `pyver.finish()`: status per versi, baris `@@STATUS`, exit 0/1/2/3 (§20.5); semua skrip lintas versi memakainya; `run_all_w12.py` membaca `@@STATUS`, mencetak status per versi, dan memberi `TIDAK LENGKAP` (bukan PASS) bila ada NOT RUN; interpreter diterima hanya bila `major.minor` sama persis | Uji negatif: PATH hanya berisi 3.12 → `semantic.py` exit 3, tiga versi NOT RUN; `finish()` dengan FAIL di 3.11 → exit 1; FAIL tanpa versi → exit 1; versi tanpa pemeriksaan → FAIL |
| W12-R04 | Referensi skrip keliru | `nongraded_length_tests.status` merujuk `verification/xver/xver_w12.py` (tidak ada) | Merujuk `verification/w12gen/lab.py` dan `verification/xver/xver_length.py` (keduanya menguji test itu) | `refs_check.py`: semua referensi berkas/skrip di W12 dan blok W12 matriks, serta setiap `review.md §N`, ada (174 referensi, 0 mati). Red: referensi lama di `checks.yaml` `9e506c3` terdeteksi tidak ada |

### 20.2 Fixture lama dan baru (preservasi cakupan)

Jumlah fixture bernilai, poin, `t_ms` (lab 3 × 600 / 5 × 600 / 3 × 600;
proyek 10 × 300), visibilitas per lab, dan struktur MR-A tidak berubah.
Durasi 480 menit, ujian 33 menit, jumlah soal, bobot, aturan lulus, XP, dan
kebijakan remedial tidak berubah.

| Fixture | Lama (`9e506c3`) | Baru | Cakupan yang dipertahankan / ditambah |
|---|---|---|---|
| act-03 vA c02 | `[" W12 ; 20 ", "W11", "W12;3a", "W12;0045", "W11;0", "W12;-5", ""]` → `{"W12": 20}` | `[…, "W12;0045", "W13;0", "W12;-5", "", "W11;045", "W14;5;9"]` → `{"W12": 20, "W11": 45}` | Spasi, tanpa `;`, huruf, nol depan terlalu panjang, nol, minus, kosong dipertahankan; **ditambah** nol depan sah, kunci baru kedua (urutan sisipan ≠ abjad), catatan tiga bagian. Entri nol dipindah ke kunci tanpa catatan sah lain (`W13;0`) agar model "nol dianggap sah" tetap gagal (ditemukan oleh asersi generator) |
| act-03 vB c02 | `[" susu ; 15000 ", "roti", "susu;8rb", "susu;00012000", "roti;0", "susu;-500", ""]` → `{"susu": 15000}` | `[" susu ; 150000 ", …, "kopi;0", "susu;-500", "", "roti;0012000", "teh;5000;2"]` → `{"susu": 150000, "roti": 12000}` | Sama dengan vA; `150000` berspasi (8 karakter sebelum strip) kini menangkap "panjang sebelum strip" seperti vA |
| Proyek c01 | `nilai_valid(" 75 ")` → True | `nilai_valid(" 075 ")` → True | Spasi tepi + nol depan sah |
| Proyek c04 | rekap `["80", " 75 ", "74", "8O"]` (kini c05) | `nilai_valid("-5")` → False (terlihat) | Test `nilai_valid` langsung untuk non-digit (A-04) |
| Proyek c05–c08 | c05 `[]`, c06 batas/tidak sah, c07 tertinggi di tengah | c06 `[]`, c07 + `"+5"`, c08 `"075"` tepat 75 | Semua kasus lama dipertahankan, nomor bergeser satu |
| Proyek c08 | `hitung_remedial([80, 60, 70], 75)` → 2 (terlihat; versi rusak juga 2) | dipindah ke test tidak dinilai | Kemampuan uniknya (menangkap "elemen terakhir dilewati" dan "menghitung yang lulus") dipindah ke c10 baru dan dibuktikan generator |
| Proyek c09/c10 | `([50, 90, 80], 75)`, `([90, 75, 74], 75)` | `([40, 90, 78, 70, 95], 80)`, `([90, 60, 61, 59], 60)` | Isolasi bug masing-masing dipertahankan; batas ≠ 75 dan panjang 5/4 |

Pembagian test proyek berubah dari 3/4/3 menjadi 4/4/2
(`nilai_valid`/`rekap_nilai`/`hitung_remedial`). Alasannya: empat sifat
domain `nilai_valid` yang saling bebas (spasi + nol depan sah, panjang,
batas atas, non-digit) memerlukan empat test Boolean langsung, dan dua test
regresi `hitung_remedial` yang baru tetap menangkap setiap model yang
sebelumnya ditangkap tiga test (`before_after.py`, generator). Contoh
evaluasi E01–E16 memberi total yang sama dengan sebelum revisi.

### 20.3 Model miskonsepsi tambahan (hasil pengujian aktual)

| Model | Unit | Sebelum revisi | Sesudah |
|---|---|---|---|
| Menolak semua nol depan | act-03 vA/vB, proyek | lulus semua (celah R01) | gagal act-03 c02; proyek c01, c08 |
| Konstanta 75 untuk batas | proyek | lulus semua (celah R02) | gagal c09, c10 |
| `len(bagian) >= 2` (catatan tiga bagian diterima) | act-03 vA/vB | lulus semua (A-01) | gagal c02 |
| Panjang dihitung sebelum strip | act-03 vB | lulus semua (A-02) | gagal c02 |
| `nilai_valid` tanpa `isdigit`, sedangkan `rekap_nilai` memvalidasi sendiri | proyek | lulus semua (A-04) | gagal c04 |
| Tanda plus diterima (`"+5"`) | proyek | lulus semua (A-05) | gagal c07 |
| 17 model lain (mis. `//` tanpa pembulatan ke atas, `!=` sebagai kondisi berhenti, menghitung banyak catatan, `split()` tanpa `;`, nilai sebagai teks, `< 100`, menolak 0, urutan kunci lain, stok/daya dibatasi 0) | lab, proyek | sudah gagal | tetap gagal (`misconceptions.py`) |
| 6 bentuk benar yang setara (mis. `range(hari)` dengan `h + 1`, `n <= batas - 1`, `int()` pada bagian yang di-strip) | lab, proyek | lulus | tetap lulus |

### 20.4 Temuan audit mandiri tambahan (dilaporkan terpisah)

| ID | Temuan | Tindakan |
|---|---|---|
| A-01 | act-03: tidak ada fixture bernilai dengan lebih dari satu `;`, padahal catatan sah harus tepat dua bagian | Catatan tiga bagian di c02 kedua varian; domain spec menyebut "lebih dari satu `;`"; contoh negatif baru |
| A-02 | act-03 vB: model "panjang sebelum strip" lolos (vA tertangkap) | `" susu ; 150000 "`; contoh negatif baru (kedua varian) |
| A-03 | Setelah `W11;045` ditambahkan, `W11;0` tidak lagi membedakan model "nol dianggap sah" | Ditemukan asersi generator; entri nol dipindah ke `W13;0`/`kopi;0` |
| A-04 | Proyek: tidak ada test `nilai_valid` langsung dengan non-digit; KA-08.4 dapat dilewati bila `rekap_nilai` memvalidasi sendiri | Test `nilai_valid("-5")` (c04); pembagian test 4/4/2 (§20.2) |
| A-05 | Proyek: tanda plus tidak ada di fixture | `"+5"` di c07; domain spec menyebut tanda plus |
| A-06 | Test tidak dinilai `([0, 100, 99], 100)` kebetulan memberi hasil sama pada versi rusak | Diganti `([0, 100, 100], 100)` (acuan 1, versi rusak 2); ditemukan asersi generator |
| A-07 | `pyver.run()` tanpa penanganan batas waktu: program yang tidak berhenti menghentikan skrip dengan exception | Dikembalikan sebagai jenis `TIMEOUT` |
| A-08 | `pyver` menerima interpreter dengan awalan versi (`startswith`) | `major.minor` harus sama persis |
| A-09 | les-01 §7 tidak menjamin masukan diakhiri `0`; §6 tidak menjelaskan mengapa jumlah awal ≥ 1 | Jaminan dan alasan ditambahkan (kaitan F01) |
| A-10 | Spec proyek menampilkan contoh `hitung_remedial` yang juga lulus pada versi rusak sebagai test terlihat | Dijadikan contoh tidak dinilai dengan penjelasan bahwa contoh itu tidak membuktikan perbaikan |

Diperiksa tanpa temuan baru: 40 soal teori dan penjelasannya (kunci dan
pengecoh dijalankan generator), 12 soal concept, keempat pelajaran
(semua blok dijalankan), remedial, KA-03 (tanda tangan, tipe, urutan dict,
setiap test dijalankan di proses baru), KA-08.4 (`isdigit` + `len` sebelum
`int()`, domain ASCII), KA-10.5/KA-10.8, matriks QC-13 dan kesetaraan.

### 20.5 Status per versi Python (W12-R03)

Hasil pengujian aktual run penyusun: keempat versi **PASS** untuk setiap
skrip lintas versi. Versinya CPython 3.10.20 (uv, lewat `W12_PYTHONS`),
3.11.18, 3.12.3, dan 3.13.18. Generator `--check` dijalankan dengan
`python3` 3.13.18 (satu versi). Exit 0 berarti keempat versi PASS, 1 ada
FAIL, 2 tidak ada interpreter, dan 3 berarti ada versi NOT RUN (bukan PASS).

### 20.6 Versi (TPL-17) dan keterbatasan tersisa

Mayor 2.0: `module.yaml`, `concept/items/s05.yaml`,
`lab/act-03/checks.yaml` dan `spec.md`, `project/rubric.yaml` dan
`spec.md`, `review.md`. Minor 1.1: les-01, les-02, les-03, remedial,
`concept/items/s01.yaml`, `theory/items/s12.yaml`, `lab/act-01`.
`item_id`, `xp_id`, dan identitas kompetensi tidak berubah.

| ID | Keterbatasan | Status |
|---|---|---|
| L-1 | Batas inklusif `0`/`100` `nilai_valid` hanya diuji lewat `rekap_nilai` | **Ditutup di putaran 2 (N02, §21)**: `000` dan ` 100 ` diuji langsung |
| L-2 | Audit mandiri tidak dapat membuktikan bahwa tidak ada model miskonsepsi lain | Klaim penyusun |
| L-3 | F06–F08 tidak diketahui isinya | Tidak diklaim selesai |
| L-4 | Runtime Android, O-04, LB-2, durasi pada pelajar, CA-11 | NOT VERIFIED / BELUM |

## 21. Revisi review putaran 2 (HEAD `d451957` → batch ini)

Review independen ChatGPT atas HEAD `d451957`: **NO-GO merge, GO
revision**. Satu batch di branch dan PR yang sama (PR #75, Issue #74);
baseline main `7f85a57` tidak berubah. Lingkup tetap
`curriculum/mod-w12/` dan `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md`.
Validator resmi, kontrak global (termasuk KA-10.2), blueprint, modul lain,
matriks Codex, dan berkas bersama tidak diubah. Tidak ditemukan konflik
kebijakan LOCKED. Register F06–F08 tetap **NOT VERIFIED**: isinya tidak
diketahui, tidak dikarang, dan tidak diklaim selesai.

### 21.1 Register N01–N05

| ID | Temuan | Sebelum (`d451957`) | Sesudah | Bukti dan red-green |
|---|---|---|---|---|
| N01 | R03 dibuka kembali: status pengujian | `run_all_w12.py` mencetak `TIDAK LENGKAP` tetapi keluar 0; keluaran git tidak diperiksa (perintah yang gagal menghasilkan teks kosong yang "sama"); `@@STATUS` tidak divalidasi; `pyver` menerima keluaran apa pun yang berawalan versi | Exit 0 hanya bila semua langkah PASS **dan** integritas git berhasil; 1 = FAIL (diprioritaskan di atas NOT RUN) atau git gagal; 2 = TIDAK LENGKAP. `@@STATUS` harus tepat satu baris dengan keempat versi tepat sekali, nilai PASS/FAIL/NOT_RUN, dan konsisten dengan exit code (0/1/2/3); baris di langkah tanpa versi ditolak. Git: perintah harus berhasil, HEAD harus SHA 40 heksadesimal, HEAD dan status sama sebelum/sesudah. `pyver` membaca `sys.implementation.name` dan `version_info` dari dalam interpreter: harus `cpython` dengan `major.minor` sama persis | `xver/test_runner.py`: 30 skenario (semua PASS, FAIL tunggal, FAIL + NOT RUN, tanpa interpreter, sebagian interpreter, baseline hilang, status mesin hilang/ganda/tidak lengkap/asing/tidak sah/bertentangan, git gagal sebelum/sesudah, HEAD/status berubah, bukan repository, SHA tidak sah, interpreter PyPy/versi salah/keluaran lama). `xver/runner_redgreen.py`: runner dan `pyver` **lama** (`d451957`) dijalankan pada masukan palsu yang sama → NOT RUN exit 0, git gagal exit 0, `@@STATUS` tidak lengkap exit 0, interpreter palsu diterima (**RED**); yang **baru** → 2, 1, 1, ditolak (**GREEN**). Uji nyata: tanpa interpreter lintas versi → exit 2; hanya CPython 3.12 → 7 langkah NOT RUN SEBAGIAN, exit 2 |
| N02 | Fixture batas dan independensi kredit | Test `nilai_valid` langsung: `" 075 "`, `"0085"`, `"101"`, `"-5"`. Model auditor `0 < int(t) < 100` dengan `rekap_nilai` yang memvalidasi sendiri lulus 10/10 | Pembagian 5/3/2. `nilai_valid`: `" 100 "` (spasi + 100 inklusif), `"000"` (nol depan sah + 0 inklusif), `"0085"`, `"101"`, `"+5"`. `rekap_nilai`: c06 terlihat, c07 kosong, c08 gabungan c07 + c08 lama (10 teks). `hitung_remedial`: c09 batas 100, c10 tetap | `before_after.py` (baseline `d451957`): model auditor, batas atas eksklusif, dan menolak 0 masing-masing **lulus 10/10 test lama** lalu gagal c01/c02 baru. `misconceptions.py`: 9 model `nilai_valid` salah dengan `rekap_nilai` benar mandiri semuanya gagal test `nilai_valid`; 9 model kebalikannya gagal test `rekap_nilai`. Generator: setiap test regresi tetap mengisolasi satu bug; konstanta 75 gagal c09 dan c10; model "selalu mengembalikan nilai yang sama" untuk setiap fungsi gagal |
| N03 | F01 dibuka kembali | Konsep wajib concept s01 (dan matriks) menyatakan perubahan variabel kondisi diperlukan agar berhenti, padahal L1 vA (`n = 5`, `while n < 3`, `n += 1`) berhenti dengan 0 putaran; spec act-01 tidak menyebut 0 putaran dan error | Konsep wajib s01: "bila kondisi while masih True saat pertama diperiksa, perulangan tanpa return dan tanpa error hanya berhenti bila …". Umpan balik s01, spec act-01, les-01 §5 (tabel lima keadaan), ringkasan, remedial, `module.yaml`, matriks (teks konsep dan catatan) membedakan: kondisi False sejak awal; menjadi False setelah beberapa putaran; `return`; error; tidak pernah berhenti. Generalisasi serupa pada `for` ("berhenti sendiri setelah nilai terakhir") diberi kekecualian `return`/error di les-02, remedial, konsep wajib concept s02, dan matriks | `xver_lessons.py`: 8 kasus N03 dijalankan di 4 versi (0 putaran saat badan menjauhi batas; berhenti setelah 3 putaran; `return` mengakhiri `while` yang kondisinya tetap True; perulangan yang sama tanpa `return` tidak berhenti; `IndexError` mengakhiri `while` yang kondisinya selalu True; menjauhi batas dan tidak diubah → tidak berhenti; `for` diakhiri `return`). Generator: keempat program concept s01 tetap berperilaku sesuai pemetaan kunci |
| N04 | Pemetaan quality gate resmi | Tabel QC memakai kategori buatan penyusun (mis. QC-03 "LO terukur", QC-09 "fixture deterministik", QC-12 "durasi") | §10 disusun ulang dengan definisi resmi CB0 §3b, lokasi bukti, metode, hasil aktual, keterbatasan, dan status; QC-03 dan QC-12 dinyatakan tidak berlaku dengan alasan dan bukti pemindaian. Temuan dari pemetaan ulang: `reachable_values` (§3a) tidak ada → ditambahkan ke 12 varian concept dan dihitung dengan enumerasi semua jawaban. CA-01–CA-11 (§12) dan KA-01–KA-10 (§11) diverifikasi ulang dengan metode per baris | `xver/qc_static.py`: 66 pemeriksaan (QC-01, 03, 07, 08, 09, 10, 11, 12); `reachable_values` dihitung ulang terpisah dari generator dan sama |
| N05 | Konsistensi parameter | K4.q5 opsi kunci: "`<=` ikut menghitung nilai 75"; K4.q4 opsi c: "tidak ada nilai yang tepat 75" | "… nilai yang tepat sama dengan `batas`, berapa pun nilai `batas` yang diberikan"; opsi c: "tidak ada nilai yang tepat sama dengan `batas`". Audit: spec proyek (kesalahan umum konstanta 75, tabel `nilai_valid` 0/100), rubric `solution_analysis`, deskripsi test, pelajaran, dan remedial memakai `batas` sebagai parameter; angka 75 hanya muncul sebagai argumen konkret atau sebagai ambang lulus tetap `rekap_nilai` (yang memang tetap 75 menurut spec) | Generator: K4.q4 diturunkan dengan **menjalankan** dua perbaikan sebagian pada setiap opsi; hanya opsi kunci yang menunjukkan bug elemen pertama tanpa bug `<=` |

### 21.2 Verifikasi ulang temuan sebelumnya (hasil pengujian aktual pada batch ini)

| Temuan | Status | Bukti ulang |
|---|---|---|
| F01 | Ditutup bersama N03 | §21.1 N03 |
| F02 | Tetap tertutup | Generator: penjelasan s12 memuat prasyarat; `[0]` pada list kosong → IndexError |
| F03 | Tetap tertutup | Generator dan `semantic.py`: model abjad ≠ urutan sisipan di kedua varian |
| F04 | Tetap tertutup | `xver_lessons.py`: 4 penelusuran cocok |
| F05 | Tetap tertutup | `xver_lessons.py`: `<`, `==`, `>` dan pemeriksaan menyeluruh |
| R01 | Tetap tertutup (fixture proyek baru: `000` di c02, `075` di c08) | `before_after.py`; generator: menolak nol depan → tepat c02 dan c08 |
| R02 | Tetap tertutup (batas 100 dan 60) | Generator; `before_after.py` |
| R03 | Ditutup bersama N01 | §21.1 N01 |
| R04 | Tetap tertutup | `refs_check.py`: 0 referensi mati |
| A-01–A-10 | Tetap tertutup; A-04 diperkuat N02 (`+5` langsung di c05; `-5` tetap di c08) | `misconceptions.py`, `before_after.py`, generator |
| F06–F08 | NOT VERIFIED | Register asli tidak ditemukan |

### 21.3 Fixture lama (`d451957`) dan baru (preservasi penilaian)

Tetap: 10 test × 5 poin, `t_ms` 300 per test (Σ 3000), 3 test terlihat,
MR-A K1 60 / K2 20 / K3 10 / K4 10, total 100, bobot komponen, aturan
lulus, durasi, XP, dan remedial. Lab tidak berubah pada putaran ini.

| ID | Lama | Baru |
|---|---|---|
| c01 | `nilai_valid(" 075 ")` → True (terlihat) | `nilai_valid(" 100 ")` → True (terlihat) |
| c02 | `nilai_valid("0085")` → False | `nilai_valid("000")` → True |
| c03 | `nilai_valid("101")` → False | `nilai_valid("0085")` → False |
| c04 | `nilai_valid("-5")` → False (terlihat) | `nilai_valid("101")` → False |
| c05 | rekap `["80", " 75 ", "74", "8O"]` (terlihat) | `nilai_valid("+5")` → False (terlihat) |
| c06 | rekap `[]` | rekap `["80", " 75 ", "74", "8O"]` (terlihat) |
| c07 | rekap `["0", "100", "101", "", "-5", "0085", "+5"]` | rekap `[]` |
| c08 | rekap `["60", "95", "075", "90"]` | rekap `["60", "100", "075", "0", "101", "", "-5", "0085", "+5", "90"]` → valid 5, tidak_valid 5, total 325, tertinggi 100, lulus 3 |
| c09 | `([40, 90, 78, 70, 95], 80)` → 3 | `([40, 95, 78, 70, 99], 100)` → 5 |
| c10 | `([90, 60, 61, 59], 60)` → 1 | tetap |

Preservasi deteksi: setiap contoh negatif lama tetap gagal ≥ 1 test
(generator mengasersikan test yang gagal; `xver_graded.py` 204/204). Semua
model yang ditutup R01, R02, dan A-01–A-10 tetap gagal (`before_after.py`
terhadap `9e506c3`). Gabungan c07 + c08 lama memuat semua teks keduanya,
sehingga setiap model yang gagal di salah satunya gagal di c08 baru.
Model "tertinggi = nilai sah terakhir/pertama" tetap gagal karena 100
berada di tengah. Contoh evaluasi: E01–E04, E06–E16 tetap; **E05 80 → 85**
(model `return` di dalam perulangan gagal 3 test `rekap_nilai`, bukan
4). Ini akibat langsung pembagian 5/3/2, bukan perubahan aturan skor.

### 21.4 Model miskonsepsi dan fungsi yang tidak saling bergantung

| Kelompok | Hasil aktual (4 versi) |
|---|---|
| `nilai_valid` salah (0 < n < 100, < 100, menolak 0, tanpa `isdigit`, tanpa batas panjang, tanpa batas atas, panjang sebelum strip, menolak nol depan, tanpa strip, tanda plus) dengan `rekap_nilai` benar mandiri | 10/10 gagal pada test `nilai_valid` langsung |
| `nilai_valid` benar dengan `rekap_nilai` salah mandiri (9 sifat yang sama) | 9/9 gagal pada test `rekap_nilai` |
| Kedua fungsi benar, `rekap_nilai` tidak memanggil `nilai_valid` | Lulus semua (setara, D-33 CR-2) |
| Tipe nilai kembali: `nilai_valid` 1/0, `rekap_nilai` total `float`, `hitung_remedial` `float` | Gagal (KA-03.2) |
| Model lab/proyek lain (§20.3) dan bentuk setara | Tetap gagal / tetap lulus |

### 21.5 Status per versi Python dan propagasi

Run penyusun terakhir (HEAD final, tree bersih; §21.7): keempat versi
**PASS** di setiap langkah lintas versi: CPython 3.10.20 (uv, lewat
`W12_PYTHONS`), 3.11.18, 3.12.3, dan 3.13.18. Generator `--check` memakai
`python3` 3.13.18. Uji negatif propagasi: tanpa interpreter → runner exit
2; hanya 3.12 → exit 2 dengan tiga versi NOT RUN di setiap langkah lintas
versi; skenario FAIL dan status rusak → exit 1 (`test_runner.py`).

### 21.6 Versi (TPL-17) dan keterbatasan

Mayor 3.0: `module.yaml`, `project/rubric.yaml`, `project/spec.md`,
`review.md`. Minor: concept s01 1.2, s02–s04 dan s06 1.1, s05 2.1
(`reachable_values`); les-01 1.2, les-02 1.2, remedial 1.2 (N03); lab
act-01 1.2 (spec N03). `item_id`, `xp_id`, dan identitas kompetensi tidak
berubah.

| ID | Keterbatasan | Status / opsi |
|---|---|---|
| L-2 | Audit tidak membuktikan tidak ada model miskonsepsi lain | Klaim penyusun |
| L-3 | F06–F08 tidak diketahui | NOT VERIFIED |
| L-4 | Runtime Android, O-04, LB-2, durasi pada pelajar, CA-11, penerimaan owner | NOT VERIFIED / BELUM |
| L-5 | `hitung_remedial` untuk daftar kosong dan batas 0 hanya diuji test **tidak dinilai** (dua slot bernilai dipakai test regresi yang mengisolasi dua bug); model yang salah hanya pada kasus itu tidak kehilangan poin | **Ditutup di putaran 3 (§23)**: owner memilih opsi (a); fixture bernilai c15 dan c16 ditambahkan, dua test regresi tetap terpisah. Teks asli baris ini dipertahankan sebagai catatan sejarah |
| L-6 | Konstanta platform "64 KB" (QC-12) tidak dinyatakan desimal/biner oleh sumbernya | Tidak diubah sepihak; NOT VERIFIED |

### 21.7 Hasil quality gate final

Dicatat di deskripsi PR #75 bersama HEAD final. Perintahnya
`run_all_w12.py --gates` pada tree bersih, yang mencakup generator,
semua skrip `xver/`, validator `--require 12` dan regresi
09/10/11/13/14/15, matrix check, `test_w09_w16.py`, `run_all.py
--official`, dan `test_provenance.py`.

## 22. Addendum H01–H04 (batch yang sama dengan §21)

| ID | Temuan | Perubahan | Bukti (hasil pengujian aktual) |
|---|---|---|---|
| H01 | KA-03.1, spec proyek, rubric, dan E12 tidak membedakan instruksi pelajar dari mekanisme penilaian | Spec proyek dan spec act-03: KA-03.1 tetap aturan (tanpa `input()`/`print()` di luar fungsi). Penilaian hanya membandingkan nilai kembali, tanpa pemeriksaan struktur dan tanpa pengurangan poin. Konsekuensi perilakunya: `input()` di luar fungsi → setiap test `FAIL_ERROR`. Rubric `field_rules.instruction_vs_grading` menulis hal yang sama dan mencatat bahwa perilaku pemeriksa aplikasi terhadap keluaran `print` tingkat modul belum diverifikasi (O-04). Label E12 diperjelas; nilainya tetap 100. Tidak ada penalti atau pemeriksaan struktur baru, dan tidak ada konflik LOCKED (KA-03.5 dan D-33 CR-2 menetapkan penilaian berbasis perilaku; KA-03.1 tidak menetapkan penalti) | Generator: E12 = 100 dihitung evaluator; `input()` di tingkat modul → 10/10 test `FAIL_ERROR` (dijalankan) |
| H02 | Independensi kredit K1 (nilai) dan K3 (bentuk) pada E11 belum dijelaskan | Rubric `field_rules.credit_independence`; tabel penilaian spec proyek; label E08–E11 menyebut "nilai benar/salah, bentuk ketat/tidak". Nilai E08–E11 tidak berubah (E11 = 55/20/10/10 = 95) | Generator: E08 dan E10 (nilai benar, bentuk salah) → hanya K3 −5; E09 dan E11 (nilai salah, bentuk benar) → hanya K1 −5, dibandingkan dengan E01 |
| H03 | Kondisi awal False (digabung dengan N03) | Sudah tercakup N03: les-01 §4 dan §5 (tabel lima keadaan), concept s01 konsep wajib 1 dan umpan balik, matriks, spec act-01, remedial, `module.yaml` | Generator (baru): baris concept s01 dengan kondisi False sejak awal (L1 vA, L3 vB) tetap False setelah badan dijalankan (badan menjauhi batas) dan tetap berhenti dengan 0 putaran; konsep wajib kedua dibatasi pada "kondisi True saat pertama diperiksa". `xver_lessons.py` N03 kasus 1 (4 versi) |
| H04 | Discovery interpreter (digabung dengan N01) | `pyver.discover()` hanya menerima CPython 3.10–3.13 (WANTED). Entri `W12_PYTHONS` rusak, versi di luar daftar, versi ganda, interpreter bukan CPython, `major.minor` tidak sesuai, probe keluar ≠ 0, dan keluaran probe tidak sah menjadi **kesalahan konfigurasi**, bukan NOT RUN. Hasilnya `require()` exit 1 dengan `@@STATUS … lain=FAIL`, dan runner mencatat FAIL. `finish()` menolak hitungan untuk versi yang tidak dijalankan | `test_runner.py`: 39 skenario termasuk 9 skenario H04. `runner_redgreen.py`: `pyver` lama (`d451957`) menerima versi 3.9 di luar daftar (PYS `['3.9']`) dan konfigurasi ganda (exit 0) → **RED**; baru → exit 1 → **GREEN**. Konfigurasi sah tetap lulus |

KA-10.2 tetap keputusan global yang belum diselesaikan dan tidak diubah di
PR ini. F06–F08 tetap NOT VERIFIED. Versi: `project/rubric.yaml` tetap 3.0
(label dan `field_rules` dalam revisi yang sama), `project/spec.md` 3.0,
lab act-03 2.1 (minor: catatan KA-03.1 di spec).

## 23. Revisi review putaran 3 (HEAD `cb40e2a` → batch ini)

Review terkonsolidasi putaran 3 atas HEAD `cb40e2a`: **NO-GO MERGE, GO
REVISION**. Owner memilih **opsi A** untuk L-5 (§21.6): fixture proyek
boleh ditambah secara terbatas untuk N06–N09 dan L-5. Persetujuan itu
menggantikan batas 10 fixture sebelumnya, tetapi tidak mengubah keputusan
LOCKED lain. Invarian yang dipertahankan: total 100 (K1 60, K2 20, K3 10,
K4 10); anggaran test fungsi K1 = 50 dengan F2 dan F3 masing-masing 5;
poin bilangan bulat positif; Σ `t_ms` ≤ 3000; tiga contoh terlihat; D-36,
durasi 480/33 menit, XP 305, aturan lulus dan remedial, penilaian
berbasis perilaku, KA-03, data W09–W11, matriks Codex, dan blueprint.
Tidak ditemukan konflik LOCKED.

### 23.1 Register N06–N09

| ID | Temuan | Disposisi dan perubahan | Bukti (hasil pengujian aktual) |
|---|---|---|---|
| N06 (A04 dibuka ulang) | `nilai_valid` yang menerima minus hanya tertangkap lewat `rekap_nilai` c08; bila `rekap_nilai` memvalidasi sendiri, model itu lolos | **Ditutup.** Fixture bernilai c13 `nilai_valid("-5")` → `False` (2 poin). Contoh negatif baru "menerima teks bertanda minus" | Model mandiri (rekap benar sendiri) lulus 10/10 fixture `cb40e2a` → gagal **c13** saja (`before_after.py`, 4 versi). Generator: contoh negatif gagal tepat {c08, c13}; model tanpa `isdigit` gagal {c05, c06, c08, c13} |
| N07 (R01 dibuka ulang sebagian) | Representasi sah seperti `"085"` tidak diuji langsung di `nilai_valid` | **Ditutup.** Fixture bernilai c14 `nilai_valid("085")` → `True` (2 poin). Test batas 0 (`000`), 100 (` 100 `), panjang berlebih (`0085`), batas atas eksklusif (`101`), spasi tepi, dan tanda plus dipertahankan (c01–c05) | Model "menolak nol depan pada nilai bukan nol" (mandiri) lulus 10/10 fixture `cb40e2a` → gagal **c14** saja. Model "menolak semua nol depan" kini gagal {c02, c08, c14} |
| N08 (L-5) | `hitung_remedial` untuk daftar kosong dan `batas` 0 hanya diuji test tidak dinilai | **Ditutup.** c15 `hitung_remedial([], 75)` → 0 dan c16 `hitung_remedial([0, 80, 50], 0)` → 0 (masing-masing 4 poin). Dua test regresi c09 dan c10 **tetap terpisah** (masing-masing 5 poin, tidak digabung) | Empat model lulus 10/10 fixture `cb40e2a` → gagal fixture baru: batas 0 diganti 75 → c16; `return` tanpa nilai untuk daftar kosong → c15; `False` untuk daftar kosong (tipe) → c15; nilai tepat di batas dihitung bila batas 0 → c16. Perbaikan sebagian `<=` kini gagal {c10, c16}, perbaikan sebagian `range` tetap {c09}, versi rusak tetap {c09, c10} |
| N09 (QC-07) | Spec mengklaim batas 75 diuji "untuk `nilai_valid` maupun `rekap_nilai`", padahal tidak ada fixture `nilai_valid` 75 | **Ditutup dengan perbaikan redaksi** (tidak menambah test 75): spec kini menyatakan batas 0 dan 100 diuji langsung di `nilai_valid` dan `rekap_nilai`, sedangkan batas lulus 75 diuji lewat `rekap_nilai`, bukan langsung di `nilai_valid`. Spec, rubrik (`solution_analysis`, `mr_a_mapping`, `point_check`), generator, `module.yaml`, deskripsi kasus, dan review diselaraskan. Contoh terlihat tetap tiga (c01, c05, c06) | `qc_static.py` baru (70 pemeriksaan, 0 gagal) dengan tiga pemeriksaan N09: poin per test di tabel penilaian = rubrik; tidak ada klaim 75 untuk `nilai_valid` dan tidak ada fixture `nilai_valid` 75; klaim minus, daftar kosong, dan batas 0 ada di rubrik. Pada checkout `cb40e2a` skrip yang sama gagal 8 pemeriksaan (termasuk klaim 75) → **RED**; batch ini 0 gagal → **GREEN** |

### 23.2 Fixture sebelum dan sesudah

| | `cb40e2a` | Batch ini |
|---|---|---|
| Test fungsi bernilai | 10 (5 `nilai_valid`, 3 `rekap_nilai`, 2 `hitung_remedial`) | **14** (7 / 3 / 4) |
| Poin per test | 5 semua | `nilai_valid` 2, `rekap_nilai` 6, regresi 5, `hitung_remedial` lain 4 |
| Poin per fungsi | 25 / 15 / 10 = 50 | 14 / 18 / 18 = 50 |
| `t_ms` | 10 × 300 = 3000 | 14 × 200 = 2800 |
| Terlihat | c01, c05, c06 | c01, c05, c06 (tetap) |
| ID | c01–c10 (+ F2 c11, F3 c12) | c01–c10, **c13–c16** (+ F2 c11, F3 c12, ID tidak bergeser); `test_index` 1–14 berurutan |
| Test tidak dinilai | 5 | 4 (`([], 75)` dihapus karena kini sama persis dengan c15) |

### 23.3 Poin dan `t_ms` per fixture

| ID | Fungsi | Masukan | Harapan | Poin | `t_ms` |
|---|---|---|---|---|---|
| c01 (terlihat) | `nilai_valid` | `" 100 "` | `True` | 2 | 200 |
| c02 | `nilai_valid` | `"000"` | `True` | 2 | 200 |
| c03 | `nilai_valid` | `"0085"` | `False` | 2 | 200 |
| c04 | `nilai_valid` | `"101"` | `False` | 2 | 200 |
| c05 (terlihat) | `nilai_valid` | `"+5"` | `False` | 2 | 200 |
| c06 (terlihat) | `rekap_nilai` | `["80", " 75 ", "74", "8O"]` | dict 3/1/229/80/2 | 6 | 200 |
| c07 | `rekap_nilai` | `[]` | dict nol | 6 | 200 |
| c08 | `rekap_nilai` | 10 teks (§5.2) | dict 5/5/325/100/3 | 6 | 200 |
| c09 | `hitung_remedial` | `[40, 95, 78, 70, 99], 100` | 5 | 5 | 200 |
| c10 | `hitung_remedial` | `[90, 60, 61, 59], 60` | 1 | 5 | 200 |
| c13 | `nilai_valid` | `"-5"` | `False` | 2 | 200 |
| c14 | `nilai_valid` | `"085"` | `True` | 2 | 200 |
| c15 | `hitung_remedial` | `[], 75` | 0 | 4 | 200 |
| c16 | `hitung_remedial` | `[0, 80, 50], 0` | 0 | 4 | 200 |
| | | | **Σ** | **50** | **2800** |

Dasar distribusi poin (MR-A tidak menetapkan poin per fungsi; validator
hanya mensyaratkan bilangan bulat ≥ 1 dan Σ K1 = 60):

- **Setiap fixture menilai satu pemanggilan satu fungsi** dan dinilai
  sekali; tidak ada fixture yang dihitung dua kali (tanpa kredit ganda).
  Kesalahan `nilai_valid` dapat juga menggagalkan test `rekap_nilai` bila
  `rekap_nilai` memanggilnya; itu konsekuensi perilaku, bukan kredit ganda,
  dan model mandiri §23.5 menunjukkan setiap fungsi dinilai sendiri.
- **`rekap_nilai` 18 dan `hitung_remedial` 18**: `rekap_nilai` memuat inti
  LO2/LO3 (perulangan, akumulasi lima kunci dict, tertinggi, batas lulus),
  dan `hitung_remedial` memuat inti debugging D-33 A.3 (LO6). Keduanya
  mendapat bobot sama dan lebih besar daripada `nilai_valid`, yang
  menerapkan validasi KA-08.4 yang sudah diajarkan W11.
- **`nilai_valid` 14 (7 × 2)**: setiap fixture `nilai_valid` menguji satu
  sifat domain. Bobot 25 di `cb40e2a` hanya akibat pembagian slot N02,
  bukan keputusan bobot. Dengan 7 fixture, 2 poin adalah bilangan bulat
  terkecil yang membuat seluruh fungsi tetap 14.
- **Regresi 5, kasus tepi 4**: test regresi adalah bukti perbaikan bug yang
  diminta D-33 A.3, jadi bobot per bug tetap 5 seperti sebelumnya. Kasus
  daftar kosong dan `batas` 0 diberi 4 agar jumlah `hitung_remedial` 18.
- **`t_ms` 200 per test**: setiap test memanggil satu fungsi dengan masukan
  ≤ 10 elemen. Waktu acuan di CPython desktop sekitar 32–37 ms/test (hanya
  informasi, bukan asersi dan bukan runtime Android, O-04). Σ 2800
  menyisakan 200 ms dari anggaran 3000. Batas per test turun dari 300 ke
  200 ms; risiko perangkat lambat dicatat di §23.9.

### 23.4 Perhitungan ulang E01–E16

Dihitung evaluator generator dari `rubric.yaml` dan dibandingkan dengan
harapan yang ditulis tangan lebih dulu (16/16 cocok).

| Contoh | Test gagal | K1 | K2 | K3 | K4 | Total | `cb40e2a` |
|---|---|---|---|---|---|---|---|
| E01 acuan | — | 60 | 20 | 10 | 10 | 100 | 100 |
| E02 versi rusak | c09, c10 (5 + 5) | 50 | 20 | 10 | 10 | 90 | 90 |
| E03 hanya `range` | c10 (5), c16 (4) | 51 | 20 | 10 | 10 | 91 | 95 |
| E04 tanpa batas panjang | c03 (2), c08 (6) | 52 | 20 | 10 | 10 | 92 | 90 |
| E05 `return` di perulangan | c06, c07, c08 (3 × 6) | 42 | 20 | 10 | 10 | 82 | 85 |
| E06 `> 75` | c06, c08 (2 × 6) | 48 | 20 | 10 | 10 | 88 | 90 |
| E07 bentuk setara | — | 60 | 20 | 10 | 10 | 100 | 100 |
| E08 F2 `baris 5` | — | 60 | 20 | 5 | 10 | 95 | 95 |
| E09 F2 `4` | F2 | 55 | 20 | 10 | 10 | 95 | 95 |
| E10 F3 bertanda kutip | — | 60 | 20 | 5 | 10 | 95 | 95 |
| E11 F3 `27 3` | F3 | 55 | 20 | 10 | 10 | 95 | 95 |
| E12 `print` tingkat modul | — | 60 | 20 | 10 | 10 | 100 | 100 |
| E13 program kosong | 14 test (50) | 10 | 14 | 10 | 10 | 44 | 44 |
| E14 semua kosong | semua | 0 | 0 | 0 | 0 | 0 | 0 |
| E15 K4 dua salah | — | 60 | 20 | 10 | 6 | 96 | 96 |
| E16 F2 tidak terbaca | F2 | 55 | 13 | 5 | 10 | 83 | 83 |

E03 kini juga kehilangan poin c16, karena perbaikan sebagian `<=` salah
pada nilai tepat di batas 0. H01 (`input()` di tingkat modul → 14/14 test
`FAIL_ERROR`) dan H02 (E08/E10 hanya K3 −5; E09/E11 hanya K1 −5) tetap
diasersikan generator.

### 23.5 Matriks cakupan domain dan model kesalahan

Fixture yang disebut adalah fixture **bernilai**. "Model" adalah model yang
dijalankan (contoh negatif rubrik, `misconceptions.py`, atau
`before_after.py`) dan gagal pada fixture itu. Model "mandiri" berarti
fungsi yang diuji salah, sedangkan dua fungsi lain benar dan tidak saling
bergantung.

| Domain | Fixture | Model yang tertangkap (fixture yang gagal) |
|---|---|---|
| Nilai sah biasa | c06 (`80`), c08 (`60`, `90`) | Konstanta per fungsi (generator); `> 75` (c06, c08) |
| Batas 0 dan 100 inklusif | c01, c02, c08 | `0 < n < 100` (c01, c02, c08); `< 100` mandiri (c01); `> 0` mandiri (c02) |
| Nol depan sah | c02 (`000`), c14 (`085`), c08 (`075`) | Menolak semua nol depan (c02, c08, c14); menolak nol depan nonnol (c08, c14; mandiri c14) |
| Nol depan tidak sah (panjang) | c03, c08 | Tanpa batas panjang (c03, c08) |
| Spasi tepi | c01, c06 | Tanpa `strip` (c01, c06); panjang sebelum `strip` (c01, c06) |
| Teks kosong | c08 (`""`, hanya lewat `rekap_nilai`) | Tidak ada model yang dijalankan yang salah **hanya** pada teks kosong (`"".isdigit()` bernilai `False`, sehingga bentuk umum menolaknya). Lihat L-10 |
| Non-digit (huruf) | c06 (`8O`) | Tanpa `isdigit` → `FAIL_ERROR` di c06 (contoh negatif rubrik) |
| Tanda minus | c13, c08 | Minus diterima (c08, c13; mandiri c13); tanpa `isdigit` (c05, c06, c08, c13) |
| Tanda plus | c05, c08 | Plus diterima (c05, c08; mandiri c05) |
| Digit sangat panjang | c03 (4 karakter); 5000 digit hanya di `xver_length.py` (tidak dinilai) | Tanpa batas panjang gagal c03/c08 sebelum mencapai batas 4300 digit |
| `rekap_nilai` daftar kosong | c07 | `return` di dalam perulangan (c06, c07, c08) |
| Daftar tanpa nilai sah | Tidak ada fixture khusus; c07 memeriksa dict nol | Lihat L-7 (§23.9) |
| Akumulasi, tertinggi, batas lulus | c06, c08 | Tertinggi tanpa perbandingan; `> 75`; total `float` |
| `batas` dinamis | c09 (100), c10 (60), c15 (75), c16 (0) | Konstanta 75 (c09, c10, c16); batas 0 diganti 75 (c16) |
| Dua regresi terisolasi | c09, c10 | Versi rusak (c09, c10); hanya `range` diperbaiki (c10, c16); hanya batas diperbaiki (c09); elemen terakhir dilewati (c09, c10) |
| `hitung_remedial` daftar kosong | c15 | `return` tanpa nilai (c15); `False` (c15) |
| `hitung_remedial` batas 0 | c16 | Batas 0 diganti 75 (c16); nilai tepat di batas dihitung bila batas 0 (c16); menghitung yang lulus (c09, c10, c16) |
| Tipe nilai kembali | semua | `nilai_valid` 1/0; total `float`; `hitung_remedial` `float`; `False` untuk daftar kosong |
| Urutan kunci dict | c06–c08 | Kunci dalam urutan lain |

Bentuk benar yang setara tetap lulus semua test: validasi bersarang,
`while` dengan indeks, `return 0` lebih awal untuk daftar kosong atau
`batas` 0, dan `nilai_valid` dengan `int()` sesudah pemeriksaan. Matriks
ini tidak mengklaim cakupan mutlak (L-2): model yang tidak terpikirkan
tetap mungkin lolos.

### 23.6 Bukti red-green

| Temuan | Model | `cb40e2a` (10 test) | Batch ini (14 test) |
|---|---|---|---|
| N06 | `nilai_valid` menerima minus; `rekap_nilai` benar sendiri | lulus 10/10 (RED: celah) | gagal c13 (GREEN) |
| N07 | `nilai_valid` menolak `085`; `rekap_nilai` benar sendiri | lulus 10/10 | gagal c14 |
| N08 | `batas` 0 diganti 75 | lulus 10/10 | gagal c16 |
| N08 | `return` tanpa nilai untuk daftar kosong | lulus 10/10 | gagal c15 |
| N08 | `False` untuk daftar kosong | lulus 10/10 | gagal c15 |
| N08 | nilai tepat di batas dihitung bila batas 0 | lulus 10/10 | gagal c16 |
| N09 | `qc_static.py` baru terhadap spec/rubrik | `cb40e2a`: 8 gagal, termasuk klaim 75 | 0 gagal |

Model N06–N08 dijalankan `before_after.py` di CPython 3.10.20, 3.11.18,
3.12.3, dan 3.13.18 dengan hasil sama. Bukti N09 adalah run satu versi
(`python3` 3.13.18) pada worktree sementara `cb40e2a` yang dihapus
sesudahnya. Model putaran 1 dan 2 (R01, R02, audit, N02) tetap lulus
fixture lama dan gagal fixture baru (39 pemeriksaan per versi, 0 gagal).

### 23.7 Verifikasi ulang regresi

F01–F05, R01–R04, A01–A10, N01–N05, dan H01–H04 diverifikasi ulang oleh
skrip yang sama seperti §21.2 dan §22 (hasil di §23.10): asersi generator,
`xver_lessons.py` (F01, F04, F05, N03/H03), `xver_remedial_spec.py`,
`before_after.py` (R01, R02, audit, N02), `test_runner.py` dan
`runner_redgreen.py` (R03, N01, H04, tetap 39 dan 6 skenario),
`refs_check.py` (R04), `qc_static.py` (N04), dan K4.q4/q5 (N05).
Perbaikan runner dan interpreter tidak diubah. F06–F08 tetap **NOT
VERIFIED**.

### 23.8 Versi (TPL-17)

Mayor 4.0: `project/rubric.yaml`, `project/spec.md`, `module.yaml`,
`review.md` (test, poin, dan isi soal berubah). Data konsep matriks W12
tidak berubah; hanya paragraf status yang menyebut putaran 3. `item_id`,
`xp_id`, ID fixture lama, dan identitas kompetensi tidak berubah. KA-10.2
tidak diubah.

### 23.9 Keterbatasan dan risiko tersisa

| ID | Keterbatasan | Status |
|---|---|---|
| L-2 | Audit tidak membuktikan tidak ada model miskonsepsi lain | Klaim penyusun |
| L-3 | F06–F08 tidak diketahui | NOT VERIFIED |
| L-4 | Runtime Android, O-04, LB-2, durasi pada pelajar, CA-11, penerimaan owner | NOT VERIFIED / BELUM |
| L-5 | Daftar kosong dan `batas` 0 tanpa fixture bernilai | **Ditutup** (c15, c16) |
| L-6 | Konstanta platform "64 KB" | NOT VERIFIED |
| L-7 (baru) | `rekap_nilai` untuk daftar **tidak kosong tanpa nilai sah** tidak punya fixture khusus. Model yang hanya salah pada kasus itu (mis. tertinggi diambil dari teks pertama tanpa validasi) bisa lolos | Tidak diklaim terlindungi; tidak ditambah fixture agar penambahan tetap minimum sesuai instruksi |
| L-8 (baru) | Batas waktu per test turun 300 → 200 ms. Belum diukur di runtime Android | NOT VERIFIED (O-04) |
| L-10 (baru) | `nilai_valid("")` tidak diuji langsung; teks kosong hanya ada di `rekap_nilai` c08. Model `nilai_valid` mandiri yang menerima teks kosong akan lolos semua test `nilai_valid` | Tidak diklaim terlindungi; tidak ditambah fixture (penambahan minimum) |
| L-9 (baru) | Pemeriksaan N09 di `qc_static.py` mencocokkan frasa tetap; redaksi lain yang setara memerlukan review statis | Review statis penyusun |

### 23.10 Hasil quality gate final

Dicatat di deskripsi PR #75 bersama HEAD final, dari `run_all_w12.py
--gates` pada tree bersih (generator, semua skrip `xver/`, validator
`--require 12` dan regresi 09/10/11/13/14/15, matrix check,
`test_w09_w16.py`, `run_all.py --official`, `test_provenance.py`).

## 24. Revisi review putaran 4 (HEAD `6d9a2d9` → batch ini)

Keputusan reviewer atas HEAD `6d9a2d9`: **NO-GO MERGE, GO REVISION**.
Audit teknis independen Codex (RV-01, Issue #76) di empat versi CPython
memverifikasi N06–N09 dan L-5 **CLOSED**, lalu menemukan N10–N13. Batch
ini memperbaiki N10–N13 dan menindaklanjuti audit mandiri (§24.7). Fixture
proyek tidak diperluas. Invarian dipertahankan: 14 fixture bernilai
(7/3/4, Σ 50, 2800 ms), F2 dan F3 masing-masing 5, K1–K4 60/20/10/10,
tiga contoh terlihat, dua regresi terisolasi, D-36, 480/33 menit, XP 305,
aturan lulus dan remedial, blueprint. Tidak ditemukan konflik dengan D-33
atau keputusan LOCKED lain.

### 24.1 Register N10–N13

| ID | Severity | Disposisi | Perubahan |
|---|---|---|---|
| N10 | sedang | **Ditutup** | `run_all_w12.py`: baris mesin dikenali per token. Kandidat = baris yang token pertamanya diawali `@@STATUS` (tanpa membedakan huruf besar/kecil); hanya token tepat `@@STATUS` yang sah. `@@STATUS_BROKEN`, `@@STATUS:` dan `@@status` adalah baris cacat → FAIL (fail-closed), juga pada langkah tanpa versi. Teks `@@STATUS` di tengah baris biasa tetap bukan baris mesin. `pyver.py`: komponen versi probe harus `int` sebenarnya (bukan `bool`) dan ≥ 0; entri kosong (koma di awal/akhir, `,,`, entri spasi) dalam `W12_PYTHONS` yang tidak kosong = kesalahan konfigurasi (exit 1, `lain=FAIL`), bukan NOT RUN. Variabel kosong atau hanya spasi tetap berarti "tidak dikonfigurasi". Perilaku FAIL, NOT RUN, NOT RUN SEBAGIAN dan prioritas exit tidak berubah |
| N11 | tinggi | **Ditutup** | Concept s06 vA dan vB (2.0, mayor): keempat opsi menyebut penelusuran balik yang sama dan benar (`IndexError` di baris 4) serta perbaikan yang sama. Opsi berbeda pada dua dimensi seimbang 2 × 2: hasil `print(i)` (benar, atau model "range ikut batas akhir dan print berlanjut melewati error") × uji ulang (kasus uji dijalankan ulang, atau "hilangnya error sudah membuktikan fungsi benar"). Format CE-S1, 3 poin, kompetensi, LO, posisi kunci (c, a), dan jumlah varian tetap. Matriks: penelusuran balik di concept s06 diturunkan ke **lemah** (bukti kuat: teori s19 AB); print dan uji ulang didukung model yang dijalankan |
| N12 | sedang | **Ditutup** | Evaluator F2 tidak memakai `int()`. Nilai = teks digit ASCII setelah nol di depan dibuang (`f2_value`), tanpa batas panjang baru. Bentuk asli tetap dipakai untuk K2 (terbaca) dan K3 (hanya angka). Rubric `text_readable` dan spec diperjelas |
| N13 | rendah | **Ditutup** | Bentuk ketat F3 (K3): terbaca **dan** teks setelah spasi tepi tidak memuat `"` maupun `'` di mana pun **dan** sama dengan teks terbaca. Kutip berpasangan di tepi tetap dibaca untuk nilai (tidak berubah). Kebijakan normalisasi lain tidak berubah |

### 24.2 Red-green (hasil eksekusi penyusun)

| Temuan | Masukan | Harapan | `6d9a2d9` (aktual) | Batch ini (aktual) | Skrip |
|---|---|---|---|---|---|
| N10.1 | Langkah lintas versi mencetak `@@STATUS_BROKEN 3.10=PASS … 3.13=PASS`, exit 0 | FAIL, exit 1 | exit 0 (PASS) | exit 1 | `runner_redgreen.py`, `test_runner.py` |
| N10.2 | `W12_PYTHONS="3.13=<python>,,"` | kesalahan konfigurasi, exit 1 | exit 0, `['3.13']` dipakai | exit 1, `lain=FAIL` | idem |
| N10.3 | Probe mencetak `["cpython", [3, 13, true]]` | ditolak, exit 1 | exit 0, diterima | exit 1 | idem |
| N10.4 | Probe mencetak `["cpython", [3, 13, -1]]` | ditolak, exit 1 | exit 0, diterima | exit 1 | idem |
| N11 | Strategi "pilih opsi yang menyebut `IndexError` di baris 4" | tidak menentukan kunci | vA `['c']` = kunci, vB `['a']` = kunci (3/3) | vA dan vB: 4 kandidat | `before_after.py` (4 versi) |
| N11 | Opsi yang memuat hasil `print(i)` | > 1 urutan | hanya kunci | 4 opsi, 2 urutan | idem |
| N12 | F2 = 4301 digit `9` | (K1, K2, K3) isian = (5, 14, 10) | `ValueError` | (5, 14, 10) | `xver_fields.py` (4 versi) |
| N12 | F2 = 4300 nol + `5` | (10, 14, 10) | `ValueError` | (10, 14, 10) | idem |
| N13 | F3 = `"81 4` | (5, 14, 5) | (5, 14, 10) | (5, 14, 5) | idem |
| N13 | F3 = `81 "4` | (5, 14, 5) | (5, 14, 10) | (5, 14, 5) | idem |

N10 dijalankan dengan `python3` 3.13.18 (runner dan `pyver` lama dimuat dari
git `6d9a2d9`, interpreter palsu di PATH sementara). N11 dan N12/N13
dijalankan di CPython 3.10.20, 3.11.18, 3.12.3, dan 3.13.18 dengan hasil
sama; `ValueError` lama muncul di keempat versi.

### 24.3 Bukti semantik concept s06 (kedua varian)

| | vA `total_akhir([2, 5, 1, 4], 2)` → 5 | vB `ambil_awal("kode", 4)` → `"kode"` |
|---|---|---|
| Penelusuran balik (dijalankan) | `IndexError`, baris 4 (semua opsi) | `IndexError`, baris 4 (semua opsi) |
| `print(i)` sebelum baris 4 (dijalankan) | 2, 3, 4 lalu error | 0, 1, 2, 3, 4 lalu error |
| Model print salah (dijalankan) | 2, 3, 4, 5 | 0, 1, 2, 3, 4, 5 |
| Perbaikan kunci (dijalankan) | `range(len(data) - n, len(data))` → 5 | `range(n)` → `"kode"` |
| Perbaikan lain tanpa error (dijalankan) | `range(len(data) - n - 1, len(data))` → 10 | `range(n - 1)` → `"kod"` |
| Opsi (P = print, R = uji ulang) | a (P✗, R✓), b (P✓, R✗), **c (P✓, R✓)**, d (P✗, R✗) | **a (P✓, R✓)**, b (P✗, R✗), c (P✗, R✓), d (P✓, R✗) |
| Model A: hanya penelusuran balik | a, b, c, d (tidak menentukan) | a, b, c, d |
| Model B: penelusuran balik + perbaikan, print salah | a → 0 | c → 0 |
| Model C: penelusuran balik + print, tanpa uji ulang | b → 0 | d → 0 |
| Model D: ketiga konsep | c → 3 | a → 3 |
| Panjang opsi (karakter) | kunci bukan terpendek maupun terpanjang | idem |

Setiap nilai P dan R muncul tepat di dua opsi, sehingga kunci bukan "opsi
tengah" yang dapat ditemukan dari pola. Ketiga konsep sudah diajarkan di
les-04 (§2 "mencetak 70 dan 80, lalu berhenti", §3 penelusuran dengan
`print` di dalam perulangan, §5 "jalankan ulang semua kasus uji" dan
"perbaikan yang membuat error hilang belum tentu benar", §8 tabel
miskonsepsi); tidak ada konsep baru. Diasersikan generator dan
dijalankan ulang `semantic.py` (c16–c18) di empat versi. Soal pilihan
tunggal tetap tidak membuktikan pemahaman manusia secara mutlak: tebakan
memberi peluang 1/4, dan yang dibuktikan hanya bahwa pengetahuan parsial
A–C tidak **cukup** untuk kredit penuh.

| Konsep s06 | vA | vB | Status matriks |
|---|---|---|---|
| Penelusuran balik | tidak dibedakan (lemah) | tidak dibedakan (lemah) | PASS lewat teori s19 AB (kuat) |
| Penelusuran `print` | dibedakan (model B) | dibedakan (model B) | PASS lewat concept s06 AB (kuat) |
| Kasus uji dan uji ulang | dibedakan (model C) | dibedakan (model C) | PASS lewat concept s06 AB dan teori s20 AB (kuat) |

### 24.4 Skor kasus ekstrem F2 dan F3

Skor di tabel ini hanya kredit isian, dengan P1 kosong dan tanpa K4. F2 dan
F3 masing-masing menyumbang K1 5, K2 7, dan K3 5. Contoh: (5, 14, 10) berarti
F2 salah tetapi terbaca dan berbentuk ketat, sedangkan F3 benar.

| Kasus | F2 | F3 | Harapan = aktual (K1, K2, K3) |
|---|---|---|---|
| 4300 digit `9` | salah | `81 4` | (5, 14, 10) |
| 4301 digit `9` | salah | `81 4` | (5, 14, 10) |
| 5000 digit salah | salah | `81 4` | (5, 14, 10) |
| 4300 nol + `5` (4301 karakter) | benar | `81 4` | (10, 14, 10) |
| 10000 nol + `5` | benar | `81 4` | (10, 14, 10) |
| `  Baris ` + 4300 nol + `5  ` | benar, awalan | `81 4` | (10, 14, 5) |
| ` 5 ` (spasi tepi) | benar | `81 4` | (10, 14, 10) |
| `baris 5` / `Baris 5` | benar, awalan | `81 4` | (10, 14, 5) |
| kosong / hanya spasi | tidak terbaca | `81 4` | (5, 7, 5) |
| `+5` / `-5` | tidak terbaca | `81 4` | (5, 7, 5) |
| `lima` / `5.0` / digit non-ASCII `٥` | tidak terbaca | `81 4` | (5, 7, 5) |
| `1 5` (spasi di tengah) | tidak terbaca | `81 4` | (5, 7, 5) |
| `0` | salah | `81 4` | (5, 14, 10) |
| `05` | benar | `81 4` | (10, 14, 10) |
| — | `5` | `81 4` (tanpa kutip) | (10, 14, 10) |
| — | `5` | `"81 4"` / `'81 4'` (berpasangan) | (10, 14, 5) |
| — | `5` | `"81 4` / `81 4'` / `"81 4'` (tidak berpasangan) | (5, 14, 5) |
| — | `5` | `81 "4` (kutip di tengah) | (5, 14, 5) |
| — | `5` | `27' 3` (kutip di tengah, nilai salah) | (5, 14, 5) |
| — | `5` | `27 3` (tanpa kutip, nilai salah) | (5, 14, 10) |
| — | `5` | `  81 4  ` (spasi tepi) | (10, 14, 10) |
| — | `5` | `""` / kosong | (5, 7, 5) |

Harapan ditulis tangan di `w12gen/project.py` (`FIELD_CASES`, 31 kasus) dan
dibandingkan dengan evaluator di generator serta di `xver_fields.py` pada
empat versi. Independensi K1/K2/K3 tetap: E01–E16 tidak berubah dan H02
(E08/E10 hanya K3 −5; E09/E11 hanya K1 −5) tetap diasersikan.

### 24.5 Preservasi

14 fixture bernilai, ID, poin (7×2, 3×6, 2×5, 2×4 = 50), `t_ms` 2800,
tiga contoh terlihat, contoh negatif proyek 21, test tidak dinilai 4,
E01–E16, durasi, XP, dan data matriks W09–W11 serta matriks Codex tidak
berubah (hasil di PR #75). Matriks W12: hanya baris s06 (tiga konsep dan
register kesetaraan) dan paragraf status.

### 24.6 Versi (TPL-17)

| Berkas | Versi | Alasan |
|---|---|---|
| `concept/items/s06.yaml` | 1.1 → **2.0** (mayor) | opsi dan rasional berubah (kunci dan posisi tetap) |
| `project/rubric.yaml` | 4.0 → **5.0** (mayor) | aturan nilai F2, bentuk ketat F3, teks opsi K4 |
| `project/spec.md` | 4.0 → **4.1** (minor) | klarifikasi aturan isian F2/F3 |
| `module.yaml`, `review.md` | 4.0 → **5.0** | mengikuti komponen |

### 24.7 Audit mandiri (hasil terverifikasi)

| Area | Hasil | Tindakan |
|---|---|---|
| Parser status mesin | Hanya `run_all_w12.py` yang mem-parse; semua skrip `xver/` mencetak lewat `pyver.finish()`/`require()` | N10 |
| Konfigurasi dan identitas interpreter | Probe PATH dan `W12_PYTHONS` memakai satu fungsi `probe()` | N10 |
| `int()` tanpa batas pada isian pelajar | Satu-satunya: F2 di `evaluate()`. `nilai_valid` acuan sudah membatasi panjang (KA-08.4) | N12 |
| QC-08 `qc_static.py` | Implementasi ulang aturan F3 strict mengandung cacat yang sama (kutip tidak berpasangan dianggap ketat) | Diperbaiki; 7 contoh baru (4301 digit, nol panjang, `+5`, `1 5`, kutip tidak berpasangan/di tengah) |
| **K4 proyek: panjang opsi** | **Temuan baru, terverifikasi:** kunci adalah opsi terpanjang yang unik di 5/5 soal, sehingga strategi "pilih terpanjang" memberi K4 10/10 tanpa pemahaman | Panjang opsi diratakan tanpa mengubah kunci, posisi (b, d, a, c, b), poin, atau isi konsep; K4.q4 tetap diturunkan dengan dijalankan. Generator kini mengasersikan bahwa kunci K4 bukan opsi terpanjang/terpendek unik |
| Teori pilihan tunggal: panjang opsi | Tidak ada kunci terpanjang unik (0/26); strategi "terpendek" memberi harapan 25,7/74 (≈ 35 %, tebakan 25 %) karena opsi berupa nilai keluaran | Tidak diubah (bukan penanda yang bermakna) |
| Bukti semantik yang hanya berdasar keberadaan konsep di opsi kunci | Baris W12 dengan `kuat`: semuanya didukung model atau fakta yang dijalankan, kecuali s06 print (diperbaiki N11). s01 konsep 2 dan s02 konsep 3 diperiksa ulang: pemetaan "tidak pernah berhenti" dan "`i += 1` tidak mengubah `for`" dijalankan generator | Tidak diubah |
| W10/W11 | Pola `read_f2`/`text_readable` serupa ada di `mod-w10` dan `mod-w11` | **Di luar lingkup; tidak diubah, hanya dilaporkan** |

### 24.8 Verifikasi ulang regresi

Register F01–F05, R01–R04, A01–A10, N01–N09, H01–H04, dan L-5
diverifikasi ulang oleh skrip yang sama seperti §21–§23 (hasil di PR #75).
F06–F08 tetap **NOT VERIFIED**. CA-11 menunggu reviewer dan owner. KA-10.2
global tetap OPEN.

### 24.9 Risiko residual

| ID | Risiko | Status |
|---|---|---|
| L-7 | `rekap_nilai` untuk daftar tidak kosong yang seluruhnya tidak sah tidak punya fixture khusus | Tetap; tidak ditutup |
| L-8 | Batas waktu 200 ms per test belum diverifikasi di Android | NOT VERIFIED (O-04) |
| L-9 | Penjaga redaksi N09 bergantung pada frasa tetap | Tetap |
| L-10 | Teks kosong, huruf O, dan digit sangat panjang tidak diuji langsung oleh fixture bernilai `nilai_valid` (hanya lewat `rekap_nilai` c06/c08 dan `xver_length.py`) | Tetap; tidak ditutup |
| L-11 (baru) | Penelusuran `print` hanya punya satu jalur kuat (concept s06 AB). D-39 terpenuhi (bukti (a)), tetapi tidak ada jalur kuat cadangan | Dicatat; menambah butir lain di luar perintah putaran ini |
| L-12 (baru) | Concept s06 tidak lagi membedakan miskonsepsi penelusuran balik; konsep itu bergantung pada teori s19 | Disengaja (N11); tercatat di matriks |
| L-2, L-3, L-6 | Kelengkapan model, F06–F08, "64 KB" | Tetap |

Tidak ada risiko residual yang ditemukan bertentangan dengan kontrak
wajib. L-11 dilaporkan agar reviewer dapat memutuskan apakah jalur kuat
cadangan diperlukan.

### 24.10 Hasil quality gate final

Dicatat di deskripsi PR #75 bersama HEAD final, dari `run_all_w12.py
--gates` pada tree bersih.

## 25. Revisi terfokus putaran 5 (HEAD `23ef701` → batch ini)

Keputusan reviewer atas HEAD `23ef701`: **NO-GO MERGE, GO TARGETED
REVISION**. Audit independen Codex (RV-01, Issue #76) di empat versi
CPython memverifikasi N06–N09, L-5, dan N11–N13 **CLOSED**, dan N10 PASS di
mode resmi. Bagian yang sudah diterima tidak dibuka kembali. Batch ini
hanya memperbaiki N14 dan N10-R.

### 25.1 N14 — kebenaran akademik K4.q1

Redaksi kunci b putaran 4 ("`int(t)` tidak dijalankan untuk teks yang tidak
sah") **salah**: `"101"` dan `"999"` tidak sah, tetapi lolos cek digit dan
panjang, sehingga `int(t)` tetap dijalankan sebelum ditolak batas nilai.
Cacat ini masuk saat penyeimbangan panjang opsi di putaran 4 (§24.7).

Redaksi final kunci b (ID `mod-w12.project.K4.q1`, kunci `b`, 2 poin,
`comp-w12-collection-01`, tidak berubah):

> Karena `and` berhenti pada operand pertama yang False, sehingga `int(t)`
> dilewati jika cek digit atau panjang gagal

Bukti instrumentasi (dijalankan; `int` bayangan di tingkat modul menghitung
pemanggilan dari `nilai_valid` acuan; CPython 3.10.20, 3.11.18, 3.12.3,
3.13.18, hasil sama):

| Teks | Cek digit | Cek panjang | `int()` dipanggil | `nilai_valid` |
|---|---|---|---|---|
| `"8O"` | gagal | — | 0 kali | `False` |
| `"0085"` | lolos | gagal | 0 kali | `False` |
| `"101"` | lolos | lolos | **1 kali** | `False` |
| `"999"` | lolos | lolos | **1 kali** | `False` |
| `"085"` | lolos | lolos | 1 kali | `True` |

Untuk 15 teks uji (kelima teks di atas ditambah kosong, spasi, `" 100 "`,
`"000"`, `"+5"`, `"-5"`, `"1234"`, 5000 digit, `"75"`, `"1 0"`), `int()`
dipanggil tepat sekali bila cek digit **dan** panjang lolos, dan 0 kali bila
salah satunya gagal. Itu persis klaim kunci b. Asersi: generator (5 asersi
N14) dan `xver_fields.py` (N14, empat versi). Red-green redaksi:
`before_after.py` (LAMA `23ef701` salah untuk `["101", "999"]` → BARU sesuai).

Panjang opsi K4.q1 (karakter): a 118, **b 115**, c 107, d 103. Kunci bukan
terpanjang maupun terpendek, dan asersi keseimbangan putaran 4 tetap
berlaku untuk K4.q1–q5.

Tinjauan ulang K4.q1–q5 (stem, kunci, pengecoh, feedback; review statis
penyusun):
- Kunci q2–q5 benar.
- Setiap pengecoh salah secara faktual: q1 a/c/d, q2 a/b/c, q3 b/c/d (q3 d salah karena nilai 0 muncul di c08), q4 diturunkan dengan dijalankan (N05), dan q5 a/c/d.
- Feedback tidak berubah dan tetap sesuai.

Tidak ditemukan regresi redaksi lain.

### 25.2 N10-R — validasi probe di mode optimasi

`probe()` di `pyver.py` (putaran 4) memvalidasi identitas interpreter
dengan `assert`. Di `python -O`, `assert` dinonaktifkan, sehingga probe
yang mencetak komponen versi `true` atau `-1` diterima. Kini pemeriksaan
eksplisit lewat `valid_identity()` mensyaratkan:
- `[impl, [major, minor, micro]]`;
- `impl` berupa teks tidak kosong;
- setiap komponen berupa `int` sebenarnya (bukan `bool`) dan ≥ 0;
- JSON yang tidak dapat dibaca atau keluaran kosong ditolak.

Runner dan arsitektur pengujian tidak diubah (hanya label langkah).

| Probe | Mode | `23ef701` (aktual) | Batch ini (aktual) |
|---|---|---|---|
| patch `true` | normal | exit 1 (kontrol: sudah ditolak) | exit 1, `lain=FAIL` |
| patch `true` | `-O` | **exit 0, diterima** | exit 1, `lain=FAIL` |
| patch `-1` | normal | exit 1 (kontrol) | exit 1, `lain=FAIL` |
| patch `-1` | `-O` | **exit 0, diterima** | exit 1, `lain=FAIL` |

`test_runner.py` (78 skenario) menguji tujuh probe tidak sah: patch `true`,
patch `-1`, minor `false`, dua komponen, implementasi kosong, bukan list,
dan keluaran kosong. Setiap probe diuji di mode normal, `-O`, dan `-OO`,
dan hasilnya exit 1 dengan `lain=FAIL` di ketiga mode. Interpreter asli
tetap diterima di ketiga mode. `runner_redgreen.py` (14 skenario) memuat
`pyver` `23ef701` dari git. Keduanya dijalankan terpisah di CPython 3.10,
3.11, 3.12, dan 3.13 (hasil di PR #75).

### 25.3 Versi dan preservasi

`project/rubric.yaml` 5.0 → **6.0**, dan `module.yaml` serta `review.md` →
6.0 (mayor TPL-17: isi kunci soal berubah, ID dan kunci tetap). Yang tidak
berubah:
- 14 fixture bernilai, distribusi 7/3/4, 50 poin fungsi, dan 2800 ms;
- K1–K4 60/20/10/10, F2 dan F3 masing-masing 5, dan tiga contoh terlihat;
- E01–E16, durasi 480/33, XP 305, dan aturan lulus dan remedial;
- concept s06, matriks, blueprint, dan kontrak global.

L-7–L-12 tetap tercatat sebagai risiko residual (§24.9). F06–F08 tetap
NOT VERIFIED, dan KA-10.2 global tetap OPEN. O-04, LB-2, runtime Android,
prototipe, dan durasi pelajar tetap NOT VERIFIED.

### 25.4 Hasil quality gate final

Dicatat di deskripsi PR #75 bersama HEAD final.
