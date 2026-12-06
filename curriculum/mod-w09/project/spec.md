---
component: mod-w09.project
content_version: "1.0"
competencies: [comp-w09-program-01, comp-w09-print-01, comp-w09-arith-01, comp-w09-var-01, comp-w09-input-01]
max_points: 100
estimated_minutes: 90
project_kind: python
rubric_file: rubric.yaml       # test, kunci, soal K4, dan contoh evaluasi; tidak ditampilkan kepada pelajar sebelum dinilai
rubric_model: MR-A (60/20/10/10, D-33)
remedial: MPV-A — attempt baru dapat dimulai dari salinan submission sebelumnya (D-30)
---

# Mini-project W9 — Kalkulator Konversi Satuan

## Skenario

Sebuah klub sains sekolah (fiktif) sering mencatat jarak perjalanan
lapangan dalam **kilometer** dan suhu dalam **derajat Celsius**. Untuk
laporan ke sekolah mitra di luar negeri, mereka membutuhkan jarak yang
sama dalam **meter** dan **sentimeter**, serta suhu dalam **derajat
Fahrenheit**. Kamu menulis program Python kecil yang melakukan ketiga
konversi itu sekaligus.

## Tujuan belajar

Menerapkan tujuan W9 dalam satu program utuh: menulis dan menjalankan
program berurutan (LO1), keluaran dengan `print` (LO2), aritmetika dengan
prioritas operator (LO3), variabel (LO4), serta input dan konversi tipe
(LO5). LO6 (membaca error) dipakai saat kamu menguji programmu sendiri,
tetapi tidak dinilai terpisah di proyek ini.

## Fakta konversi

| Konversi | Fakta |
|---|---|
| kilometer → meter | 1 km = 1000 m |
| meter → sentimeter | 1 m = 100 cm |
| Celsius → Fahrenheit | F = C × 9 ÷ 5 + 32 |

Rumus boleh ditulis dalam bentuk lain yang **setara secara matematis**
(misalnya sentimeter dihitung langsung dari kilometer). Semua bentuk
setara menghasilkan keluaran yang sama untuk semua test proyek ini.

## Masukan

Program membaca **dua baris** dari stdin, berurutan:

| Baris | Isi | Domain |
|---|---|---|
| 1 | jarak dalam kilometer | bilangan desimal ≥ 0, paling banyak 3 angka di belakang titik (bilangan bulat juga boleh, mis. `12`) |
| 2 | suhu dalam derajat Celsius | bilangan desimal, boleh negatif, paling banyak 1 angka di belakang titik (bilangan bulat juga boleh) |

Masukan ditulis dengan **titik** desimal (`1.5`, bukan `1,5`). Panggil
`input()` **tanpa** teks petunjuk (KA-02).

## Keluaran

Tepat **tiga baris**, berurutan, masing-masing dengan label huruf kecil,
titik dua, satu spasi, lalu bilangan:

```text
meter: <jarak dalam meter>
sentimeter: <jarak dalam sentimeter>
fahrenheit: <suhu dalam Fahrenheit>
```

(`<...>` diganti bilangan; tanda `<` `>` tidak ditulis.) Karena kedua
masukan dibaca sebagai bilangan desimal, ketiga hasil juga bilangan
desimal dan tampil seperti yang dicetak Python (misalnya `1500.0`).

## Contoh terlihat (juga test 1 proyek)

Masukan (stdin):

```text
1.5
37.5
```

Keluaran yang diharapkan:

```text
meter: 1500.0
sentimeter: 150000.0
fahrenheit: 99.5
```

Pemeriksaan manual: 1,5 × 1000 = 1500; 1500 × 100 = 150000;
37,5 × 9 ÷ 5 + 32 = 67,5 + 32 = 99,5.

Program diuji dengan **lima** test: test 1 di atas dan empat test
tersembunyi di dalam domain yang sama. Masukan dan keluaran test
tersembunyi tidak ditampilkan (D-36); setelah evaluasi kamu melihat kode
hasil dan deskripsi singkat setiap kasus.

## Deliverable (formulir di aplikasi)

| ID | Isian | Bentuk |
|---|---|---|
| P1 | Program Python (`program.py`) | Kode Python subset W9 |
| F2 | Berapa **sentimeter** dalam **1 kilometer**? | Bilangan bulat |
| F3 | Tanpa menjalankan program, tuliskan bilangan pada baris `fahrenheit:` yang akan dicetak programmu bila suhu masukannya **25** | Bilangan, ditulis **persis seperti yang dicetak Python** |
| K4 | Lima soal penjelasan proyek (tentang keputusan dalam program ini) | Pilihan tunggal |

