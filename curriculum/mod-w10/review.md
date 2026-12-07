---
module_id: mod-w10
content_version: "1.3"   # TPL-17 minor: bukti koreksi FIX-01 dan status revisi (§19)
template: TPL-19, TPL-20
review_type: "Review dokumentasi: Claude untuk baseline CB-3.2 (Issue #66); Codex Contributor B untuk revisi FIX-01 (Issue #72)"
---

# W10 — Review Kualitas, Kesetaraan Varian, dan Bukti

## 1. Status (dibedakan tegas)

| Status | Nilai |
|---|---|
| Dokumentasi diproduksi | **YA** (CB-3.2) |
| Review mandiri penyusun | **YA** (dokumen ini) |
| Review independen (ChatGPT) | Baseline CB-3.2 direview pada PR #67; lihat jejak §17–18. Revisi FIX-01 menunggu review. |
| Diterima owner | Baseline CB-3.2 diterima (PR #67 merged, Issue #66 closed). Revisi FIX-01 menunggu penerimaan; status jangkar dicatat lewat tugas INT sesuai MA-P8. |
| Runtime Python aplikasi (O-04, LB-2) | **NOT VERIFIED**. Bukti historis CPython desktop 3.10.20, 3.11.18, 3.12.3 dan 3.13.18 berlaku untuk baseline. Verifikasi revisi FIX-01 memakai CPython desktop 3.12.14 (§19). |
| Durasi diuji dengan pelajar | **TIDAK** |

Acuan struktur: W1–W9 (W01-ACC–W09-ACC), kontrak antarmodul KA-01–KA-10
([CURRICULUM_INTERMODULE_CONTRACT.md](../../docs/CURRICULUM_INTERMODULE_CONTRACT.md)),
dan temuan review W09-F01–F04 (§15) serta W10-F01–F04 (§17, §18). Isi W10 tidak menyalin isi modul lain.

## 2. Inventaris (dihitung dari berkas)

| Bagian | Jumlah |
|---|---|
| Pelajaran / set latihan | 4 / 4 (40 + 40 + 35 + 35 = 150 menit) |
| Soal teori | **40** (20 slot × 2) |
| Soal concept | **12** (6 slot × 2) |
| Spesifikasi lab | **6** (3 aktivitas × 2 varian), `lab_kind: python`; 10 test per varian (3 + 4 + 3) |
| Mini-project | 1 (`spec.md` + `rubric.yaml`, `project_kind: python`, 5 test I/O, 5 negative example, 14 contoh evaluasi) |
| Remedial / review | 1 / 1 |
| Data cakupan QC-13 | 18 konsep wajib, 6 entri register kesetaraan, di `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` (pemilik Claude, I54:K-5); data W9 tidak diubah |

## 3. Tujuan belajar (6 LO ↔ 6 kompetensi ↔ 6 slot concept)

| LO | Kompetensi | Pelajaran | Teori | Lab | Proyek | Concept |
|---|---|---|---|---|---|---|
| LO1 tipe | `comp-w10-type-01` | les-01 | s01, s02, s03 | — | K1 (tipe teks/float/bool di keluaran) | s01 |
| LO2 konversi | `comp-w10-convert-01` | les-01, les-02 | s04, s05, s06 | act-02 | K1 | s02 |
| LO3 teks | `comp-w10-string-01` | les-02 | s07, s08, s09, s10 | act-01, act-02, act-03 | K1, K1.c06, K4.q1, K4.q2 | s03 |
| LO4 f-string | `comp-w10-fstring-01` | les-03 | s11, s12, s13 | act-01, act-02 | K1, K1.c07, K4.q4 | s04 |
| LO5 list | `comp-w10-list-01` | les-04 | s14, s15, s16, s17 | act-02, act-03 | K1, K4.q3 | s05 |
| LO6 dict | `comp-w10-dict-01` | les-04 | s18, s19, s20 | act-03 | K1, K4.q5 | s06 |

Topik PB-A W10 (D-32 §E.1): 1) tipe `int`/`float`/`str`/`bool`;
2) `type()`; 3) konversi lengkap dan kegagalannya (dibaca, tanpa
`try`); 4) teks: gabung, `len`, indeks, slicing, `upper`/`strip`/`split`/
`isdigit`; 5) f-string; 6) list: buat, indeks, slicing, `append`, `len`,
`in`; 7) dict: buat, ambil/ubah lewat kunci, `keys`/`values`. Semua tujuh
topik diajarkan dan dinilai. Subset KA-01 W9–W10 dipatuhi (validator AST):
tanpa `if`, perulangan, `==`/`<`/`not`, `round`, `import`, `try`, `None`.

## 4. Skor yang dapat dicapai, durasi, dan XP

| Komponen | Maks. dinyatakan | Dapat dicapai | Bukti |
|---|---|---|---|
| Teori | 56 | **56** | Kunci setiap slot ada di opsi / `accepted_answers` (validator); D1 8 × 2 + D2 8 × 3 + D3 4 × 4 |
| Lab | 100 | **100** | 30 + 40 + 30; solusi acuan setiap varian `PASS` di semua test (validator, CPython 3.10–3.13) |
| Proyek | 100 | **100** | Contoh E01 dihitung evaluator = 60 + 20 + 10 + 10 |
| Concept | 20 | **20** | 4 + 3 + 4 + 3 + 3 + 3; CE-S2 maks = jumlah kunci; CE-S3 maks = n − 1; CE-S4 k = 4 |

Durasi teori (rumus A.4, dihitung dari blueprint W10): format TF-1 10 ·
TF-2 3 · TF-3 4 · TF-4 2 · TF-5 1; kesulitan D1 8 · D2 8 · D3 4 (TP-B
40/40/20). S = 1650 detik → S_buffer = 1815 → standar ⌈1815/60⌉ + 2 =
**33 menit**; review 12; TA-B 50 (di luar 480). HA-A fase 3 (D-32):
M 150 · U 45 · L 150 · P 90 · C 30 · R 15 = 480; lab 3 × 50 menit.
XP = 305 (13 identitas). Σ `t_ms` per varian lab: 1800 / 2400 / 1800;
proyek 2000 (≤ 3000, KA-02.5).

Validator (`check_w09_w16.py --require 10`): hasil akhir dicatat di
deskripsi PR. Posisi kunci (TF-1/TF-4 tunggal, CE-S1, koreksi CE-S5)
`{a: 7, b: 7, c: 7, d: 7}`.

## 5. Verifikasi (CPython desktop, I54:K-4)

Generator penyusun (`gen_w10.py`, di luar repo) membangkitkan YAML
penilaian dan menjalankan **318 asersi** di CPython 3.13. Setiap kunci
**dan setiap pengecoh bernilai** diturunkan dengan menjalankan kode atau
model miskonsepsi eksplisit (mis. pengecoh slicing = model "indeks mulai 1"
dan "batas akhir ikut" yang dijalankan). Menjalankan ulang generator pada
HEAD tidak mengubah berkas apa pun. Lalu verifikasi **lintas versi** di
CPython 3.10.20, 3.11.18, 3.12.3, 3.13.18:

