---
module_id: mod-w09
content_version: "1.1"
template: TPL-19, TPL-20
review_type: "Review dokumentasi oleh penyusun (Claude), 2026-12-06, CB-3.1 (Issue #56); audit ulang setelah integrasi main (INT-04, CB-4.1 W13); tindak lanjut review independen ChatGPT PR #59 (W09-F01–F04, §15). Belum diterima owner"
---

# W9 — Review Kualitas, Kesetaraan Varian, dan Bukti

## 1. Status (dibedakan tegas)

| Status | Nilai |
|---|---|
| Dokumentasi diproduksi | **YA** (CB-3.1) |
| Review mandiri penyusun | **YA** (dokumen ini) |
| Review independen (ChatGPT) | **BELUM** |
| Diterima owner | **BELUM** (penerimaan dicatat tugas INT jangkar, MULTI_AGENT_PROTOCOL MA-P8) |
| Runtime Python aplikasi (O-04, LB-2) | **NOT VERIFIED**. Kunci, fixture, dan contoh hanya diverifikasi di **CPython desktop** 3.10.20, 3.11.18, 3.12.3, 3.13.18 (I54:K-4), bukan runtime Android |
| Durasi diuji dengan pelajar | **TIDAK** |

Acuan struktur: W1–W8 (W01-ACC–W08-ACC) dan kontrak antarmodul KA-01–KA-10
([CURRICULUM_INTERMODULE_CONTRACT.md](../../docs/CURRICULUM_INTERMODULE_CONTRACT.md)).
Isi W9 tidak menyalin isi modul lain.

## 2. Inventaris (dihitung dari berkas)

| Bagian | Jumlah |
|---|---|
| Pelajaran / set latihan | 4 / 4 (40 + 35 + 40 + 35 = 150 menit) |
| Soal teori | **40** (20 slot × 2) |
| Soal concept | **12** (6 slot × 2) |
| Spesifikasi lab | **6** (3 aktivitas × 2 varian), `lab_kind: python`; 20 test per pasang varian (3 + 4 + 3 per varian) |
| Mini-project | 1 (`spec.md` + `rubric.yaml`, `project_kind: python`, 5 test I/O, 14 contoh evaluasi) |
| Remedial / review | 1 / 1 |
| Data cakupan QC-13 | 18 konsep wajib, 6 entri register kesetaraan, di `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` (pemilik Claude, I54:K-5) |

## 3. Tujuan belajar (6 LO ↔ 6 kompetensi ↔ 6 slot concept)

| LO | Kompetensi | Pelajaran | Teori | Lab | Proyek | Concept |
|---|---|---|---|---|---|---|
| LO1 | `comp-w09-program-01` | les-01 (les-04) | s01, s02, s03 | act-03.c01–c03 | K4.q5 | s01 |
| LO2 | `comp-w09-print-01` | les-01 | s04, s05, s06 | act-01.c01–c03 | K1.c01–c05, K4.q4 | s02 |
| LO3 | `comp-w09-arith-01` | les-02 | s07, s08, s09, s10 | act-01, act-02 | K1.c01–c06, K4.q2, K4.q3 | s03 |
| LO4 | `comp-w09-var-01` | les-03 | s11, s12, s13 | act-02.c01–c04 | K1.c01–c05 | s04 |
| LO5 | `comp-w09-input-01` | les-03 | s14, s15, s16, s17 | act-02, act-03 | K1.c01–c05, K4.q1 | s05 |
| LO6 | `comp-w09-error-01` | les-04 | s18, s19, s20 | act-03.c01–c03 | — | s06 |

Topik PB-A W9 (D-32): program dan interpreter, `print`, string dan
komentar, aritmetika dan prioritas, variabel, `input` dan konversi,
membaca error. Subset Python KA-01 dipatuhi (validator AST); tidak ada
percabangan, perulangan, fungsi buatan, f-string, `round()`, `import`,
atau `try`/`except`.

## 4. Skor yang dapat dicapai, durasi, dan XP

| Komponen | Maks. dinyatakan | Dapat dicapai | Bukti |
|---|---|---|---|
| Teori | 56 | **56** | Kunci setiap slot ada di opsi / `accepted_answers` (validator); D1 8 × 2 + D2 8 × 3 + D3 4 × 4 = 16 + 24 + 16 |
| Lab | 100 | **100** | 30 + 40 + 30; solusi acuan setiap varian `PASS` di semua test (validator, CPython 3.10–3.13) |
| Proyek | 100 | **100** | Contoh E01 dihitung evaluator = 60 + 20 + 10 + 10 |
| Concept | 20 | **20** | 3 + 4 + 4 + 3 + 3 + 3; CE-S2 maks = jumlah kunci; CE-S3 maks = n − 1 |

Durasi teori (rumus A.4, dihitung dari blueprint W9): format
TF-1 10 · TF-2 3 · TF-3 4 · TF-4 2 · TF-5 1; kesulitan D1 8 · D2 8 · D3 4
(TP-B 40/40/20). S = 10·45 + 3·75 + 4·60 + 2·90 + 1·75 + 8·30 + 4·60 =
**1650 detik** → S_buffer = ⌈1650 × 11/10⌉ = 1815 → standar
⌈1815/60⌉ + 2 = **33 menit**; review = 45 − 33 = 12; TA-B = ⌈33 × 3/2⌉ =
50 (di luar 480). Alokasi HA-A fase 3 (D-32): M 150 · U 45 · L 150 ·
P 90 · C 30 · R 15 = 480; lab 3 × 50 menit. XP = 305 (13 identitas,
katalog sama dengan W1–W8).

Σ `t_ms` per varian lab: act-01 1800, act-02 2400, act-03 1800; proyek 2000
(semua ≤ 3000, KA-02.5).

