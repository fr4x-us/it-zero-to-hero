---
component: mod-w11.project
content_version: "3.0"   # TPL-17 mayor: 2.0 aturan nilai sah memuat batas 1–3 digit, solusi acuan dan K4 q1 memeriksa panjang sebelum int() (W11-F05); 3.0 contoh terlihat 84 dan test tersembunyi nol di depan melebihi panjang domain (W11-F05 batch 2)
competencies: [comp-w11-compare-01, comp-w11-logic-01, comp-w11-if-01, comp-w11-elif-01, comp-w11-nested-01, comp-w11-validate-01]
max_points: 100
estimated_minutes: 90
project_kind: python
rubric_file: rubric.yaml       # test, kunci, soal K4, dan contoh evaluasi; tidak ditampilkan kepada pelajar sebelum dinilai
rubric_model: MR-A (60/20/10/10, D-33)
remedial: MPV-A — attempt baru dapat dimulai dari salinan submission sebelumnya (D-30)
---

# Mini-project W11 — Penentu Kategori Nilai

## Skenario

Wali kelas (fiktif) ingin mengubah nilai ujian dan persentase kehadiran
setiap siswa menjadi ringkasan yang konsisten: kategori nilai, status
lulus, dan catatan perbaikan. Nilai diketik tangan, sehingga kadang salah
ketik (misalnya huruf `O` di tempat angka nol) atau di luar rentang.
Programmu harus **menolak** nilai seperti itu dengan pesan, **tanpa
berhenti karena error**. Kehadiran diambil dari sistem absensi, sehingga
selalu berupa bilangan bulat yang sah.

## Tujuan belajar

Menerapkan seluruh tujuan W11 dalam satu program: perbandingan dan nilai
batas (LO1), kondisi gabungan `and` (LO2), `if`–`else` (LO3), rantai
`if`–`elif`–`else` dengan urutan yang benar (LO4), kondisi bersarang (LO5),
dan validasi otomatis sebelum konversi (LO6). Pola validasi yang sama
dipakai capstone W16 untuk menolak baris data yang rusak (KA-10.8).

## Masukan

Program membaca **tiga baris** dari stdin, berurutan:

| Baris | Isi | Domain |
|---|---|---|
| 1 | nama siswa | Teks minimal satu huruf; boleh ada spasi di awal/akhir |
| 2 | nilai ujian | Teks; **tidak dijamin** sah. Nilai sah bila, setelah spasi tepi dibuang, terdiri atas **1–3 digit** dan nilainya 0–100. Batas 3 karakter itu termasuk nol di depan: `085` sah (bernilai 85), `0085` tidak sah. Contoh lain yang tidak sah: memuat huruf, tanda minus, titik desimal, spasi di tengah, kosong, lebih dari 100, atau berupa digit yang sangat panjang (ribuan digit) |
| 3 | persentase kehadiran | Bilangan bulat 0–100, ditulis dengan 1–3 digit ASCII (boleh spasi di tepi); **dijamin** sah |

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa
(**ASCII**). Dalam domain ini, `isdigit()` bernilai `True` hanya untuk
digit `0`–`9` (W10-F01). Itu belum menjamin `int()` berhasil: CPython yang
dipakai untuk verifikasi (3.10–3.13) menolak teks digit yang lebih dari
4300 digit (nol di depan ikut dihitung) dengan `ValueError`. Karena itu
panjang teks nilai juga diperiksa dengan `len()` sebelum `int()`
(W11-F05).

Panggil `input()` **tanpa** teks petunjuk (KA-02).

## Aturan

| Aturan | Isi |
|---|---|
| Kategori | `A` bila nilai ≥ 85; `B` bila 75 ≤ nilai ≤ 84; `C` bila 60 ≤ nilai ≤ 74; `D` bila nilai < 60 |
| Status | `LULUS` bila nilai ≥ 75 **dan** kehadiran ≥ 80; selain itu `TIDAK LULUS` |
| Catatan | `nilai dan kehadiran kurang` bila nilai < 75 **dan** kehadiran < 80; `nilai kurang` bila hanya nilai < 75; `kehadiran kurang` bila hanya kehadiran < 80; `-` (tanda hubung) bila tidak ada yang kurang |

## Keluaran

Bila nilai **sah**, tepat **empat baris**:

```text
nama: <nama tanpa spasi tepi>
kategori: <A, B, C, atau D>
status: <LULUS atau TIDAK LULUS>
catatan: <salah satu dari empat catatan>
```

Bila nilai **tidak sah**, tepat **dua baris**:

```text
nama: <nama tanpa spasi tepi>
nilai tidak valid
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

## Contoh terlihat (juga test 1 proyek)

Masukan (stdin):

```text
Rina Wijaya
84
90
```

Keluaran yang diharapkan:

```text
nama: Rina Wijaya
kategori: B
status: LULUS
catatan: -
```

Program diuji dengan **sepuluh** test: test 1 di atas dan sembilan test
tersembunyi di dalam domain yang sama. Test tersembunyi memeriksa setiap
**nilai batas** kategori dan nilai tepat di bawahnya (termasuk 74/75),
batas kehadiran, keempat catatan, spasi tepi, dan nilai yang tidak sah
(termasuk nilai yang lebih panjang dari 3 karakter).
Masukan dan keluaran test tersembunyi tidak ditampilkan (D-36); setelah
evaluasi kamu melihat kode hasil dan deskripsi singkat setiap kasus.

## Deliverable (formulir di aplikasi)

| ID | Isian | Bentuk |
|---|---|---|
| P1 | Program Python (`program.py`) | Kode Python subset W9–W11 |
| F2 | Tanpa menjalankan program, tuliskan keluaran `print(not 74 >= 75 and 90 >= 80)` | Nilai Boolean, persis seperti dicetak Python |
| F3 | Tanpa menjalankan program, tuliskan keluaran program pendek di bawah untuk masukan `75` | Teks, ditulis seperti isinya |
| K4 | Lima soal penjelasan proyek (tentang keputusan dalam program ini) | Pilihan tunggal |

Program untuk F3:

```python
n = int(input())
if n > 75:
    print("B")
elif n > 60:
    print("C")
else:
    print("D")