| Pemeriksaan | Kasus per versi | Hasil teramati (4 versi) |
|---|---|---|
| Solusi acuan lab (6 varian, 20 test) dan proyek (5 test) → `expected_stdout` (KA-02.3) | 25 | 100/100 PASS |
| Teori berkode: 16 varian dengan `code` (TF-3 ∈ `accepted_answers`; lainnya hasil identik antarversi), 8 opsi kode s12, 2 urutan kunci s13 | 26 | 104/104 |
| Stem program concept s04 (hasil identik antarversi) | 2 | 8/8 |
| `negative_examples` (6 varian lab × 3, proyek × 5) gagal ≥ 1 test | 23 pasangan | 92/92 |
| Semua blok `python` pelajaran (30 blok; error `SENGAJA-SALAH`: jenis + baris) dan klaim tabel pelajaran (tipe, konversi, `bool()` lengkap, `isdigit` termasuk batas domain, slicing termasuk batas `b - a`, tipe hasil metode, format, list, dict; W10-F01–F04) | 78 | 312/312 |
| Contoh remedial, contoh format spec lab, klaim spec proyek (termasuk W10-F01–F04 dan masukan di luar domain R-CONVERT 3) | 21 | 84/84 |
| Klaim les-03: tanda kutip sama di dalam f-string | 1 | `SyntaxError` di 3.10 dan 3.11; sah di 3.12 dan 3.13 (sesuai teks) |

Semua kode bernilai dan solusi acuan memakai **tanda kutip berbeda** di
dalam kurung kurawal f-string, sehingga sah di 3.10–3.13. Versi aplikasi
belum ditetapkan (O-04, KA-08.3).

### 5.1 Evaluator dokumentasi proyek (dihitung, bukan ditulis tangan)

| Contoh | Kasus | K1 | K2 | K3 | K4 | Total |
|---|---|---|---|---|---|---|
| E01 | Isian acuan | 60 | 20 | 10 | 10 | 100 |
| E02 | Bagian tidak di-strip | 50 | 20 | 10 | 10 | 90 |
| E03 | Bulan dengan `[4:6]` | 10 | 20 | 10 | 10 | 50 |
| E04 | Lupa `append` hobi baru | 10 | 20 | 10 | 10 | 50 |
| E05 | Tinggi tanpa `:.0f` | 10 | 20 | 10 | 10 | 50 |
| E06 | Bentuk setara `100 * tinggi` | 60 | 20 | 10 | 10 | 100 |
| E07 | F2 = `"07"` (bertanda kutip) | 60 | 20 | 5 | 10 | 95 |
| E08 | F2 = `7` | 55 | 20 | 10 | 10 | 95 |
| E09 | F3 = `3,14` | 60 | 20 | 5 | 10 | 95 |
| E10 | F3 = `3.1416` | 55 | 20 | 10 | 10 | 95 |
| E11 | Prompt di `input()` | 10 | 20 | 10 | 10 | 50 |
| E12 | Program kosong, isian lain benar | 10 | 14 | 10 | 10 | 44 |
| E13 | Semua isian kosong | 0 | 0 | 0 | 0 | 0 |
| E14 | K4 dua jawaban salah | 60 | 20 | 10 | 6 | 96 |

Prosedur: evaluator membaca test, kunci, dan aturan skor dari
`rubric.yaml`, menjalankan program contoh di CPython, lalu membandingkan
dengan harapan tangan: 14/14 cocok. Dua harapan tangan awal salah dan
dikoreksi setelah ditelusuri test per test: E02 semula 10, padahal hanya
test 2 yang memuat spasi sehingga hasilnya 50; E05 semula 40, padahal
semua tinggi tampil `.0` tanpa format sehingga hasilnya 10.

### 5.2 Fixture float dan keadilan

- Tinggi × 100 dengan `:.0f`: fixture `1.62, 1.7, 1.553, 1.8, 1.578`. Tidak
  ada yang berada di batas `.5`; asersi memeriksanya. `1.553 × 100 =
  155.29999999999998` tampil `155`. `1.578 × 100 = 157.79999999999998`
  tampil `158`, sedangkan pemotongan `int()` memberi `157` (test 5 dan
  negative example "dipotong dengan int()").
- Bentuk setara `tinggi * 100` dan `100 * tinggi` memberi tampilan sama di
  kelima fixture.
- Lab act-02 rata-rata `:.2f`: fixture menghasilkan `.33`, `.67`, dan `.00`,
  sehingga baik "tanpa format" maupun "pemotongan" gagal (negative example).
- Semua bilangan desimal di `expected_stdout` ≤ 3 angka desimal tanpa
  eksponen (validator KA-02.6).

## 6. Matriks kesetaraan varian (QC-04)

Register kesetaraan per slot concept ada di matriks (6/6 PASS, anotasi
penulis). Ringkasan teori:

| Butir | Konsep inti | vA ↔ vB |
|---|---|---|
| s01 | tipe literal | `"25"` (str) ↔ `25.0` (float); 4 opsi tipe identik |
| s02 | tipe hasil operasi | `10 / 2` ↔ `3 * 2.0` (keduanya float dengan pengecoh "int karena…") |
| s03 | memilih nilai bertipe tertentu | bool (True, False, hasil `in`) ↔ str (`"0"`, `'False'`, `str(12)`); 3 benar + 2 pengecoh tipe lain; posisi kunci berbeda |
| s04 | aturan `bool()` | `bool("0")` → True ↔ `bool(0.0)` → False; pengecoh identik jenisnya |
| s05 | `str()` untuk penggabungan | `"Umur: " + str(umur + 1)` ↔ `"Rp" + str(harga * 2)` |
| s06 | kapan `int()`/`float()` gagal | `int("4.5")` ↔ `int("12a")`; tiga opsi sah identik jenisnya |
| s07 | indeks 0 dan -1 | `PYTHON[2], [-1]` ↔ `MEDAN[2], [-1]` |
| s08 | slicing | `BANDUNG[1:4]` ↔ `SURABAYA[2:5]`; pengecoh 1-based, batas ikut, dari awal |
| s09 | strip/len/upper/split | `"  kopi susu  "` ↔ `" teh manis   "`; panjang mentah 13 di keduanya; pengecoh identik |
| s10 | metode menghasilkan teks baru | `strip` ↔ `upper`; 3 benar + 2 salah, satu tentang imutabilitas di keduanya |
| s11 | `:.Nf` | `12.5:.2f` ↔ `3:.1f` (bilangan bulat ditampilkan dengan desimal) |
| s12 | f-string yang benar | pengecoh tanpa `f`, tanpa format, tanpa kurung di keduanya |
| s13 | urutan program f-string | baca–baca–bentuk–cetak di keduanya |
| s14 | indeks list | `buah[1]` ↔ `warna[2]`; pengecoh 1-based, elemen lain, IndexError |
| s15 | append/len/in/indeks | `in` True dan `[-1]` ↔ `in` False dan `[0]`; pengecoh append diabaikan/di awal |
| s16 | split → indeks → konversi | `;` dan jumlah ↔ `,` dan kali |
| s17 | pernyataan list | 3 benar + 2 salah (indeks/append) di keduanya |
| s18 | akses dict | identik strukturnya |
| s19 | ubah/tambah dan urutan sisipan | tambah lalu ubah kunci pertama di keduanya; pengecoh identik |
| s20 | `in` pada kunci | kunci ada → True ↔ nilai (bukan kunci) → False; aturan yang sama |
| Lab act-01 | strip/upper/indeks/len/slicing | kartu nama ↔ label produk; test: terlihat, satu kata berspasi banyak, berspasi hanya di baris 2 |
| Lab act-02 | split/konversi/`:.2f`/isdigit | nilai siswa ↔ penjualan toko; test: terlihat, spasi di semua bagian + kode angka, rata-rata bulat, rata-rata < 1 + kode angka berspasi Kedua c02 juga memakai token bilangan enam digit dengan nol depan, tanda tambah, dan spasi tepi. |
| Lab act-03 | dict ubah/tambah, list append, `in` | mapel ↔ stok; test: ubah kunci kedua, ubah kunci pertama berspasi, tambah kunci baru Kedua c02 menguji format token enam digit yang sama. |