Validator (`check_w09_w16.py --require 09`, setelah audit ulang §14):
status **PASS**; posisi kunci (TF-1/TF-4 tunggal, CE-S1, koreksi CE-S5)
`{a: 7, b: 7, c: 7, d: 7}`; cakupan QC-13 PASS 18 · OPEN 0 · GAP 0;
kesetaraan PASS 6 · OPEN 0. Keluaran lengkap tercatat di deskripsi PR.

## 5. Verifikasi (CPython desktop, I54:K-4)

Kunci dihitung dengan **menjalankan** kode, bukan ditulis tangan. Generator
penyusun (`gen_w09.py`, di luar repo) membangkitkan YAML penilaian dan
menjalankan **181 asersi** di CPython 3.13 (keluaran: `ASERSI LULUS: 181`; 171 sebelum §15).
Menjalankan ulang generator pada HEAD tidak mengubah satu berkas pun
(determinisme). Lalu verifikasi **lintas versi** dijalankan di empat
interpreter CPython (3.10.20, 3.11.18, 3.12.3, 3.13.18):

| Pemeriksaan | Kasus per versi | Hasil teramati (4 versi) |
|---|---|---|
| Solusi acuan lab (6 varian, 20 test) dan proyek (5 test) → `expected_stdout` setelah normalisasi KA-02.3 | 25 | 100/100 PASS |
| Teori s20 (10 opsi): `compile()` → `SyntaxError` tepat pada opsi kunci | 10 | 40/40 |
| Teori berisi kode (s03, s04, s05, s06, s07, s09, s10, s12, s16, s19 + varian): TF-3 ∈ `accepted_answers`; butir lain hasil identik antarversi (jenis error, nomor baris, keluaran) | 24 | 96/96 |
| Concept s03 (setiap baris, setiap opsi koreksi) dan s04 (penelusuran stem), §15 | 12 | 48/48 |
| `negative_examples` (6 varian lab × 2, proyek × 3) gagal ≥ 1 test | 15 pasangan | 60/60 |
| Semua blok `python` pelajaran (30 blok, termasuk contoh `SENGAJA-SALAH`: jenis error + nomor baris + keluaran sebelum error) dan klaim di tabel pelajaran (`SyntaxError` per penyebab, `ValueError` per teks, prioritas, jenis hasil, *floor division*) | 89 | 356/356 |
| Contoh remedial, contoh format spec lab, kunci F2/F3 proyek | 26 | 104/104 |

Temuan lintas versi yang dipakai dalam teks: untuk kurung yang tidak
ditutup, Python 3.10–3.13 melaporkan **baris tempat kurung dibuka**
(pelajaran 4 §3, latihan les-04 no. 3, remedial R-PROG). Tanda `^` dan
kalimat saran berbeda antarversi; konten hanya menilai jenis error dan
nomor baris (KA-08.2). Frasa spesifik versi tidak muncul di butir bernilai
(validator).

### 5.1 Evaluator dokumentasi proyek (dihitung, bukan ditulis tangan)

| Contoh | Kasus | K1 | K2 | K3 | K4 | Total |
|---|---|---|---|---|---|---|
| E01 | Isian acuan | 60 | 20 | 10 | 10 | 100 |
| E02 | Program memakai `int(input())` | 10 | 20 | 10 | 10 | 50 |
| E03 | Rumus Fahrenheit `celsius * 1.8 + 32` (setara) | 60 | 20 | 10 | 10 | 100 |
| E04 | Sentimeter = km × 100 (faktor salah) | 20 | 20 | 10 | 10 | 60 |
| E05 | Prompt di `input()` | 10 | 20 | 10 | 10 | 50 |
| E06 | F2 = `100.000` (titik ribuan) | 60 | 20 | 5 | 10 | 95 |
| E07 | F3 = `77` | 60 | 20 | 5 | 10 | 95 |
| E08 | F3 = `77,0` | 60 | 20 | 5 | 10 | 95 |
| E09 | F2 = `1000` (faktor km→m) | 55 | 20 | 10 | 10 | 95 |
| E10 | F3 kosong | 55 | 13 | 5 | 10 | 83 |
| E11 | Program kosong, isian lain benar | 10 | 14 | 10 | 10 | 44 |
| E12 | Semua isian kosong | 0 | 0 | 0 | 0 | 0 |
| E13 | Fahrenheit tanpa `+ 32` | 10 | 20 | 10 | 10 | 50 |
| E14 | Label keluaran `metre:` | 10 | 20 | 10 | 10 | 50 |

Prosedur: evaluator membaca test, kunci, dan aturan skor dari
`rubric.yaml`, menjalankan program contoh di CPython, lalu membandingkan
dengan harapan yang dihitung tangan lebih dulu: 14/14 cocok. Tiga harapan
tangan awal (E02, E04, E13) semula salah dan dikoreksi setelah ditelusuri
ulang test per test; evaluator K3 semula memeriksa nilai, bukan bentuk,
dan dikoreksi menjadi pemeriksaan bentuk saja (MR-A K3).

### 5.2 Keadilan rumus setara (R-A)

Karena W9 belum mengajarkan pembulatan tampilan, fixture dipilih agar rumus
yang setara secara matematis menghasilkan keluaran **identik**:

| Lokasi | Rumus setara yang diuji | Hasil |
|---|---|---|
| Proyek Fahrenheit | 8 bentuk (`c * 9 / 5 + 32`, `c * 1.8 + 32`, `9 * c / 5 + 32`, `(c * 9) / 5 + 32`, `c / 5 * 9 + 32`, `32 + 1.8 * c`, `(9 / 5) * c + 32`, `c * (9 / 5) + 32`) | identik di 5 fixture |
| Proyek sentimeter | 4 bentuk (`km * 100000`, `km * 1000 * 100` = acuan `meter * 100`, `100000 * km`, `km * 100 * 1000`) | identik di 5 fixture |
| Lab act-02 rata-rata | 4 bentuk (`(a + b + c + d) / 4`, `a / 4 + b / 4 + c / 4 + d / 4`, `(a + b + c + d) * 0.25`, `0.25 * (a + b + c + d)`) | identik di 6 fixture (3 per varian, selain kasus nilai sama) |
| Lab act-03 vA keliling | 4 bentuk (`2 * (p + l)`, `2 * p + 2 * l`, `p + l + p + l`, `(p + l) * 2`) | identik di 3 fixture |