## Aturan isian

- **F2:** tulis digit saja tanpa pemisah ribuan. Bentuk dengan titik
  ribuan menurut W5 tetap **dibaca** untuk nilai, tetapi kehilangan poin
  format.
- **F3:** tulis seperti keluaran Python untuk bilangan desimal (digit,
  titik, digit). Bentuk bilangan bulat atau koma desimal tetap **dibaca**
  untuk nilai, tetapi kehilangan poin format.
- F2 dan F3 dibandingkan dengan **kunci**, bukan dengan keluaran
  programmu sendiri. Program dinilai lewat test, terpisah dari F2 dan F3.

## Contoh bentuk isian (bukan jawaban proyek)

Contoh memakai pertanyaan **lain**:

| Pertanyaan contoh | Bentuk terbaik | Dibaca, tetapi kehilangan poin format |
|---|---|---|
| Berapa gram dalam 3 kilogram? | `3000` | `3.000` |
| Apa yang dicetak `print(6 / 4)`? | `1.5` | `1,5` |
| Apa yang dicetak `print(10 / 2)`? | `5.0` | `5` |

## Instruksi

1. Baca kedua masukan dengan konversi yang **sesuai domain** (pelajaran 3).
2. Hitung meter, sentimeter, dan Fahrenheit dengan variabel. Perhatikan
   prioritas operator (pelajaran 2).
3. Cetak tiga baris keluaran persis sesuai format.
4. Uji programmu dengan contoh terlihat **dan** kasus buatanmu sendiri
   yang mudah dihitung manual, misalnya jarak `0` atau `2`, suhu `0`,
   `100`, dan suhu negatif. Bandingkan dengan hitungan tangan
   (pelajaran 4 §6).
5. Isi F2 dan F3, jawab lima soal penjelasan, lalu tekan **Serahkan**
   (dengan konfirmasi).

## Kesalahan umum yang membuat poin hilang

| Kesalahan | Akibat |
|---|---|
| `int(input())` untuk jarak atau suhu | `ValueError` pada masukan desimal → test itu `FAIL_ERROR` |
| Teks petunjuk di `input()` | Teks itu ikut tercetak → semua test `FAIL_OUTPUT` |
| Sentimeter dihitung `km * 100` | Salah satuan (1 km = 100000 cm) |
| Rumus suhu `(celsius + 32) * 9 / 5` atau tanpa `+ 32` | Salah urutan atau rumus tidak lengkap |
| Label berbeda (`Meter:`, `meter =`, `metre:`) atau spasi ganda | `FAIL_OUTPUT` walaupun bilangannya benar |
| Hanya mencetak hasil untuk contoh terlihat (nilai tetap) | Lolos test 1, gagal test tersembunyi |
| F2 ditulis `100.000` atau F3 ditulis `77` | Nilai dibaca, poin format hilang |

## Penilaian (MR-A, rincian di `rubric.yaml`)

| Kriteria | Poin | Isi |
|---|---|---|
| K1 Kebenaran fungsional | 60 | Lima test program × 10 poin; F2 benar 5; F3 benar 5 |
| K2 Kelengkapan deliverable | 20 | P1 berisi kode (6); F2 dapat dibaca (7); F3 dapat dibaca (7) |
| K3 Struktur dan format | 10 | F2 digit saja (5); F3 dalam bentuk keluaran Python (5) |
| K4 Penjelasan proyek | 10 | 5 soal × 2 poin (komposisi K-A) |
| **Total** | **100** | |

Setiap test program dinilai terpisah dengan kode hasil yang sama seperti
lab (`PASS`, `FAIL_OUTPUT`, `FAIL_ERROR`, `FAIL_TIMEOUT`,
`FAIL_OUTPUT_LIMIT`, `NOT_RUN_LEARNER`); `EVALUATION_ERROR` berarti
gangguan sistem dan evaluasi diulang tanpa skor 0 (D-24 IE-2). Isian yang
kosong atau tidak terbaca membuat pemeriksaan yang membutuhkannya bernilai
0; isian lain tetap dinilai (MR-2). Struktur kode tidak dinilai; yang
dinilai keluaran program (D-33 CR-2).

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
remedial: R-INPUT, R-ARITH (termasuk konversi satuan dua arah), R-PRINT,
R-VAR.

## Durasi

90 menit (memahami soal dan fakta konversi 10, menulis program 30, menguji
dengan kasus sendiri 20, F2–F3 10, soal penjelasan 10, memeriksa sebelum
menyerahkan 10).