## 7. Model sederhana vs kenyataan (QC-05)

| Model W10 | Kenyataan | Tempat disebut |
|---|---|---|
| `<class 'int'>` dibaca "tipe int" | `class` adalah konsep pemrograman berorientasi objek | les-01 §2 |
| `isdigit()` memeriksa bentuk; periksa panjang dan domain sebelum `int()` | Sebagian digit Unicode ditolak `int()`. Deretan digit ASCII yang terlalu panjang dapat ditolak juga. Lab 2–3 membatasi token yang dikonversi pada 1–6 digit setelah `strip()`. | les-01 §6, PR #67 (§17 historis), FIX-01 (§19) |
| `strip()` membuang spasi | Juga membuang tab dan baris baru | les-02 §4 (disebut) |
| `int(teks)` menerima bilangan bulat dengan digit, tanda `-`/`+`, spasi tepi | Juga menerima garis bawah pemisah digit (`int("1_000")` = 1000); bentuk itu tidak dipakai di kursus | les-01 §5; review §18 |
| `:.Nf` membulatkan ke terdekat | Pembulatan mengikuti nilai biner tersimpan (mis. 2.675 → 2.67) | les-03 §3 |
| Dict mempertahankan urutan sisipan | Dijamin sejak Python 3.7; kursus memakai ≥ 3.10 | les-04 §2 |
| Lingkungan "jalankan program" | Runtime aplikasi O-04/LB-2 NOT VERIFIED | spec lab/proyek bagian Runtime; `module.yaml` status |

## 8. Tumpang-tindih dan visibilitas (QC-06, QC-11, VC-1–VC-5)

Pemindai tumpang-tindih (`qc06_w10.py`, di luar repo) membandingkan setiap
baris kode dan span kode pelajaran + remedial dengan **semua** YAML
bernilai. Hasil akhir (sebelum W10-F01): 8 hit, semuanya pola umum yang wajib diajarkan
(`<class 'int'>`, `<class 'float'>`, `<class 'str'>`,
`bagian = baris.split(";")`, `split(";")`, `isdigit()`, `bool("")`,
`print(nilai)`). Tinjauan semantik manual menemukan dan memperbaiki:

| Temuan | Tindakan |
|---|---|
| Contoh terbimbing les-04 (dua baris → dict + list riwayat + `append` + `in`) hampir menjadi templat lengkap lab act-03 | **Diganti** contoh jadwal piket (satu baris `hari=nama` menambah/memperbarui dict literal), tanpa list riwayat dan pencarian |
| Tabel `isdigit` les-01 memuat `"007"` → 7, fakta yang sama dengan concept s02 vB | **Diganti** `"0050"` → 50 |
| les-04 memakai `9 in stok` → False, angka dan aturan yang sama dengan teori s20 vB | **Diganti** `6 in stok` |
| les-02 mengajarkan slicing tanggal `[5:7]` (tanggal lain); F2 proyek menanyakan `"2024-07-15"[5:7]` | **Diterima** sebagai metode: data berbeda, F2 menuntut penerapan |

**Visibilitas.** `spec.md` lab dibangkitkan dari `checks.yaml` dan hanya
memuat test terlihat; test tersembunyi hanya dihitung jumlahnya (D-36 HF-A;
`case_description` tidak memuat stdin atau baris keluaran, validator).
Proyek: hanya test 1 terlihat; K4, kunci F2/F3, dan contoh evaluasi hanya
di `rubric.yaml` (D-34).

## 9. Matriks bukti per butir

Kolom 1–10: 1 kompetensi/LO · 2 akurasi akademik · 3 asumsi eksplisit ·
4 kunci benar dan tunggal · 5 pengecoh sah · 6 skor deterministik ·
7 maksimum tercapai · 8 kesetaraan varian · 9 umpan balik · 10 visibilitas.
**A** = validator; **S** = dihitung dengan menjalankan kode (CPython
3.10–3.13); **M** = dibaca manual penyusun. Review mandiri, bukan review
independen.