Diperiksa oleh asersi generator di CPython 3.13 (aritmetika `float` IEEE 754
sama di 3.10–3.13).

Fixture suhu 37 **ditolak**: `37 * 9 / 5 + 32` = `98.6` tetapi
`37 * 1.8 + 32` = `98.60000000000001` (R-A; `rubric.yaml`
`solution_analysis`). Semua bilangan desimal pada `expected_stdout` ≤ 3
angka desimal tanpa eksponen (validator KA-02.6).

## 6. Matriks kesetaraan varian (QC-04)

Register kesetaraan per slot concept (status PASS, anotasi penulis) ada di
matriks cakupan. Ringkasan per butir:

| Butir | Konsep wajib | Bukti kesetaraan vA ↔ vB |
|---|---|---|
| s01–s03 | peran interpreter; ciri program; berhenti di error | tugas interpreter vs urutan eksekusi; 3 pernyataan benar dari 5; `NameError` di baris 4 vs baris 3 (keluaran sebelum error) |
| s04–s06 | komentar; print dua argumen; string literal vs ekspresi | komentar seluruh baris dan akhir baris vs komentar menonaktifkan `print`; `"Nilai", 7 + 2` vs `"Jumlah:", 10 - 4`; dua baris kutip/tanpa kutip, urutan dibalik |
| s07–s10 | `//`; `%`; prioritas; `/ // %` sekaligus | 17//5 vs 23//4; 17%5 vs 20%6; `2 + 3 * 4 ** 2` vs `(2 + 3) * 2 ** 3` (dua tingkat prioritas di kedua varian); 7,2 vs 9,4 |
| s11–s13 | `=` sebagai pemberian nilai (KA-06); penelusuran; urutan baris | notasi W8 → Python vs arti `=`; tiga pemberian nilai dengan penggantian; 4 baris baca–baca–hitung–cetak |
| s14–s17 | `input()` teks; konversi; float × int; `ValueError` | jenis hasil vs konsekuensi; 2 baris benar dari 5; `a * b + 1` vs `p / 2 + q` (keduanya float); `int("7.5")` vs `float("3,5")` |
| s18–s20 | arti pesan; baris + jenis; `SyntaxError` | `NameError` vs `ValueError` (keduanya dicakup AB oleh s03/s17 untuk cakupan); baris 3 `NameError` vs baris 2 `ValueError`; 3 dari 5 opsi `SyntaxError` |
| Concept s01–s06 | per slot (matriks) | struktur dan jumlah elemen sama; s03 dan s04 ditulis ulang agar kedua varian menilai semua konsep wajib slot (§15, W09-F02/F03); lihat register kesetaraan |
| Lab act-01 | `//`, `%`, format keluaran | kelompok peserta vs kotak telur; test: terlihat biasa, sisa nol, yang dibagi < pembagi |
| Lab act-02 | variabel, total, rata-rata float | nilai tugas vs harga; test: biasa, semua sama, rata-rata < 1, rata-rata x.5 |
| Lab act-03 | awakutu (`SyntaxError` → `NameError` → `int`→`float`) | persegi panjang vs belanja buah; tiga kesalahan jenis yang sama, urutan kemunculan sama (`SyntaxError` dulu); test desimal tersembunyi di kedua varian |

## 7. Model sederhana vs kenyataan (QC-05)

| Model W9 | Kenyataan | Tempat disebut |
|---|---|---|
| "Satu pernyataan = satu baris" | Python mengizinkan pernyataan multi-baris dan beberapa pernyataan per baris; di W9 tidak dipakai | les-01 §2 |
| Variabel sebagai "nama yang menyimpan nilai" | Nama Python merujuk objek; perbedaan baru penting untuk list (W10) | les-03 §1 ("menyimpan (menunjuk)") |
| `//` dan `%` hanya dengan operand tidak negatif | Pembulatan ke bawah untuk bilangan negatif (`-7 // 2` = `-4`) | les-02 §2 catatan lanjutan |
| `float` "sederhana" di test | `float` biner adalah pendekatan (`0.1 + 0.2`) | les-02 §3; spec lab/proyek (runtime) |
| Pesan error sebagai jenis + nomor baris | Teks lengkap, tanda `^`, dan saran berbeda antarversi | les-01 §2, les-04 §2 (KA-08.2) |
| Lingkungan "jalankan program" | Runtime aplikasi O-04/LB-2 NOT VERIFIED | spec lab/proyek bagian Runtime; `module.yaml` status |

## 8. Tumpang-tindih dan visibilitas (QC-06, QC-11, VC-1–VC-5)

Pemindai tumpang-tindih (`qc06_w09.py`, di luar repo): mengumpulkan setiap
baris kode dan span kode dari pelajaran dan remedial, lalu dari **semua**
YAML bernilai (stem, kode, opsi, elemen, stdin, kode awal, solusi acuan),
dan melaporkan yang sama persis (≥ 8 karakter, bukan pola generik).

