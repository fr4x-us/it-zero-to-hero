---
module_id: mod-w12
content_version: "2.0"   # TPL-17 mayor: revisi review terkonsolidasi (W12-F01–F05, R01–R04, audit mandiri), §20
template: TPL-19, TPL-20
review_type: "Review dokumentasi oleh penyusun (Claude), 2026-12-07, CB-3.4 (Issue #74); revisi atas review independen ChatGPT (HEAD 9e506c3, NO-GO), §20. Belum diterima owner"
---

# W12 — Review Kualitas, Kesetaraan Varian, dan Bukti

## 1. Status (dibedakan tegas)

| Status | Nilai |
|---|---|
| Dokumentasi diproduksi | **YA** (CB-3.4) |
| Review mandiri penyusun | **YA** (dokumen ini) |
| Review independen (ChatGPT) | **Putaran 1 (HEAD `9e506c3`): NO-GO**; koreksi W12-F01–F05 dan W12-R01–R04 dikerjakan dalam satu batch (§20). Register F06–F08 tidak dapat dipulihkan dan **tidak** diklaim selesai. Putaran berikutnya **BELUM** |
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
| Mini-project | 1 (`spec.md` + `rubric.yaml`, `project_kind: python`, 3 fungsi, 10 test fungsi bernilai (4 `nilai_valid`, 4 `rekap_nilai`, 2 `hitung_remedial`), versi rusak `buggy_program_given`, 15 contoh negatif, 1 bentuk setara, 16 contoh evaluasi, 5 test `hitung_remedial` **tidak dinilai**) |
| Remedial / review | 1 (6 bagian) / 1 |
| Data cakupan QC-13 | 18 konsep wajib, 6 entri register kesetaraan, di `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` (pemilik Claude, I54:K-5); data W9–W11 tidak diubah |
| Paket verifikasi penyusun | `verification/` (generator `w12gen/`, 11 skrip `xver/`, `run_all_w12.py`, README) |

## 3. Tujuan belajar (6 LO ↔ 6 kompetensi ↔ 6 slot concept)

| LO | Kompetensi | Pelajaran | Teori | Lab | Proyek | Concept |
|---|---|---|---|---|---|---|
| LO1 while | `comp-w12-while-01` | les-01 | s01–s04 | act-01 | K1.c12 (F3) | s01 |
| LO2 for/range | `comp-w12-for-01` | les-02 | s05–s08 | act-02, act-03 | K1.c05–c10 | s02 |
| LO3 akumulasi | `comp-w12-accum-01` | les-01, les-02 | s09–s12 | act-01, act-02 | K1.c05–c08, K4.q3 | s03 |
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
penilaian dan spec lab, lalu menjalankan **589 asersi** (539 sebelum revisi §20). Mode bawaan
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
| Solusi acuan lab (6 varian, 22 test) dan proyek (10 test), bentuk setara proyek, test tidak dinilai proyek (acuan dan bentuk setara), program teori/concept identik antarversi, TF-3 ∈ `accepted_answers`, F2/F3, serta contoh negatif (lab 34, proyek 15) yang masing-masing gagal ≥ 1 test (`xver_graded.py`) | 145 | 580/580; negatif 196/196 |
| Semua blok `python` pelajaran (keluaran tertulis; `SENGAJA-SALAH`: jenis + baris, atau batas waktu), klaim tabel, latihan, pembahasan, **4 tabel/teks penelusuran** dicocokkan dengan pemeriksaan kondisi yang dijalankan, banyak bilangan `range` (`xver_lessons.py`) | 83 | 332/332 |
| Remedial, contoh spec lab/proyek, contoh terlihat spec proyek = rubric, versi rusak di spec = `rubric.yaml`, aturan kutip f-string (`xver_remedial_spec.py`) | 26 | 104/104 |
| Batas `int()`, model tanpa batas panjang vs fixture bernilai, alternatif benar, test panjang tidak dinilai, `nilai_valid` pada teks ekstrem (`xver_length.py`) | 179 | 716/716 |
| Bukti klasifikasi semantik `kuat`/`lemah` (`semantic.py`) | 81 | 324/324 |
| Model miskonsepsi tambahan hasil audit mandiri (gagal) dan bentuk benar yang setara (lulus) (`misconceptions.py`) | 23 | 92/92 |
| Sebelum/sesudah: model yang ditutup lulus fixture lama `9e506c3` dan gagal fixture baru (`before_after.py`) | 21 | 84/84 |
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
| E03 | Hanya `range` yang diperbaiki | 55 | 20 | 10 | 10 | 95 |
| E04 | `nilai_valid` tanpa pemeriksaan panjang | 50 | 20 | 10 | 10 | 90 |
| E05 | `rekap_nilai` dengan `return` di dalam perulangan | 40 | 20 | 10 | 10 | 80 |
| E06 | `rekap_nilai` memakai `> 75` | 50 | 20 | 10 | 10 | 90 |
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
sekarang c06). Setelah revisi §20 semua total E01–E16 tetap sama. Kredit
independen (MR-2): F2/F3 dinilai terhadap kunci konstanta, bukan terhadap
keluaran program pelajar.