| Butir | Komp. | Format · D · poin | Kunci vA / vB | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-s01 | type-01 | TF-1 · D1 · 2 | `a` / `c` | A | M | M | A+S | S | A | A | M | A | A |
| T-s02 | type-01 | TF-1 · D2 · 3 | `b` / `d` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s03 | type-01 | TF-2 · D1 · 2 | `a,c,e` / `b,c,d` | A | M | M | A+S | S | A | A | M | A | A |
| T-s04 | convert-01 | TF-1 · D2 · 3 | `a` / `b` | A | M | M | A+S | S | A | A | M | A | A |
| T-s05 | convert-01 | TF-3 · D2 · 3 | `Umur: 17` / `Rp5000` | A | M | M | A+S | — | A | A | M | A | A |
| T-s06 | convert-01 | TF-1 · D3 · 4 | `c` / `b` | A | M | M | A+S | S | A | A | M | A | A |
| T-s07 | string-01 | TF-3 · D1 · 2 | `T N` / `D N` | A | M | M | A+S | — | A | A | M | A | A |
| T-s08 | string-01 | TF-1 · D2 · 3 | `b` / `d` | A | M | M | A+S | S | A | A | M | A | A |
| T-s09 | string-01 | TF-4 · D3 · 4 | `a` / `d` | A | M | M | A+S | S | A | A | M | A | A |
| T-s10 | string-01 | TF-2 · D2 · 3 | `a,b,d` / `a,c,d` | A | M | M | A+S | S | A | A | M | A | A |
| T-s11 | fstring-01 | TF-3 · D1 · 2 | `Harga: 12.50` / `Jarak 3.0 km` | A | M | M | A+S | — | A | A | M | A | A |
| T-s12 | fstring-01 | TF-1 · D2 · 3 | `a` / `c` | A | M | M | A+S | S | A | A | M | A | A |
| T-s13 | fstring-01 | TF-5 · D2 · 3 | `A,B,C,D` / `A,B,C,D` | A | M | M | A+S | — | A | A | M | A | A |
| T-s14 | list-01 | TF-1 · D1 · 2 | `b` / `d` | A | M | M | A+S | S | A | A | M | A | A |
| T-s15 | list-01 | TF-4 · D2 · 3 | `c` / `b` | A | M | M | A+S | S | A | A | M | A | A |
| T-s16 | list-01 | TF-3 · D3 · 4 | `155` / `7500` | A | M | M | A+S | — | A | A | M | A | A |
| T-s17 | list-01 | TF-2 · D1 · 2 | `a,b,d` / `a,c,e` | A | M | M | A+S | S | A | A | M | A | A |
| T-s18 | dict-01 | TF-1 · D1 · 2 | `c` / `a` | A | M | M | A+S | S | A | A | M | A | A |
| T-s19 | dict-01 | TF-1 · D3 · 4 | `b` / `d` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s20 | dict-01 | TF-1 · D1 · 2 | `a` / `c` | A | M | M | A+S | S | A | A | M | A | A |
| C-s01 | type-01 | CE-S4 · 4 | `YAML` / `YAML` | A | M | M | A+S | M | A | A | M | A | A |
| C-s02 | convert-01 | CE-S3 · 3 | `A,B,C,D` / `A,B,C,D` | A | M | M | A+S | — | A | A | M | A | A |
| C-s03 | string-01 | CE-S5 · 4 | baris 3, `c` / baris 3, `d` | A | M | M | A+S | S | A | A | M | A | A |
| C-s04 | fstring-01 | CE-S1 · 3 | `d` / `a` | A | M | M | A+S | M | A | A | M | A | A |
| C-s05 | list-01 | CE-S2 · 3 | `a,c,e` / `b,d,e` | A | M | M | A+S | M | A | A | M | A | A |
| C-s06 | dict-01 | CE-S2 · 3 | `a,c,e` / `b,d,e` | A | M | M | A+S | M | A | A | M | A | A |
| L-act-01.vA/vB | string, fstring, type | 3 test I/O | Σ 30 | A | M | M | A+S | — | A+S | A+S | M | A | A |
| L-act-02.vA/vB | convert, fstring, list | 4 test I/O | Σ 40 | A | M | M | A+S | — | A+S | A+S | M | A | A |
| L-act-03.vA/vB | dict, list, string | 3 test I/O | Σ 30 | A | M | M | A+S | — | A+S | A+S | M | A | A |
| P (spec+rubrik) | LO1–LO6 | MR-A | 14 contoh | A | M | M | S | — | A+S | A+S | — | A | A |
| les-01–les-04 + latihan | LO1–LO6 | Pelajaran | — | A | M+S | M | S | — | — | — | — | M | A+M |
| remedial | LO1–LO6 | TPL-14 | — | M | M+S | M | S | — | — | — | — | M | A+M |

Kolom 5 bertanda **S**: setiap pengecoh bernilai dibuktikan berbeda dari
keluaran CPython, dan bila mewakili miskonsepsi tertentu, dibuktikan sama
dengan keluaran model miskonsepsi itu.

## 10. QC-01–QC-13

| QC | Hasil | Bukti |
|---|---|---|
| QC-01 | PASS | §4; E01 = 100; solusi acuan lab PASS semua test |
| QC-02 | PASS | §5.1 (14/14 dihitung evaluator); §5 (318 asersi; lintas versi) |
| QC-03 | PASS | Proyek: meter → sentimeter (× 100) dengan tampilan `:.0f`; tidak ada konversi satuan dua arah yang dinilai di W10 selain ini; tidak ada rumus konversi baru |
| QC-04 | PASS (anotasi penulis) | §6; register kesetaraan 6/6 di matriks; setiap varian concept menilai **semua** konsep wajib slotnya (bukti elemen per varian di matriks) |
| QC-05 | PASS | §7 |
| QC-06 | PASS setelah perbaikan | §8 (3 tumpang-tindih semantik diperbaiki; 8 hit generik) |
| QC-07 | PASS | `spec.md` lab dibangkitkan dari `checks.yaml`; spec proyek ↔ rubrik (10 baris keluaran, 5 test, F2/F3, K1–K4) |
| QC-08 | PASS | Normalisasi stdout KA-02.3 tertulis di spec; F2/F3: `text_readable` vs `text_strict` dengan contoh E07–E10 |
| QC-09 | PASS | Validator (field TPL, ID unik, `item_version`, `test_index` 1..n) |
| QC-10 | PASS | Batas: spasi tepi berbeda-beda (act-01/02/03, proyek), rata-rata bulat dan < 1 (act-02), ubah kunci pertama vs tambah kunci (act-03), satu hobi, hobi ganda, tahun berhuruf, pembulatan ke atas `:.0f` (proyek) |
| QC-11 | PASS | §8 visibilitas |
| QC-12 | NOT APPLICABLE | Tidak ada satuan data (bit/byte) |
| QC-13 | PASS (bukti jalur; semantik = anotasi penulis) | Matriks: 18 konsep PASS (bukti (a)), 0 OPEN, 0 GAP; 6/6 kesetaraan PASS. Lokasi lab/proyek hanya `kuat` bila subset W10 tidak menyisakan jalan lain menuju keluaran benar (§15); tidak ada `independent_review` |

## 11. Kepatuhan kontrak antarmodul KA-01–KA-10

| KA | Berlaku di W10 | Bukti |
|---|---|---|
| KA-01 | Ya | Validator AST pada kode teori, solusi acuan, negative example, blok `python` pelajaran; topik W11+ hanya disebut sebagai pratinjau teks (perbandingan, `if`) tanpa kode |
| KA-02 | Ya | stdin per baris; `input()` tanpa prompt; normalisasi; Σ `t_ms` ≤ 3000; `case_description` tanpa nilai; solusi acuan + ≥ 3 negative example per varian lab dan 5 di proyek; float ≤ 3 desimal |
| KA-03 | Tidak | Fungsi buatan mulai W12 |
| KA-04, KA-05 | Tidak | SQL/HTML/Git W13–W15 |
| KA-06 | Ya | les-02 dan les-04 `bridges: [KA-06]`; tabel `A[1]` ↔ `a[0]`, `A[k]` ↔ `a[k - 1]`, `A[n]` ↔ `a[-1]` dengan contoh berdampingan (KA-06.2); butir bernilai tidak memakai notasi W8 (KA-06.3) |
| KA-07 | Ya | les-01 `bridges: [KA-07]`; tabel 1/BENAR → `True`, 0/SALAH → `False` (KA-07.1); jawaban Boolean memakai format TF/CE yang ada atau test kode (KA-07.3) |
| KA-08 | Ya | Error dibaca dari jenis dan baris. W10 memeriksa bentuk dan panjang token secara manual, dengan `isdigit()` terbatas pada bentuk. Lab 2–3 memakai batas 1–6 digit sebagai prasyarat setelah `strip()`. Validasi otomatis mulai W11. Bukti revisi pada CPython desktop 3.12.14 di §19. |
| KA-09 | Ya | Glosarium keempat pelajaran memakai istilah kanonik (validator) |
| KA-10 | Ya (pemasok) | §16: kesembilan topik KA-10.8 W10 dinilai dengan bukti kuat |

## 12. Regresi F-01–F-72 (penerapan pada modul baru)