| Putaran | Hit | Tindakan |
|---|---|---|
| Tinjauan manual awal | `17 % 5` dan `17 // 5` (teori s07/s08 vA), `23 // 4` (s07 vB), `print("halo)` (s20 vA), `print("ok"` (concept s06 vB), nama `totl` (s18 vA, lab act-03 vB), `hraga` (mirip s03 `hrga`), latihan "Mulai/kota/Selesai" (pola s03 vA), variabel `p`/`q` (s12 vB), `kotak = telur / 6` (tema lab act-01 vB) | **Diperbaiki**: diganti 19/4, 31/4, `print("pagi)`, `print("siap"`, `rerta`, `dikson`, "Pesanan diterima/menu", `u`/`v`, `rak = buku / 25` |
| Pemindai putaran 1 | 14 | **Diperbaiki** 12: `print("2 + 3")` (s06 vA) → `print("6 + 1")`; `total = 0` (s11 vB) → `jumlah = 0`; contoh `harga*jumlah`/`print("total:", total)` (s13 vB, lab) → tiket/penonton/pendapatan; `luas ← p × l`/`print(luas)` (s13 vA) → `volume`; `int("tiga")` (concept s06 vB) → `int("sepuluh")`; `y = x + 1` (s12 vA) → `y = x + 2`; `print(skor)` (s03 vB) → `print(poin)`; `print("selesai")` (s03 vA) → `print("tamat")`; latihan urutan remedial `luas = panjang * lebar` (s13 vA, lab act-03 vA) → luas segitiga; `x = x + 1` remedial (concept s04 vB) → `k = k + 1` |
| Pemindai putaran 2 | 2 | **Diterima**: `int(input())` dan `float(input())` adalah pola dasar LO5 yang wajib diajarkan; tidak membuka jawaban butir mana pun |

Kemiripan yang diterima sebagai metode (bukan jawaban): pelajaran
mengajarkan bahwa `NameError` menghentikan program setelah baris
sebelumnya berjalan (s03 menuntut menerapkannya pada program lain);
`=` menyimpan nilai (KA-06.1 mewajibkan pengajarannya; s11 menuntut
memilih penulisan/arti dengan pengecoh `==` dan `5 = n`); `int("7.5")`
dan `float("3,5")` tidak muncul di pelajaran (contoh pelajaran: `"4.0"`,
`"1,25"`, `"4.200"`).

**Visibilitas.** `spec.md` lab dibangkitkan dari `checks.yaml` dan hanya
memuat test **terlihat** (masukan + keluaran); test tersembunyi hanya
dihitung jumlahnya, tanpa `case_description`, masukan, atau keluaran
(D-36 HF-A). Proyek: hanya test 1 yang terlihat; soal K4, kunci F2/F3,
dan contoh evaluasi hanya di `rubric.yaml`. `starter_code` act-03 sengaja
ditampilkan (program yang harus diperbaiki). Kunci dan pembahasan butir
bernilai hanya di YAML penilai (D-34).

## 9. Matriks bukti per butir

Kolom 1–10: 1 kompetensi/LO · 2 akurasi akademik · 3 asumsi eksplisit ·
4 kunci benar dan tunggal · 5 pengecoh sah · 6 skor deterministik ·
7 maksimum tercapai · 8 kesetaraan varian · 9 umpan balik · 10 visibilitas.
**A** = diperiksa otomatis (validator); **S** = dihitung dengan menjalankan
kode di CPython 3.10–3.13; **M** = dibaca manual penyusun; — = tidak
berlaku. Ini review mandiri, bukan review independen.

| Butir | Komp. | Format · D · poin | Kunci vA / vB | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-s01 | program-01 | TF-1 · D1 · 2 | `a` / `c` | A | M | M | A | A+M | A | A | M | A | A |
| T-s02 | program-01 | TF-2 · D1 · 2 | `a,b,c` / `a,c,d` | A | M | M | A | A+M | A | A | M | A | A |
| T-s03 | program-01 | TF-1 · D2 · 3 | `d` / `b` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s04 | print-01 | TF-1 · D1 · 2 | `b` / `d` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s05 | print-01 | TF-3 · D1 · 2 | `Nilai 9` / `Jumlah: 6` | A | M | M | A+S | — | A | A | M | A | A |
| T-s06 | print-01 | TF-1 · D2 · 3 | `c` / `a` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s07 | arith-01 | TF-3 · D1 · 2 | `3` / `5` | A | M | M | A+S | — | A | A | M | A | A |
| T-s08 | arith-01 | TF-1 · D1 · 2 | `b` / `d` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s09 | arith-01 | TF-3 · D2 · 3 | `50` / `40` | A | M | M | A+S | — | A | A | M | A | A |
| T-s10 | arith-01 | TF-4 · D3 · 4 | `a` / `c` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s11 | var-01 | TF-1 · D1 · 2 | `c` / `b` | A | M | M | A | A+M | A | A | M | A | A |
| T-s12 | var-01 | TF-4 · D2 · 3 | `d` / `a` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s13 | var-01 | TF-5 · D2 · 3 | `A,B,C,D` / `A,B,C,D` | A | M | M | A+S | — | A | A | M | A | A |
| T-s14 | input-01 | TF-1 · D2 · 3 | `b` / `c` | A | M | M | A | A+M | A | A | M | A | A |
| T-s15 | input-01 | TF-2 · D2 · 3 | `a,c` / `a,d` | A | M | M | A | A+M | A | A | M | A | A |
| T-s16 | input-01 | TF-3 · D3 · 4 | `11.0` / `4.0` | A | M | M | A+S | — | A | A | M | A | A |
| T-s17 | input-01 | TF-1 · D2 · 3 | `c` / `a` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s18 | error-01 | TF-1 · D1 · 2 | `a` / `d` | A | M | M | A | A+M | A | A | M | A | A |
| T-s19 | error-01 | TF-1 · D3 · 4 | `b` / `d` | A | M | M | A+S | A+M | A | A | M | A | A |
| T-s20 | error-01 | TF-2 · D3 · 4 | `b,c,e` / `a,d,e` | A | M | M | A+S | A+M | A | A | M | A | A |
| C-s01 | program-01 | CE-S3 · 3 | `A,B,C,D` / `A,B,C,D` | A | M | M | A+M | M | A | A | M | A | A |
| C-s02 | print-01 | CE-S4 · 4 | `YAML` / `YAML` | A | M | M | A+M | M | A | A | M | A | A |
| C-s03 | arith-01 | CE-S5 · 4 (v2.0) | baris 3, `a` / baris 3, `d` | A | M | M | A+S | A+S | A | A | M | A | A |
| C-s04 | var-01 | CE-S1 · 3 (v2.0) | `b` / `c` | A | M | M | A+S | M | A | A | M | A | A |
| C-s05 | input-01 | CE-S2 · 3 | `a,c,d` / `b,c,e` | A | M | M | A+S | M | A | A | M | A | A |
| C-s06 | error-01 | CE-S2 · 3 | `a,c,e` / `a,b,d` | A | M | M | A+S | M | A | A | M | A | A |
| L-act-01.vA/vB | arith-01, input-01, print-01 | 3 test I/O | Σ 30 | A | M | M | A+S | — | A+S | A+S | M | A | A |
| L-act-02.vA/vB | arith-01, var-01, input-01 | 4 test I/O | Σ 40 | A | M | M | A+S | — | A+S | A+S | M | A | A |
| L-act-03.vA/vB | error-01, program-01, input-01 | 3 test I/O + kode awal | Σ 30 | A | M | M | A+S | — | A+S | A+S | M | A | A |
| P (spec+rubrik) | LO1–LO5 | MR-A | 14 contoh | A | M | M | S | — | A+S | A+S | — | A | A |
| les-01–les-04 + latihan | LO1–LO6 | Pelajaran | — | A | M+S | M | S | — | — | — | — | M | A+M |
| remedial | LO1–LO6 | TPL-14 | — | M | M+S | M | S | — | — | — | — | M | A+M |