### 5.2 Test proyek dan nilai batas (D-33 A.3)

Domain: nilai berupa teks yang **tidak dijamin**; sah bila setelah
`strip()` berisi 1–3 digit ASCII dan bernilai 0–100. Nilai `hitung_remedial`
adalah list bilangan bulat yang **dijamin** domain (tanpa validasi).

| Test | Yang diuji |
|---|---|
| c01 (terlihat) | `nilai_valid(" 075 ")` → `True`: spasi tepi **dan** nol di depan yang sah (3 karakter) (R01) |
| c02 | `"0085"` → `False` (nol di depan; 4 karakter melebihi domain 1–3 digit; membedakan solusi tanpa batas panjang) |
| c03 | `"101"` → `False` (di atas 100) |
| c04 (terlihat) | `"-5"` → `False`: non-digit yang dapat diubah `int()`; menangkap `nilai_valid` tanpa `isdigit()` secara langsung (audit A-04) |
| c05 (terlihat) | rekap `["80", " 75 ", "74", "8O"]`: batas lulus 75/74, spasi, huruf O |
| c06 | daftar kosong → semua 0 |
| c07 | `"0"`, `"100"`, `"101"`, `""`, `"-5"`, `"0085"`, `"+5"`: batas 0/100, kosong, bertanda minus dan plus, terlalu panjang |
| c08 | `["60", "95", "075", "90"]`: tertinggi di tengah; `075` sah tepat pada batas lulus (R01) |
| c09 | `([40, 90, 78, 70, 95], 80)` → 3: regresi bug "elemen pertama dilewati" saja; batas 80, lima nilai (R02) |
| c10 | `([90, 60, 61, 59], 60)` → 1: regresi bug `<=` saja (nilai tepat 60); nilai di bawah batas di posisi terakhir; batas 60, empat nilai (R02) |

Test tidak dinilai `hitung_remedial` (rubric `nongraded_function_tests`):
contoh rekan guru `([80, 60, 70], 75)` → 2 (versi rusak juga 2), `([], 75)`
→ 0, `([0, 100, 50], 0)` → 0, `([0, 100, 100], 100)` → 1 (versi rusak 2),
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
| Proyek | 10 test; 15 contoh negatif dengan test gagal yang diasersikan; bentuk setara lulus; F2/F3 dari CPython; 5 test tidak dinilai | test regresi c09/c10 masing-masing mengisolasi satu bug; konstanta 75 gagal keduanya |

## 10. QC-01–QC-13