| Temuan | Makna historis | Berlaku? | Metode | Hasil teramati |
|---|---|---|---|---|
| F-01–F-06 | Kebenaran fungsional, dependensi, batas skor | Berlaku | Test I/O per test; F2/F3 terhadap kunci; `depends_on`; tanpa gerbang nol global | E01–E14 dihitung |
| F-07–F-08 | Bukti per butir dan visibilitas | Berlaku | §9; pemindai QC-06 + tinjauan semantik | 3 tumpang-tindih diperbaiki |
| F-09–F-23 | Maksimum, normalisasi, kesetaraan, input rusak | Berlaku | Validator; KA-02.3; fixture spasi; program kosong → `FAIL_ERROR` | 56/100/100/20 |
| F-24–F-27 | Keamanan skill, bukti aktivasi | Berlaku (proses) | Tidak diubah | — |
| F-28–F-48 | Asumsi eksplisit, akurasi, kredit independen | Berlaku | Domain ASCII dan rentang per varian. Lab 2–3 mencantumkan batas panjang token bilangan bulat secara manual. `isdigit()` menguji bentuk saja; float pendekatan. | §19 |
| F-49–F-59 | Temuan asli yang dipulihkan | Berlaku | Semua bentuk setara diterima (test I/O, bukan struktur kode) | `100 * tinggi` = 100 (E06) |
| F-60–F-70 | Akurasi pelajaran, remedial, konsistensi | Berlaku | Semua contoh dijalankan di 4 versi | 312 + 84 pemeriksaan lulus |
| F-71–F-72 | Dependensi validitas, koleksi rusak | Berlaku | Isian kosong → hanya pemeriksaan terkait 0; formulir kosong (MR-6) | E12, E13 |

## 13. Batas penilaian objektif dan bukti reviewer

Penilaian otomatis membuktikan keluaran program pada fixture tertulis dan
jawaban pilihan/isian terhadap kunci. Struktur kode tidak dinilai (D-33
CR-2); tidak ada penilaian subjektif atau AI.

| Field | Isi |
|---|---|
| Reviewer / tanggal / basis | Claude (penyusun), 2026-12-06, `main` = `438a1db` |
| Alat verifikasi | `gen_w10.py`, `xver_w10.py`, `xver_graded_w10.py`, `xver_rem_w10.py`, `qc06_w10.py`, `labspec_w10.py` di scratchpad penyusun, **tidak** di-commit (konsisten dengan W5–W9). Validator resmi (`docs/validation/`) menjalankan solusi acuan dan subset di CPython desktop |
| Temuan terbuka | Tidak ada yang diketahui penyusun; butuh review independen dan penerimaan owner |
| Tetap NOT VERIFIED | O-04 (runtime Python aplikasi), LB-2; durasi dengan pelajar |

## 14. Data W9 dan W11–W12 di matriks

Blok W09 di `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` tidak diubah. Blok
W11 dan W12 tetap kosong (modul belum diproduksi). Ringkasan otomatis
ditulis ulang hanya dengan `build_matrix_w09_w16.py --write --matrix W09_W12
--agent Claude`.

## 15. Penerapan temuan review W09-F01–F04

| Temuan W9 | Penerapan di W10 |
|---|---|
| F01 definisi teknis tepat | `isdigit` didefinisikan tidak kosong **dan** semua karakter digit, menolak `-`, titik, spasi. Penerapan ini **belum lengkap** pada HEAD `4c3f06d`: definisi menyebut "digit 0–9" tanpa batas domain, sehingga keliru untuk karakter non-ASCII. Diperbaiki oleh W10-F01 (§17); `strip` hanya tepi; `:.Nf` = tepat N angka di belakang titik, bukan angka penting; `int()` memotong ke arah nol; slicing "sampai sebelum b" dengan model garis potong |
| F02/F03 kedua varian setara | Setiap varian concept menilai **semua** konsep wajib slotnya: CE-S4 s01 empat tipe di kedua varian; CE-S5 s03 baris salah menggabungkan dua miskonsepsi di kedua varian; CE-S1 s04 kunci memuat ketiga konsep; CE-S2 s05/s06 tiga pernyataan benar satu per konsep. Posisi kunci TF-2/CE-S2/CE-S4 diacak berbeda antarvarian |
| F04 keluaran benar ≠ bukti semantik | Setiap lokasi lab/proyek diaudit: adakah jalan lain di subset W10 menuju keluaran benar tanpa konsep itu? Bila ada, anotasinya `lemah`: `append` (list literal), slicing `[:3]`/`[5:7]` (gabungan indeks), `in` pada dict di lab (in pada list), `len` lab act-02 (selalu 5), urutan CE-S3 untuk "input() menghasilkan teks". Proyek test 5 ditambahkan agar `:.0f` dapat dibedakan dari `int()` |
| Anotasi mencerminkan bukti aktual | Setiap catatan `note` di matriks menyebut alasan `kuat`/`lemah` |
| TPL-17 | Semua butir baru `1.0`; perubahan selama produksi terjadi sebelum PR dibuka untuk review. Revisi review W10-F01 memakai `1.1` (§17) |

## 16. Bukti pemasok capstone (KA-10.8)

Setiap topik W10 yang dibutuhkan W16 dinilai di **kedua** varian
(teori/concept AB) **dan** dipakai secara produktif di lab/proyek. Kolom
"Kuat" hanya memuat lokasi yang menilai konsep itu secara semantik (bukan
sekadar keluaran benar); kolom "Produktif" dapat berisi lokasi `lemah`.

| Topik KA-10.8 | Bukti kuat (semua jalur) | Produktif (lab/proyek) |
|---|---|---|
| `split` | concept s05 AB (elemen a/d); teori s09 AB, s16 AB | lab act-02 (kuat: panjang bagian bervariasi), act-03; proyek (kuat) |
| `strip` | concept s02 AB (B sebelum C); teori s09 AB, s10 vA | lab act-01 (kuat), act-02 c02/c04 (kuat), act-03 (kunci berspasi); proyek |
| `isdigit` | concept s02 AB (pasangan C→D); teori s10 vB | Lab act-02 dan proyek K1.c04 membuktikan pemakaian `isdigit` untuk kode/tahun. Keduanya lemah sebagai bukti urutan sebelum konversi: teks itu tidak dikonversi. Item C pada s02 mengikat hasil pemeriksaan bentuk dan hitung panjang manual sebelum D. |
| `len` | concept s05 AB (elemen c/e); teori s09 AB, s15 AB, s17 AB | lab act-01 (kuat), act-03 (kuat: 2 vs 3 kunci); proyek (kuat: 2–4 hobi) |
| indeks/slicing teks | concept s03 AB (kedua konsep di baris salah); teori s07 AB, s08 AB | lab act-01 (indeks kuat, slicing lemah); proyek (indeks kuat, slicing lemah); K4.q2 |
| dict | concept s06 AB (akses, ubah/tambah, `in`); teori s18 AB, s19 AB, s20 AB | lab act-03 (kuat untuk ubah/tambah dan urutan sisipan); proyek (urutan kunci); K4.q5 |
| list | concept s05 AB; teori s14 AB, s15 AB, s17 AB | lab act-03 (riwayat), act-02 (hasil split); proyek (list hobi) |
| `append` | concept s05 AB (elemen e/b); teori s15 AB; K4.q3 | lab act-03 dan proyek (lemah: ada jalan lain) |
| f-string (+ `:.Nf`) | concept s04 AB (ketiga konsep di kunci); teori s11 AB, s12 AB | lab act-02 `:.2f` (kuat); proyek K1.c05 `:.0f` (kuat: 158 vs `int()` 157); K4.q4 |