## 10. QC-01–QC-13

| QC | Hasil | Bukti |
|---|---|---|
| QC-01 | PASS | §4; E01 = 100; solusi acuan lab PASS semua test |
| QC-02 | PASS | §5.1 (14/14 dihitung evaluator); §5 (181 asersi; lintas versi) |
| QC-03 | PASS | Proyek: km → m → cm (dua tingkat, besar → kecil); K4.q3 cm → km (kecil → besar, dibagi 100000); remedial R-ARITH: jam ↔ detik, kg ↔ g, m ↔ mm dengan contoh bolak-balik |
| QC-04 | PASS (anotasi penulis) | §6; register kesetaraan 6/6 di matriks; setiap varian concept menilai **semua** konsep wajib slotnya (§15.2, setelah W09-F02/F03) |
| QC-05 | PASS | §7 |
| QC-06 | PASS setelah perbaikan | §8 (14 → 2 hit, keduanya pola dasar yang wajib diajarkan) |
| QC-07 | PASS | `spec.md` lab dibangkitkan dari `checks.yaml` (domain, format keluaran, test terlihat, poin, `t_ms`); spec proyek ↔ rubrik (5 test, F2/F3, K1–K4) |
| QC-08 | PASS | Normalisasi stdout KA-02.3 (spasi akhir/baris kosong akhir diabaikan; spasi tengah, huruf, tanda baca signifikan) tertulis di spec; F2/F3: `number_readable` vs `number_strict` dengan contoh E06–E08 |
| QC-09 | PASS | Validator (field TPL, ID unik, `item_version`, `test_index` 1..n) |
| QC-10 | PASS | Batas: sisa nol dan yang dibagi < pembagi (act-01), semua nilai sama dan rata-rata < 1 (act-02), desimal < 1 (act-03), jarak/suhu nol dan suhu negatif (proyek) |
| QC-11 | PASS | §8 visibilitas |
| QC-12 | NOT APPLICABLE | Tidak ada satuan data (bit/byte) di W9 |
| QC-13 | PASS (bukti jalur; semantik = anotasi penulis) | Matriks W09_W12: 18 konsep PASS (semua bukti (a): slot concept AB atau lokasi teori/lab/proyek AB beranotasi `kuat`), 0 OPEN, 0 GAP; 6/6 register kesetaraan PASS. Setelah W09-F02/F03 setiap konsep wajib dinilai di **kedua** varian slot concept-nya (§15.2), dan lokasi teori AB `kuat` menjadi bukti tambahan. Lab hanya `kuat` bila keluaran benar tidak mungkin tanpa konsep itu (W09-F04). Tidak ada `independent_review` |

## 11. Kepatuhan kontrak antarmodul KA-01–KA-10

| KA | Berlaku di W9 | Bukti |
|---|---|---|
| KA-01 | Ya | Validator AST pada kode teori, solusi acuan, negative example, dan blok `python` pelajaran (kecuali `SENGAJA-SALAH`/`KA-PRATINJAU`) |
| KA-02 | Ya | stdin per baris; `input()` tanpa prompt di semua kode bernilai; normalisasi; Σ `t_ms` ≤ 3000; `case_description` tanpa stdin/keluaran; solusi acuan + ≥ 1 negative example per varian; float ≤ 3 desimal (R-A) |
| KA-03 | Tidak | Tanpa fungsi buatan (mulai W10) |
| KA-04, KA-05 | Tidak | SQL/HTML/Git di W13–W15 |
| KA-06 | Ya | les-03 `bridges: [KA-06]`; tabel `←` ↔ `=` dan penegasan `=` bukan perbandingan (KA-06.1) |
| KA-07 | Tidak | Boolean mulai W10 |
| KA-08 | Ya | Tanpa `try`; error dinilai dari jenis + nomor baris; frasa spesifik versi tidak dinilai; konten benar di CPython 3.10–3.13 |
| KA-09 | Ya | Glosarium keempat pelajaran memakai istilah kanonik (validator) |
| KA-10 | Tidak langsung | Antarmuka capstone dimulai W10; W9 mengajarkan `input`/konversi/keluaran yang dipakai W16 |

## 12. Regresi F-01–F-72 (penerapan pada modul baru)

Makna dan disposisi historis tidak diubah; tabel ini hanya mencatat
penerapannya pada W9.