| QC | Hasil penyusun | Bukti |
|---|---|---|
| QC-01 kebenaran teknis | Ya | §5; semua klaim dijalankan di 4 versi; generalisasi F01/F02/F05 dibatasi (§20) |
| QC-02 ramah pemula | Ya | Contoh berjenjang, tabel penelusuran, diagram dengan deskripsi teks, miskonsepsi per pelajaran |
| QC-03 LO terukur | Ya | §3; 6 LO ↔ 6 kompetensi ↔ butir |
| QC-04 kesetaraan varian | Ya | §6; register matriks 6/6; concept s05 kedua varian kini memakai model abjad yang sama (F03) |
| QC-05 model vs kenyataan | Ya | §7 |
| QC-06 tumpang-tindih | Ya | §8; 0 jendela sama; 39 baris idiomatis (INFO, ditinjau); 8 perbaikan; dijalankan ulang setelah revisi §20 |
| QC-07 kunci dan aturan kredit | Ya | Kunci eksplisit; CE-S2/S3/S4/S5 `credit_rule`; TF-2 TP-B |
| QC-08 aritmetika | Ya | §4; validator dan generator |
| QC-09 fixture deterministik | Ya | Tanpa keacakan/waktu/berkas; generator `--check` 34/34 identik; waktu jalan tidak ditulis ke berkas; fixture bernilai membedakan model R01/R02/audit (§20) |
| QC-10 rubrik objektif | Ya | §5.1; MR-A; K1–K3 aturan mesin; K4 pilihan tunggal |
| QC-11 visibilitas | Ya | §8; D-36 HF-A |
| QC-12 durasi | Ya | §4; HA-A 480; ujian 33 menit |
| QC-13 cakupan kompetensi | Ya (anotasi penulis) | Matriks: 18/18 PASS, 0 OPEN, 0 GAP; kesetaraan 6/0. Setiap `kuat` didukung model yang dijalankan dan setiap `lemah` lab/proyek didukung program alternatif (`semantic.py`); anotasi tetap penilaian penyusun, bukan review independen (§15) |

## 11. Kepatuhan kontrak antarmodul KA-01–KA-10

| KA | Berlaku | Bukti |
|---|---|---|
| KA-01 | Ya | Subset W9–W12 (validator AST pada solusi acuan, `code`, blok pelajaran); `SENGAJA-SALAH` hanya untuk contoh error/tak berhenti; `KA-PRATINJAU` tidak dipakai (pratinjau capstone les-04 §7 tanpa blok kode) |
| KA-02 | Ya | Lab act-01/act-02: stdin per baris, `input()` tanpa prompt, normalisasi, Σ `t_ms` ≤ 3000, `case_description` tanpa nilai, solusi acuan + ≥ 3 contoh negatif per varian; tanpa float di keluaran yang diharapkan |
| KA-03 | Ya | Lab act-03 dan proyek: kode hanya definisi fungsi bertanda tangan tetap (`function_signature`); test membandingkan nilai kembali, tipe, dan urutan kunci dict (KA-03.2); `print` di dalam fungsi diabaikan pemeriksa (E12); tanpa `input`/`print` tingkat modul di solusi acuan |
| KA-04, KA-05 | Tidak | SQL/HTML/Git W13–W15 |
| KA-06, KA-07 | Tidak wajib di W12 | Jembatan W8/W6 sudah di W9–W11 |
| KA-08 | Ya | Tanpa `try`; error dinilai dari jenis + baris (`IndexError`, `NameError`, `KeyError`, `TypeError`); perulangan tak berhenti → `FAIL_TIMEOUT`; **KA-08.4**: validasi `isdigit` + `len` + rentang sebelum `int()` di dalam fungsi (lab act-03, proyek); domain ASCII |
| KA-09 | Ya | Glosarium keempat pelajaran memakai istilah kanonik (perulangan, fungsi, parameter, argumen, nilai kembali, penelusuran balik, awakutu (debugging), kasus uji, galat (error), kunci); validator |
| KA-10 | Ya (pemasok) | **KA-10.5** `if k in d` (teori s16, concept s05, lab act-03); **KA-10.8** `for` dan `def`/`return` dinilai (§17). Pratinjau capstone les-04 §7 hanya merujuk KA-10 (tanpa merumuskan ulang aturannya); kontrak KA-10.2 tidak diubah |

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
| CA-08 diagram punya deskripsi teks | Ya | 6 diagram (dg-w12-01–06) dengan `alt` dan `long_description` |
| CA-09 durasi HA-A 480 | Ya | §4 |
| CA-10 tanpa AI grading/tutor | Ya | Penilaian mesin deterministik |
| CA-11 review manusia dan penerimaan owner | **BELUM** | Menunggu review independen ChatGPT dan penerimaan owner |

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
- bahwa setiap fungsi proyek benar terhadap **semua** sifat domainnya
  secara terpisah: test `nilai_valid` langsung kini mencakup spasi + nol
  depan sah, panjang, batas atas, dan non-digit, tetapi batas inklusif
  `0`/`100` hanya diuji lewat `rekap_nilai` (c07). Fungsi `nilai_valid`
  yang menolak `100`, bila `rekap_nilai` memvalidasi sendiri tanpa
  memanggilnya, tidak tertangkap (L-1, §20.6);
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
| s06 penelusuran balik | teori s19 AB (baris `for` ≠ baris error) | proyek K1.c11 (F2) lemah |
| s06 penelusuran `print` | — (hanya concept AB) | — |
| s06 kasus uji | teori s20 AB (hanya kasus kunci membedakan) | proyek K1.c09–c10 lemah |