Pola capstone yang **diajarkan dan dinilai** di W10 (tanpa memakai
konstruksi W11/W12): memecah baris dengan `split(";")` → `strip` setiap
bagian → slicing tanggal `YYYY-MM-DD` (`[:4]`, `[5:7]`, indeks 4 = `-`) →
`isdigit` sebelum konversi (di W10 sebagai pemeriksaan manual, dalam domain
masukan ASCII) → dict dengan urutan sisipan → f-string. Fungsi, kondisi,
dan perulangan yang melengkapi capstone tetap tugas W11–W12 (KA-10.8);
validasi otomatis dengan `if` diajarkan di W11.

## 17. Tindak lanjut review independen ChatGPT PR #67 (HEAD `4c3f06d`): W10-F01

Catatan historis sebelum FIX-01. Penjelasan dan pembuktian terkini tentang batas panjang ada di §19.

**Temuan.** `isdigit()` bernilai `True` tidak selalu menjamin `int()`
berhasil: `"²".isdigit()` bernilai `True`, tetapi `int("²")` menghasilkan
`ValueError`.

**Verifikasi sebelum bertindak (dijalankan, bukan diasumsikan).** CPython
3.10.20, 3.11.18, 3.12.3, 3.13.18:

| Teks | `isdigit()` | `int()` |
|---|---|---|
| `"²"` (U+00B2) | `True` | `ValueError` |
| `"15²"` | `True` | `ValueError` |
| `"①"` (U+2460) | `True` | `ValueError` |
| `"٣"` (U+0663), `"３"` (U+FF13) | `True` | `3` |
| Semua karakter ASCII (0–127) | `True` hanya untuk `0`–`9` | berhasil untuk teks tidak kosong berisi `0`–`9` |

Di keempat versi, 128 karakter Unicode bernilai `True` untuk `isdigit()`
tetapi bukan digit desimal yang diterima `int()`. **Temuan DITERIMA.**
Definisi les-01 §6 ("setiap karakternya digit 0–9") dan klaim tanpa syarat
"periksa dengan isdigit sebelum int() agar konversi tidak gagal" keliru
untuk masukan non-ASCII. Penerapan W09-F01 (definisi tepat) di §15 belum
lengkap untuk `isdigit`.

**Kontrak yang dipertahankan.** KA-08.4 (pemeriksaan sebelum konversi
dengan `isdigit` agar konversi tidak gagal) tetap. Batas domain ASCII
adalah syarat yang membuat KA-08.4 benar, bukan perubahan aturannya.
D-32 (tanpa percabangan, perulangan, atau exception di W10), D-33 (brief
dan MR-A), D-39 (10) (`required_concepts` concept s02 **tidak** diubah),
dan KA-01: tidak ada metode atau sintaks baru (`isdecimal`, `isascii`,
`try`, `if` tidak dipakai). `"²"` hanya muncul sebagai literal teks di
penjelasan.

### 17.1 Audit dan tindakan per lokasi

| Lokasi | Sebelum | Tindakan | Versi (TPL-17) |
|---|---|---|---|
| les-01 §6 | "setiap karakternya digit 0–9" (tanpa batas) | Definisi "digit menurut Python; untuk ASCII hanya 0–9". Subbagian baru **Batas domain** (tabel `"²"`, `"15²"` → `True` / `ValueError`) dan **Pemeriksaan manual dan validasi otomatis** (tabel: W10 menampilkan hasil, W11 `if` memilih langkah; `int()` tetap dijalankan bila dipanggil). Contoh terbimbing langkah 2–3, tujuan 5, dua miskonsepsi baru, cek pemahaman (3), ringkasan, glosarium (karakter ASCII, pemeriksaan manual, validasi otomatis), deskripsi diagram dg-w10-02 | 1.1 |
| les-02 tabel metode | "semua karakternya digit" | Ditambah "(untuk ASCII hanya 0–9; batas di pelajaran 1 §6)" | 1.1 |
| concept s02 vA/vB | Umpan balik: "agar konversi tidak gagal (KA-08.4)" tanpa syarat | Kalimat domain yang **identik** di kedua varian ditambahkan. Stem, item, kunci, poin, dan `required_concepts` **tidak** berubah. Item C ("`"42"`/`"007"` … aman dikonversi") benar karena teksnya ASCII | butir 1.1, berkas 1.1 |
| teori s10 vB | `"kopi".isdigit()` → `False` | Benar, tidak diubah | 1.0 |
| lab act-01..03 `checks.yaml` | `io_contract` tanpa domain karakter | Ditambah domain karakter ASCII; test, fixture, poin tidak berubah | 1.1 |
| lab act-01..03 `spec.md` (dibangkitkan) | Tanpa domain karakter | Paragraf domain ASCII + contoh `²`; act-02 "Ingat": baris `kode berupa angka` adalah pemeriksaan manual, `int()` hanya pada nilai yang dijamin domain | 1.1 |
| proyek `spec.md` | Tahun "mungkin bukan angka" | Domain karakter ASCII; tahun salah ketik berupa huruf (`20O4`); keluaran "digit 0–9"; instruksi 2: pemeriksaan manual, tanpa `int()` pada tahun | 1.1 |
| proyek `rubric.yaml` | Fixture ASCII | Tidak diubah (generator memastikan semua stdin ASCII) | 1.0 |
| remedial R-CONVERT | "Urutan aman" tanpa syarat | Syarat ASCII, contoh `²`, pemeriksaan manual vs validasi otomatis, kesalahan umum baru | 1.1 |
| `module.yaml` | LO2 dan `io_contract` tanpa domain | LO2 "… sebelum konversi untuk masukan dalam domain ASCII (digit 0–9)"; `io_contract` menyatakan domain, contoh `²`, dan pemeriksaan manual vs validasi otomatis | 1.1 |
| Matriks W09_W12, concept "isdigit() diperiksa sebelum int() …" | lab act-02, proyek K1.c04 `kuat` | Diturunkan ke **`lemah`**: keduanya hanya menampilkan hasil `isdigit` (pemeriksaan manual). Tanpa `if`, lulus test tidak membuktikan pemeriksaan sebelum konversi. Konsep tetap PASS (a) lewat concept s02 AB (C sebelum D) | — |
| Matriks, kesetaraan s02 | `competency_core` tanpa domain | Ditambah "(domain masukan ASCII, digit 0–9)"; perbandingan mencatat kalimat domain identik di kedua varian | — |
| review.md §7, §11 KA-08, §12, §15, §16 | Klaim tanpa batas domain | Dikoreksi; §15 mencatat penerapan W09-F01 belum lengkap | 1.1 |

**Kesetaraan varian.** Perubahan concept s02 identik di vA dan vB (satu
kalimat domain yang sama). Struktur, poin, dan kunci tidak berubah, sehingga
kesetaraan D-39 (1)–(2) tetap.