| Temuan | Makna historis | Berlaku? | Artefak | Metode | Hasil teramati | Batas |
|---|---|---|---|---|---|---|
| F-01–F-06 | Kebenaran fungsional, dependensi, batas skor | Berlaku | `project/rubric.yaml` | Test I/O dinilai per test; F2/F3 terhadap kunci (bukan program); `depends_on` eksplisit; tanpa gerbang nol global | E01–E14 dihitung evaluator | Evaluator dokumentasi |
| F-07–F-08 | Bukti per butir dan visibilitas | Berlaku | pelajaran, spec | §9; pemindai QC-06 + tinjauan konteks (§8) | 14 → 2 hit | Konteks dinilai manual |
| F-09–F-23 | Maksimum, satuan, normalisasi, kesetaraan, validasi deterministik, input rusak | Berlaku | semua komponen | Validator; normalisasi KA-02.3; rumus setara (§5.2); program kosong → `FAIL_ERROR` | Maksimum 56/100/100/20 | Kesetaraan dinilai manual |
| F-24–F-27 | Keamanan skill, bukti aktivasi jujur | Berlaku (proses) | `.claude/` | Tidak diubah | Tidak ada perubahan | — |
| F-28–F-48 | Asumsi eksplisit, akurasi, kredit independen | Berlaku | stem, spec, rubrik | Domain masukan tertulis per varian; float pendekatan dijelaskan | Fixture 37 ditolak (R-A) | — |
| F-49–F-59 | Temuan asli yang dipulihkan | Berlaku | proyek, act-03 | Semua jawaban sah diterima (rumus setara); asumsi skenario eksplisit | 8 + 4 + 4 + 4 rumus setara identik | — |
| F-60–F-70 | Akurasi pelajaran, remedial, konsistensi | Berlaku | `remedial.md`, pelajaran | Semua contoh dijalankan di 4 versi CPython; VA-1–VA-6 disebut | 348 + 100 pemeriksaan lulus | — |
| F-71 | Dependensi validitas eksplisit | Berlaku | `rubric.yaml` | Isian kosong → hanya pemeriksaan terkait 0 | E10, E11 | — |
| F-72 | Koleksi rusak dan kredit independen | Berlaku | `rubric.yaml` | Formulir kosong (MR-6) | E12 = 0 | — |

## 13. Batas penilaian objektif dan bukti reviewer

Penilaian otomatis membuktikan keluaran program pada fixture tertulis
(test I/O, KA-02) dan jawaban pilihan/isian terhadap kunci. Struktur kode,
gaya, dan komentar tidak dinilai (D-33 CR-2); tidak ada penilaian
subjektif atau AI.

| Field | Isi |
|---|---|
| Reviewer / tanggal / basis | Claude (penyusun), 2026-12-06; produksi di atas `main` = `7f01f2a`; audit ulang di atas `main` = `6313d08` (INT-04 `483ed84`, CB-4.1 W13) |
| Alat verifikasi | `gen_w09.py`, `xver_w09.py`, `xver_graded.py`, `xver_rem.py`, `qc06_w09.py`, `labspec_w09.py` di scratchpad penyusun, **tidak** di-commit (konsisten dengan W5–W8; validator resmi tetap `docs/validation/`). Reviewer dapat mengulang bukti inti dengan validator resmi, yang menjalankan solusi acuan di CPython desktop |
| Temuan terbuka | Tidak ada yang diketahui penyusun; butuh review independen dan penerimaan owner |
| Tetap NOT VERIFIED | O-04 (runtime Python aplikasi), LB-2; durasi dengan pelajar |

Metrik CB-3.1 (perkiraan): checkpoint 4 commit + review; restart worker 1;
temuan tinjauan mandiri yang benar: 22 tumpang-tindih (QC-06; 10 manual + 12 pemindai) dan 2 bug
evaluator proyek (K3 nilai vs bentuk; harapan tangan E02/E04/E13) sebelum
commit; audit ulang menemukan 6 koreksi (§14). TOKEN USAGE: **NOT MEASURABLE**.

## 14. Integrasi main dan audit ulang (setelah INT-04)