```

## Aturan isian

- **F2:** tulis seperti keluaran Python: `True` atau `False` (huruf awal
  besar, tanpa tanda kutip). Bentuk huruf kecil atau bertanda kutip tetap
  **dibaca** untuk nilai, tetapi kehilangan poin format. Isian selain
  `True`/`False` tidak terbaca.
- **F3:** tulis isi keluarannya **tanpa** tanda kutip. Bentuk dengan tanda
  kutip tetap **dibaca** untuk nilai, tetapi kehilangan poin format. Huruf
  besar/kecil dibedakan, seperti keluaran Python.
- F2 dan F3 dibandingkan dengan **kunci**, bukan dengan keluaran programmu.
  Program dinilai lewat test, terpisah dari F2 dan F3.

## Contoh bentuk isian (bukan jawaban proyek)

| Pertanyaan contoh | Bentuk terbaik | Dibaca, tetapi kehilangan poin format |
|---|---|---|
| Apa yang dicetak `print(3 > 1 or False)`? | `True` | `true`, `"True"` |
| Apa yang dicetak `print("o" + "k")`? | `ok` | `"ok"` |

## Instruksi

1. Baca ketiga baris. Strip nama dan teks nilai. Kehadiran dijamin sah,
   jadi boleh langsung diubah dengan `int()`.
2. **Validasi nilai sebelum `int()`** (pelajaran 4): nilai sah bila
   `isdigit()` bernilai True, panjangnya paling banyak 3 karakter
   (`len(...) <= 3`), **dan** nilainya ≤ 100. Bila kamu menggabung
   ketiganya dengan `and`, tulis `isdigit()` dan `len()` di **kiri**
   `int()` agar `int()` tidak dijalankan untuk teks seperti `8O` atau teks
   berisi ribuan digit (pelajaran 2). Bentuk bersarang juga boleh.
3. Tentukan kategori dengan rantai `if`–`elif`–`else` yang dimulai dari
   ambang terbesar (pelajaran 3). Perhatikan `>=` di setiap batas.
4. Tentukan status dengan satu kondisi `and` (pelajaran 2).
5. Tentukan catatan dengan rantai `if`–`elif`–`else`. Periksa kondisi
   "keduanya kurang" **lebih dulu**, karena kondisi itu lebih khusus.
6. Cetak baris sesuai format. Bila nilai tidak sah, cetak hanya dua baris.
7. Uji programmu dengan contoh terlihat **dan** kasus buatanmu sendiri:
   nilai 85, 84, 75, 74, 60, 59, 100; kehadiran 80 dan 79; nilai `8O`,
   `-5`, `101`, `085`, `0085`, nilai kosong, dan nilai dengan spasi di
   tepi.
8. Isi F2 dan F3, jawab lima soal penjelasan, lalu tekan **Serahkan**
   (dengan konfirmasi).

## Kesalahan umum yang membuat poin hilang

| Kesalahan | Akibat |
|---|---|
| `int()` tanpa `isdigit()` lebih dulu | `ValueError` untuk nilai berhuruf → `FAIL_ERROR` |
| `int(teks) <= 100 and teks.isdigit()` (urutan ditukar) | `int()` dihitung lebih dulu → `FAIL_ERROR` |
| Lupa batas atas 100 | Nilai 101 diberi kategori → `FAIL_OUTPUT` |
| Tanpa batas panjang sebelum `int()` | `0085` diterima sebagai 85 → `FAIL_OUTPUT`; teks berisi ribuan digit membuat `int()` berhenti dengan `ValueError` |
| Rantai kategori dimulai dari `>= 60` | Nilai tinggi ikut menjadi C → `FAIL_OUTPUT` |
| `> 75` di batas B | Nilai 75 menjadi C → `FAIL_OUTPUT` |
| Status memakai `or` | Nilai 85 dengan kehadiran 79 ikut LULUS → `FAIL_OUTPUT` |
| Catatan memeriksa `nilai < 75` sebelum kondisi gabungan | Kasus "keduanya kurang" hanya dicatat `nilai kurang` → `FAIL_OUTPUT` |
| Teks nilai tidak di-strip sebelum `isdigit()` | Nilai berspasi dianggap tidak valid → `FAIL_OUTPUT` |
| Teks petunjuk di `input()` | Teks itu ikut tercetak → semua test `FAIL_OUTPUT` |

## Penilaian (MR-A, rincian di `rubric.yaml`)

| Kriteria | Poin | Isi |
|---|---|---|
| K1 Kebenaran fungsional | 60 | Sepuluh test program × 5 poin; F2 benar 5; F3 benar 5 |
| K2 Kelengkapan deliverable | 20 | P1 berisi kode (6); F2 dapat dibaca (7); F3 dapat dibaca (7) |
| K3 Struktur dan format | 10 | F2 persis `True`/`False` (5); F3 tanpa tanda kutip (5) |
| K4 Penjelasan proyek | 10 | 5 soal × 2 poin (komposisi K-A) |
| **Total** | **100** | |

Setiap test program dinilai terpisah dengan kode hasil yang sama seperti
lab (`PASS`, `FAIL_OUTPUT`, `FAIL_ERROR`, `FAIL_TIMEOUT`,
`FAIL_OUTPUT_LIMIT`, `NOT_RUN_LEARNER`); batas waktu 300 ms per test
(Σ 3.000 ms). `EVALUATION_ERROR` berarti gangguan sistem dan evaluasi
diulang tanpa skor 0 (D-24 IE-2). Isian yang kosong atau tidak terbaca
membuat pemeriksaan yang membutuhkannya bernilai 0; isian lain tetap
dinilai (MR-2). Struktur kode tidak dinilai; yang dinilai keluaran program
(D-33 CR-2). Bentuk setara (validasi bersarang, perbandingan berantai
`75 <= n <= 84`, status bersarang) lulus semua test.

## Bukti yang dinilai

Hanya P1, F2, F3, dan jawaban K4 (MR-6). Formulir tanpa isian sama sekali
bernilai 0.

## Runtime

Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Test proyek
diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13
(I54:K-4), bukan di runtime Android.

## Remedial

Attempt baru boleh dimulai dari salinan submission sebelumnya (MPV-A).
Attempt lama tetap tersimpan; skor terbaik dipakai (D-12). Materi
remedial: R-VALIDATE, R-ELIF, R-LOGIC, R-COMPARE.

## Durasi

90 menit (memahami aturan dan format 10, menulis program 35, menguji
dengan kasus batas sendiri 20, F2–F3 5, soal penjelasan 10, memeriksa
sebelum menyerahkan 10).