**QC-06.** Pemindai kini memberi 10 hit (sebelumnya 8). Dua hit baru,
`"²".isdigit()` dan `int("²")`, berasal dari pelajaran/remedial dan
**umpan balik** concept s02. Umpan balik hanya tampil setelah dinilai dan
tidak ada soal bernilai yang menanyakan `²`, jadi tidak ada jawaban yang
bocor.

**Bukti.** Generator penyusun menambah 6 asersi W10-F01 (324 lulus,
deterministik):

- fakta `"²"` dan `"15²"`;
- digit ASCII menurut `isdigit()` hanya `0`–`9`;
- semua 54 baris stdin lab dan proyek hanya karakter ASCII;
- 46 token fixture yang lolos `strip` + `isdigit` berhasil `int()`.

Lintas versi: pelajaran 288/288 dan remedial/spec 68/68 lulus. Hasil
pengujian bernilai (solusi acuan, kunci, negative example) tidak berubah.

**Risiko lintas modul (rekomendasi, bukan perubahan).** Capstone W16
(KA-10.2) memakai "`menit` angka menurut `isdigit` dan nilainya > 0", lalu
mengonversi. Bila W16 kelak menerima masukan non-ASCII, `int()` dapat gagal
walau `isdigit()` bernilai `True`. W16 di luar lingkup reservasi #66, jadi
yang dicatat di sini hanya rekomendasi kepada owner: domain masukan W16
dinyatakan ASCII. KA-10 dan berkas Codex tidak diubah.

## 18. Tindak lanjut review independen ChatGPT PR #67 (HEAD `a029917`): W10-F02–F04 dan W10-F01 lanjutan

Catatan historis sebelum FIX-01. Koreksi domain token bilangan bulat dan interpretasi hasil digit ada di §19.

Semua klaim di bawah dijalankan di CPython 3.10.20, 3.11.18, 3.12.3,
3.13.18 sebelum ditulis. Batas KA-01 tetap: tidak ada sintaks atau metode
baru. Contoh hanya memakai literal, slicing, `bool()`, `type()`, dan
metode W10. Kunci, poin, test, fixture, dan `required_concepts` tidak
berubah.

### 18.1 Disposisi per temuan

| Temuan | Disposisi | Bukti teramati | Tindakan |
|---|---|---|---|
| **W10-F02** `bool()` hanya `False` untuk nol dan teks kosong | **DITERIMA, diperbaiki** | `bool([])`, `bool({})`, `bool({}.keys())`, `bool({}.values())`, `bool(False)`, `bool(0.0)` → `False`; `bool([0])`, `bool({"a": 0})`, `bool("False")` → `True` | Remedial R-CONVERT: daftar lengkap nilai nol/kosong di subset W10 (`False`, `0`, `0.0`, `""`, `[]`, `{}`, `keys()`/`values()` dict kosong); isi tidak dibaca. les-01: baris tabel `bool(list atau dict)`, paragraf "aturan lengkap", ringkasan. les-04: baris "Kosong?" di tabel operasi list, ringkasan list/dict. Teori s04 vA/vB sudah membatasi per tipe ("dari teks", "dari bilangan"), jadi benar dan tidak diubah |
| **W10-F03** slicing `[a:b]` = `b - a` karakter tanpa syarat | **DITERIMA, diperbaiki** | `"abc"[0:10]` → `"abc"` (3); `"abc"[2:1]` → `""`; `"abc"[5:9]` → `""`; `"abc"[1:10]` → `"bc"`; `kata[-3:] == kata[5:]` | Remedial R-STRING: syarat `0 <= a <= b <= len(teks)`, contoh di luar syarat, kesalahan umum, latihan 4 baru (`k[4:20]` berisi 6 karakter, bukan 16). les-02 §3: syarat rumus, tabel "Batas rumus `b - a`", indeks negatif = `len + indeks`, `kata[5:20]` "3 karakter, bukan 15", miskonsepsi baru, cek pemahaman (syarat + `"abc"[1:10]`), ringkasan. Teori s08 dan concept s03 hanya memakai batas di dalam teks (BANDUNG[1:4], SURABAYA[2:5], MALANG[1:4], SEMARANG[2:5]), jadi benar dan tidak diubah |
| **W10-F04** "metode menghasilkan teks baru" | **DITERIMA, diperbaiki** | `type(upper())` = `type(strip())` = `str`; `type(split())` = `list`; `type(isdigit())` = `bool` | Dibedakan dua hal: **tipe hasil** (str/list/bool) dan **imutabilitas** (tidak ada metode yang mengubah teks asli). Remedial R-STRING; les-02: tujuan 4, kolom tipe di tabel metode, subbagian "metode menghasilkan nilai baru" dengan tabel tipe hasil, miskonsepsi, ringkasan, glosarium *immutable*. Teori s10 vA/vB `explanation` (sebelumnya "Metode teks menghasilkan teks baru", bertentangan dengan opsi vB `isdigit()` → `False`) dan s09 vA/vB `explanation` ("`upper()` mengubah ke huruf besar" → "menghasilkan teks baru berhuruf besar (`bersih` tetap)"). les-04 tabel teks vs list hanya membahas `upper()`, jadi benar |
| **W10-F01 lanjutan** latihan R-CONVERT 3 | **DITERIMA, diperbaiki** | Masukan `tiga` → baris 2 mencetak `angka: False`, baris 3 `ValueError` | Soal kini menyatakan **domain**: bilangan bulat tidak negatif dengan digit ASCII 0–9, mungkin dengan spasi tepi. Pembahasan menjelaskan bahwa baris 2 hanya pemeriksaan manual, bukan validasi otomatis; `int()` aman karena domain, bukan karena hasil dicetak; masukan di luar domain tetap `ValueError`; memilih langkah memakai `if` (W11) |

### 18.2 Audit horizontal (seluruh W10)

Dipindai: semua pelajaran, latihan, cek pemahaman, glosarium, deskripsi
diagram, remedial, butir teori dan concept (stem, opsi, kunci, rasional,
penjelasan, umpan balik), spec dan `checks.yaml` lab, spec dan rubrik
proyek, `module.yaml`, serta matriks. Pola yang dicari: definisi `bool()`;
rumus/jumlah karakter slicing; "teks baru"/"metode menghasilkan";
konversi tanpa jaminan domain; dan klaim mutlak ("hanya", "selalu",
"tidak pernah", "pasti").