Blocker B-1 (asersi baseline `test_w09_w16.py` yang mengunci keadaan
"tanpa modul W9–W16") diselesaikan owner lewat INT-04 (PR #61, merge
`483ed84`, Issue #60). `main` terbaru `6313d08` (CB-4.1 W13, PR #58)
digabung ke branch dengan merge biasa (`875359e`), tanpa konflik; diff
terhadap `main` tetap hanya `curriculum/mod-w09/` dan
`docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md`. Validator dan konten W13 tidak
diubah.

Audit ulang menyeluruh: seluruh 40 butir teori dan 12 butir concept dibaca
ulang dari YAML; lab, rubrik, fixture, dan kunci dijalankan ulang di CPython
3.10–3.13 (§5: 348 + 236 + 60 + 100 pemeriksaan, 0 gagal); pemindai QC-06
diulang (2 hit generik); anotasi semantik QC-13 ditinjau ulang satu per
satu. Temuan dan koreksi:

| ID | Lokasi | Temuan | Koreksi |
|---|---|---|---|
| A-01 | les-03 §1 dan miskonsepsi | `==` disebut "dipelajari di minggu berikutnya" (= W10); subset KA-01 menempatkan `Eq` di W11 (`topic_contract.yaml` weeks.11) | Diganti "W11" |
| A-02 | teori s20 vA `explanation` | Tidak menjelaskan opsi kunci e (`print(x y)`) | Penjelasan menyebut b, c, dan e |
| A-03 | teori s01 vA rasional pengecoh d | "Python di aplikasi berjalan offline" mengklaim perilaku runtime aplikasi (O-04 NOT VERIFIED) | Diganti pernyataan umum tanpa klaim runtime |
| A-04 | concept s01 vA/vB stem | "dijalankan di aplikasi" mengklaim lingkungan runtime aplikasi | Diganti "dijalankan" |
| A-05 | matriks, s04 "nilai lama diganti nilai baru" | Kunci concept vB hanya menyiratkan penggantian | `concept_variants: A`; konsep tetap PASS (a) lewat teori s12 AB `kuat` |
| A-06 | matriks, s05 "konversi gagal dengan ValueError" | Lab act-03 c02–c03 dapat diselesaikan dari domain tanpa memahami `ValueError` | Lokasi lab diturunkan ke `semantic: lemah`; konsep tetap PASS (a) lewat concept AB dan teori s17 AB `kuat` |

A-02–A-04 adalah klarifikasi teks (kunci, poin, dan test tidak berubah);
`item_version` semula tetap `1.0` (dikoreksi di §15: TPL-17 diterapkan, 1.1). Generator penyusun
diperbarui dengan koreksi yang sama, lalu dijalankan ulang: 171 asersi lulus
dan keluarannya identik dengan berkas yang di-commit. Kunci, fixture, rubrik,
dan kesetaraan varian lain tidak memerlukan koreksi.

## 15. Tindak lanjut review independen ChatGPT PR #59 (HEAD `1a6a0ed`)

Kontrak yang diverifikasi lebih dulu (LOCKED/owner): **D-39** (1) setiap
varian dalam satu slot menilai kompetensi inti yang sama, (2) setara
kesulitan, bobot, dan waktu, (3) setiap konsep wajib dinilai di setiap
jalur sah, (4) boleh lewat komponen wajib lain, (10) konsep wajib tidak
didefinisikan ulang; **VA-1** (kompetensi, format, kesulitan, poin sama);
**QC-04** (varian setara menilai konsep wajib yang setara); **QC-13**
(bukti jalur dan bukti semantik dicatat terpisah); **TPL-17** (klarifikasi
→ minor, isi soal/kunci → mayor). `required_concepts` tidak diubah (D-39 (10)).

### 15.1 Disposisi per temuan

| Temuan | Disposisi | Bukti dan tindakan |
|---|---|---|
| **W09-F01** `//` sebagai *floor division* | **DITERIMA, diperbaiki** | Teori s10 vA/vB: rasional pengecoh "`//` membuang bagian desimal" dan penjelasan "hasil bagi bulat" diganti definisi pembulatan ke bawah (⌊7/2⌋ = 3; ⌊9/4⌋ = 2); s07 vA/vB: penjelasan menyebut 17/5 = 3.4 dan 23/4 = 5.75 dibulatkan **ke bawah** (bukan ke terdekat). les-02: subbagian baru "Definisi tepat: `//` membulatkan ke bawah" (tabel 31//4, 20//5, 7.5//2 → `3.0`), baris "Menghapus angka satuan (n ≥ 0)", catatan negatif `-7 // 2` = `-4` dibedakan dari pemotongan `int()`, miskonsepsi baru "`//` membuang angka di belakang titik", ringkasan dan glosarium. les-03: kontras `int(-3.5)` = `-3` vs `-7 // 2` = `-4`. Remedial R-ARITH: `13 // 4` = `3` (13/4 = 3.25). Batas subset W9 tetap: hanya `//`, `/`, `%`, `int()`, unary `-`; tidak ada `math.floor`. Semua klaim dijalankan di CPython 3.10–3.13 |
| **W09-F02** kesetaraan concept s03 | **DITERIMA, ditulis ulang (2.0)** | Sebelumnya vA hanya menilai `%` dan vB hanya prioritas. Cakupan jalur terpenuhi lewat teori s08/s09 (D-39 (3)–(4)), tetapi D-39 (1) dan QC-04 menuntut kedua varian menilai konsep wajib yang setara, sehingga bukti alternatif tidak cukup untuk **kesetaraan**. Sekarang baris salah kedua varian menggabungkan kedua konsep: vA `3 + 14 % 8` diklaim `1` (dihitung `(3 + 14) % 8`), kunci `a` = `9`; vB `20 - 14 % 4` diklaim `2`, kunci `d` = `18`. Tiga pengecoh identik jenisnya (`%` dikira `/`, dikira `//`, dikira menghasilkan `float`), masing-masing dibuktikan dengan menjalankan ekspresi pengganti; baris 4 berkurung menunjukkan kontras. Baris salah tetap 3, posisi kunci tetap (`a` / `d`), P = 4 |
| **W09-F03** kesetaraan concept s04 | **DITERIMA, ditulis ulang (2.0)** | Sebelumnya vA (penggantian `skor = 85`) tidak menilai "ruas kanan dihitung dengan nilai lama". Sekarang kedua varian memakai pemberian nilai berulang pada variabel yang sama: vA `stok = stok - 15` (40 → 25), vB `n = n * 3` (6 → 18). Kunci kedua varian menyatakan ketiga konsep (ruas kanan dulu dengan nilai lama → hasil disimpan → menggantikan nilai lama); tiga pengecoh identik: `=` sebagai perbandingan (menyimpan), dua nilai tersimpan (penggantian), ganti dulu baru hitung (urutan evaluasi). Posisi kunci tetap (`b` / `c`) |
| **W09-F04** bukti semantik lab debugging | **DITERIMA, anotasi diturunkan** | Lab act-03 menilai keluaran program yang sudah diperbaiki; lulus test tidak membuktikan pelajar **mengidentifikasi** jenis error. Lokasi lab untuk "SyntaxError = …" dan "NameError = …" diubah `kuat` → `lemah`. Audit yang sama menurunkan lab act-01 untuk "% menghasilkan sisa" (sisa dapat dihitung `a - (a // b) * b` tanpa `%`). Kedua konsep error tetap PASS (a) lewat concept AB dan teori AB yang menuntut identifikasi eksplisit (s20; s03, s18 vA, s19 vA) |

Versi (TPL-17): concept s03 dan s04 vA/vB `2.0` (isi soal/kunci); teori
s07 vA/vB, s10 vA/vB `1.1`, dan koreksi audit ulang yang semula tetap
`1.0` kini diberi versi: teori s01 vA, s20 vA, concept s01 vA/vB `1.1`;
`content_version` berkas yang berubah ikut naik (les-02, les-03,
remedial `1.1`). `item_id` tetap (tujuan belajar sama, XI-6).

### 15.2 Audit 18 konsep wajib (bukti per jalur VA-2)

"Concept" = elemen bernilai yang menuntut konsep di **setiap** varian slot
concept; "kuat"/"lemah" = anotasi penulis (bukan review independen).

| Slot | Konsep | Concept vA / vB | Bukti kuat lain | Lemah (tidak dihitung kuat) | Putusan |
|---|---|---|---|---|---|
| s01 | kode disimpan sebagai program | item A / item A (urutan pertama) | — | teori s02 (b / c) | PASS (a) |
| s01 | interpreter menjalankan berurutan | item B, C / B, C | teori s01, s02 (c / d), s03 AB | lab act-03 | PASS (a) |
| s01 | program selesai setelah baris terakhir | item D / D | — | teori s03 (berhenti karena error, bukan selesai) | PASS (a) |
| s02 | komentar diabaikan | L1 / L3 | teori s04 AB | — | PASS (a) |
| s02 | string literal apa adanya | L2 / L4 | teori s06 AB | — | PASS (a) |
| s02 | ekspresi dihitung sebelum dicetak | L3 / L2 | teori s05, s06 AB | — | PASS (a) |
| s02 | argumen `print` dipisah satu spasi | L4 / L1 | teori s05 AB; lab act-01 AB; proyek K1 (alasan di bawah) | — | PASS (a) |
| s03 | `%` menghasilkan sisa | baris 3 + koreksi `a` / baris 3 + koreksi `d` | teori s08, s10 AB | lab act-01 (sisa tanpa `%`) | PASS (a) |
| s03 | prioritas operator | baris 3 + koreksi / baris 3 + koreksi | teori s09 AB | lab act-02, proyek (variabel antara) | PASS (a) |
| s04 | pemberian nilai menyimpan | kunci `b` / `c` | teori s11 AB | lab act-02 | PASS (a) |
| s04 | ruas kanan dulu dengan nilai lama | kunci `b` / `c` | teori s12 AB | — | PASS (a) |
| s04 | nilai lama diganti | kunci `b` / `c` | teori s12 AB | — | PASS (a) |
| s05 | `input()` menghasilkan teks | a / b | teori s14 AB | — | PASS (a) |
| s05 | `int()`/`float()` mengubah teks | c / e | teori s15 (a, c / a, d), s16 AB; lab act-02; proyek K1 (alasan di bawah) | — | PASS (a) |
| s05 | konversi gagal → `ValueError` | d / c | teori s17 AB; proyek K4.q1 | lab act-03 c02–c03 (A-06) | PASS (a) |
| s06 | `SyntaxError` | a / b | teori s20 AB (b, c, e / a, d, e) | lab act-03 (W09-F04) | PASS (a) |
| s06 | `NameError` | c / d | teori s03 AB, s18 vA, s19 vA | lab act-03 (W09-F04) | PASS (a) |
| s06 | `ValueError` | e / a | teori s17 AB, s18 vB, s19 vB | — | PASS (a) |

Alasan lokasi lab/proyek yang tetap `kuat` (bukan sekadar "keluaran
benar"):

- **Spasi argumen `print`.** Subset W9 tidak memiliki `str()`, f-string, atau
  `sep`, sehingga satu-satunya cara mencetak `label: bilangan` di satu baris
  adalah `print` dua argumen. Menyambung teks dengan bilangan memakai `+`
  menimbulkan `TypeError`. Keluaran yang benar karena itu menuntut aturan
  itu.
- **Konversi teks.** Tanpa `int()`/`float()`, jumlah dua masukan menjadi
  sambungan teks dan pembagian teks menimbulkan `TypeError`. Tidak ada jalan
  lain di subset W9 untuk mendapat keluaran numerik yang benar.

Konsep **produktif** seperti kedua contoh ini dibuktikan oleh keluaran.
Konsep **identifikasi** (jenis error) tidak dapat dibuktikan oleh keluaran,
sehingga lokasi lab untuk konsep itu `lemah` (W09-F04).

### 15.3 Audit 6 pasangan kesetaraan concept (D-39 (1)–(2), VA-1, QC-04)

| Slot | Format · poin | Konsep wajib di vA = di vB? | Struktur dan kesulitan | Putusan |
|---|---|---|---|---|
| s01 | CE-S3 · 3 | Ya (A, B–C, D) | 4 kejadian dengan peran identik; vB menambah satu pemberian nilai tanpa tahap baru; acak berbeda | PASS |
| s02 | CE-S4 · 4 | Ya (4 jenis baris) | 4 kiri, 5 kanan dengan pengecoh `SyntaxError` di kedua varian; urutan diacak | PASS |
| s03 | CE-S5 · 4 | Ya, **setelah W09-F02** (kedua konsep di baris salah) | 5 baris, baris salah 3, baris berkurung pembanding, 3 pengecoh jenis sama; `+` vs `-` | PASS (2.0) |
| s04 | CE-S1 · 3 | Ya, **setelah W09-F03** (ketiga konsep di kunci) | Satu pemberian nilai berulang; 3 pengecoh identik; `-` vs `*` | PASS (2.0) |
| s05 | CE-S2 · 3 | Ya (teks; konversi; `ValueError`) | 3 benar + 2 salah; vA `int()`/`2.5`, vB `float()`/koma: kasus gagal konversi yang paling umum untuk masing-masing fungsi | PASS |
| s06 | CE-S2 · 3 | Ya (tiga jenis error) | 3 pasangan benar + 2 pasangan salah dengan jenis kekeliruan setara (penyebab dipasangkan ke jenis error yang salah); vA deskripsi, vB contoh kode. Tuntutan kognitif sama (memetakan penyebab ke jenis); perbedaan bentuk dicatat sebagai risiko kecil untuk reviewer | PASS |

Bukti yang dijalankan untuk §15: generator 181 asersi; concept s03/s04
48/48 (4 versi); pelajaran 356/356; butir bernilai 236/236; negative example
60/60; remedial dan spec 104/104; pemindai QC-06 2 hit generik. Gate wajib:
lihat deskripsi PR #59 (dijalankan pada HEAD akhir).