Hasil validator matriks: **18 PASS, 0 OPEN, 0 GAP**; register 6/0. Data
W09–W11 tidak diubah (diff matriks hanya paragraf status dan blok W12).

## 16. Penerapan temuan review W9–W11 dan FIX-01

| Temuan | Penerapan di W12 |
|---|---|
| W09-F02 (kedua varian menilai konsep yang sama) | Setiap klaim AB diperiksa per varian; s13 dan s16 dicatat hanya untuk varian yang terbukti |
| W10-F01 (domain `isdigit` ASCII) | Domain karakter ASCII di `module.yaml`, spec lab act-03, dan spec proyek |
| W11-F02 (keluaran benar ≠ bukti konstruksi) | Lab/proyek `lemah` sejak awal; `semantic.py` menjalankan model dan alternatif |
| W11-F03 (bukti dapat diulang) | `verification/` dengan generator `--check`, `run_all_w12.py`, README |
| W11-F05 / FIX-01 (batas panjang sebelum `int()`) | `len(...) <= L` sebelum `int()` di acuan act-03 (L = 3 / 7) dan proyek (L = 3); fixture **bernilai** membedakan solusi tanpa batas (act-03 c02, proyek c02/c07, nol di depan melebihi panjang domain) **dan** solusi yang menolak semua nol depan (act-03 c02, proyek c01/c08; R01); 5000 digit di test tidak dinilai |
| W11-F04 (ditunda ke INT) | Tidak disentuh (di luar lingkup) |

## 17. Bukti pemasok capstone (KA-10.8, KA-10.5, KA-03, KA-08.4)

| Kebutuhan capstone | Dinilai di | Bukti |
|---|---|---|
| `for` atas list/teks/`range` | teori s05–s08, concept s02, lab act-02/act-03, proyek K1.c05–c10 | kuat: teori s05/s06/s08/s17; lab/proyek lemah |
| `def`/`return` parameter posisi | teori s13–s15, s17, concept s04/s05, lab act-03, proyek K1.c01–c10, K4.q2 | kuat: teori s13/s14/s15/s17 |
| Akumulasi per kunci `if k in d` (KA-10.5) | teori s16, concept s05, lab act-03 | kuat: teori s16 AB; urutan sisipan: concept s05 AB |
| Validasi sebelum konversi di dalam fungsi (KA-08.4) | lab act-03, proyek K1.c01–c04, c07, K4.q1 | fixture bernilai membedakan solusi tanpa batas panjang (`xver_length.py`), tanpa `isdigit` (c04), dan yang menolak nol depan sah (`before_after.py`) |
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
| L-1 | Batas inklusif `0`/`100` `nilai_valid` hanya diuji lewat `rekap_nilai` (c07). Empat test Boolean langsung dipakai untuk sifat yang lebih rentan; fungsi yang salah di 0/100 dengan `rekap_nilai` yang memvalidasi sendiri tidak tertangkap | Dilaporkan; menambah test memerlukan perubahan jumlah fixture (dikunci) |
| L-2 | Audit mandiri tidak dapat membuktikan bahwa tidak ada model miskonsepsi lain | Klaim penyusun |
| L-3 | F06–F08 tidak diketahui isinya | Tidak diklaim selesai |
| L-4 | Runtime Android, O-04, LB-2, durasi pada pelajar, CA-11 | NOT VERIFIED / BELUM |