| Lokasi | Temuan audit | Tindakan |
|---|---|---|
| les-03 contoh terbimbing (`float(input())`, `int(input())`) | Sejenis F01 lanjutan: konversi masukan tanpa menyebut jaminan domain | Langkah 2 menyatakan domain soal menjamin bentuk masukan; program W10 tidak memeriksanya otomatis (`ValueError` di luar domain). les-03 `1.1` |
| les-01 tabel konversi, remedial R-CONVERT, teori s06 vB `explanation` | "`int(teks)` hanya untuk digit (boleh `-`)": klaim mutlak yang tidak lengkap; `int("+5")` = 5 | Ditambah tanda `+`; "hanya" dihapus. Garis bawah (`1_000`) dicatat di §7 sebagai penyederhanaan model. Teori s06 vB `1.1` (vA tetap `1.0`) |
| les-02 "Indeks terbesar selalu `len(teks) - 1`" | Tidak berlaku untuk teks kosong (`""[0]` → `IndexError`) | "Untuk teks yang tidak kosong …; teks kosong tidak punya indeks yang sah" |
| Remedial R-CONVERT latihan 1(e) `bool(0.0)` | QC-06 bawaan sejak awal: fakta yang sama dengan teori s04 vB, padahal remedial dipelajari sebelum attempt varian lain | Diganti `bool(0 * 2.5)` (tetap `False`, menuntut penerapan). Contoh `bool("0")` (= teori s04 vA) di les-01/remedial diganti `bool("False")` |
| les-04 "Slicing … tidak pernah IndexError"; lab act-01 `[:3]` (domain kota/kategori minimal 3 huruf); proyek `[:4]`, `[5:7]` (tanggal 10 karakter) | Berada di dalam syarat `b - a` | Tidak diubah |
| Teori s01 opsi "`bool` hanya `True` dan `False`", s20 "`in` tidak pernah KeyError", s19 "KeyError hanya saat membaca", s02 "`/` selalu float", les-01 "`str()` selalu berhasil", "`input()` selalu teks" | Benar di subset W10 (dijalankan) | Tidak diubah |
| Matriks W09_W12 | Tidak ada konsep, catatan, atau entri kesetaraan yang memuat ketiga klaim | Tidak diubah; anotasi `kuat`/`lemah` tetap |

### 18.3 Versi (TPL-17)

Semua perubahan adalah klarifikasi: kunci, poin, stem, opsi, dan test
tidak berubah, sehingga versi naik minor.

| Berkas | Versi |
|---|---|
| les-01, les-02, remedial | `1.1` → `1.2` |
| les-03, les-04 | `1.0` → `1.1` |
| Teori s09 (vA/vB), s10 (vA/vB) | butir dan berkas `1.1` |
| Teori s06 | vB dan berkas `1.1`; vA tetap `1.0` |
| review.md | `1.2` |

`module.yaml`, concept, lab, proyek, dan matriks tidak berubah. `item_id`
tetap (XI-6).

### 18.4 Bukti

- Generator penyusun: 328 asersi lulus. Asersi baru membuktikan `bool()`
  list/dict, batas `b - a`, tipe hasil metode, dan tanda `+` pada `int()`.
  Regenerasi deterministik hanya mengubah teori s06/s09/s10.
- Lintas versi: pelajaran 312/312, remedial/spec 84/84 (termasuk masukan di
  luar domain R-CONVERT 3), butir bernilai 53 kasus × 4 identik, negative
  example 92/92.
- QC-06: 10 hit, tetap generik atau berasal dari umpan balik pascanilai
  (§17). Dua tumpang-tindih bawaan di remedial diperbaiki (lihat 18.2).

## 19. Bukti koreksi FIX-01 (Issue #72)

**Prasyarat owner.** Pada Lab 2–3, setiap token bilangan bulat yang akan
dikonversi memuat 1–6 digit ASCII setelah `strip()`. Nol depan dihitung.
Tanda tunggal yang sah tidak dihitung. Nilai ulangan tetap 0–100,
penjualan tetap 0–1000, dan Lab 3 mempertahankan domain numerik bilangan
bulat selain batas representasi enam digit yang baru. Kode Lab 2,
tahun proyek, dan domain Lab 1 tetap mengikuti spesifikasi masing-masing.
Program W10 tidak diminta memvalidasi panjang secara otomatis.

**Sebelum.** CPython 3.12.14 desktop dengan mode `-I` menjalankan
`isdigit()` pada deretan 5.000 digit ASCII dengan hasil `True`. `int()`
menghasilkan `ValueError`. Pada kedua varian Lab 2, token sepanjang
5.000 digit dapat mewakili 90 dengan nol di depan. Ini memenuhi rentang
nilai lama, tetapi solusi acuan gagal. Lab 3 juga gagal pada token
panjang yang tidak dikecualikan oleh domain lama.

**Sesudah.** Batas aktif dan default CPython 3.12.14 sama-sama 4.300,
tanpa mengubah konfigurasi. Audit berikut memisahkan hasil konversi
desktop dari aturan masuk domain W10.

| Uji token | Hasil desktop sesudah strip | Domain bentuk/panjang W10 |
|---|---|---|
| Digit biasa, nol, nilai batas 100/1000, 5 dan 6 digit, nol di depan, spasi tepi | `int()` berhasil | Di dalam bila rentang varian terpenuhi |
| Tanda + atau - yang sah | `isdigit()` pada token bertanda False; `int()` berhasil | Tanda tidak dihitung; tanda minus dengan nilai negatif tetap di luar rentang Lab 2 |
| Tujuh digit dengan nol depan | `isdigit()` True; `int()` berhasil | Di luar domain |
| Kosong, spasi tengah, huruf, tanda saja atau ganda | `int()` menghasilkan `ValueError` | Di luar domain |
| Superskrip ² | `isdigit()` True; `int()` menghasilkan `ValueError` | Di luar domain ASCII |
| 4.299 dan 4.300 digit | `isdigit()` True; `int()` berhasil | Di luar domain |
| 4.301 dan 5.000 digit | `isdigit()` True; `int()` menghasilkan `ValueError` | Di luar domain |

22 kasus token dan 60 klasifikasi untuk empat varian Lab 2–3 lulus
sesuai ekspektasi. Evaluator desktop menjalankan 20/20 fixture lab
produksi, 22/22 eksekusi tambahan dengan masukan dalam domain dan
8/8 kontrol luar domain dengan hasil yang diprediksi. Pembuktian
kegagalan lama dan keberhasilan konversi tujuh digit adalah diagnostik.
Keduanya tidak dimasukkan ke penilaian produksi.

**Penilaian.** Keempat fixture c02 Lab 2–3 memakai token enam digit,
nol depan, tanda sah dan spasi tepi. Nilai numerik, stdout, solusi
acuan, ID cek, indeks, poin, visibilitas dan t_ms tetap. Concept s02
mengubah isi bernilai pada C, sehingga kedua varian dan berkas menjadi
versi 2.0 menurut TPL-17. C memeriksa bentuk dan panjang secara manual;
D mengonversi. Kunci A→B→C→D, empat ID, aturan CE-S3 dan maksimum 3
poin tetap. Perbandingan 24 permutasi untuk masing-masing varian
menghasilkan kredit identik sebelum dan sesudah. Soal teori dan
rubrik proyek tetap karena contoh konkretnya benar. Proyek hanya
menampilkan hasil `isdigit()` pada tahun.

**QC-13.** 18 konsep PASS, 0 OPEN, 0 GAP dan 6 kesetaraan PASS pada
pemeriksaan dokumentasi. Baris s02 tetap menggunakan elemen C/D pada
kedua varian. Bukti alternatif Lab 2/proyek tetap lemah untuk urutan
pra-konversi. Data matriks W9, W11 dan W12 identik dengan basis baru.
Isi W10 tetap 480 menit, 40 butir teori, 12 butir konsep serta bobot
komponen dan anggaran eksekusi yang sama. Review independen revisi
FIX-01, uji dengan pelajar, dan runtime Android belum dilakukan.
