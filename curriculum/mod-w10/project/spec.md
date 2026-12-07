---
component: mod-w10.project
content_version: "1.2"   # TPL-17 minor: pemeriksaan bentuk tahun saja (FIX-01)
competencies: [comp-w10-type-01, comp-w10-convert-01, comp-w10-string-01, comp-w10-fstring-01, comp-w10-list-01, comp-w10-dict-01]
max_points: 100
estimated_minutes: 90
project_kind: python
rubric_file: rubric.yaml       # test, kunci, soal K4, dan contoh evaluasi; tidak ditampilkan kepada pelajar sebelum dinilai
rubric_model: MR-A (60/20/10/10, D-33)
remedial: MPV-A — attempt baru dapat dimulai dari salinan submission sebelumnya (D-30)
---

# Mini-project W10 — Pengolah Profil Teks

## Skenario

Klub sains sekolah (fiktif) menerima pendaftaran anggota lewat formulir
sederhana yang menghasilkan **satu baris teks** per anggota. Pengurus juga
menanyakan satu hobi tambahan lewat pertanyaan terpisah. Data diketik
tangan, sehingga sering ada spasi berlebih. Kamu menulis program Python
yang membersihkan baris itu, memecahnya, dan menampilkan ringkasan profil
yang rapi, termasuk daftar hobi (list) dan ringkasan profil (dict).

Program ini memakai **jumlah bagian yang tetap** dan tidak memakai
percabangan atau perulangan (D-32, D-33).

## Tujuan belajar

Menerapkan seluruh tujuan W10 dalam satu program: tipe dan konversi (LO1,
LO2), pengolahan teks dengan `strip`, `split`, indeks, slicing, dan
`isdigit` (LO3), f-string dan `:.Nf` (LO4), list dan `append` (LO5), serta
dict dengan urutan sisipan (LO6). Keterampilan yang sama dipakai capstone
W16 untuk membaca baris data (KA-10.8).

## Masukan

Program membaca **dua baris** dari stdin, berurutan:

| Baris | Isi | Domain |
|---|---|---|
| 1 | `nama;tanggal_daftar;kota;tinggi_m;hobi1,hobi2,...` | Tepat 5 bagian dipisah `;`. Boleh ada spasi di sekitar setiap bagian. Nama minimal satu huruf. Tanggal 10 karakter berbentuk `YYYY-MM-DD` (empat karakter tahun mungkin memuat huruf karena salah ketik, mis. `20O4` dengan huruf O). Kota minimal satu huruf. Tinggi dalam meter, bilangan desimal positif dengan titik. Hobi minimal satu, dipisah koma **tanpa** spasi, tanpa `;` |
| 2 | satu hobi tambahan | Teks tanpa koma; boleh ada spasi di awal/akhir; boleh sama dengan hobi yang sudah ada |

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa
(**ASCII**): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam
domain ini, digit menurut `isdigit()` hanya `0`–`9`. Pemeriksaan tahun
hanya memeriksa bentuk empat karakter dan tidak mengonversinya ke `int()`.
Prasyarat panjang token bilangan bulat di Lab 2 dan 3 tidak diterapkan
pada proyek ini.

Panggil `input()` **tanpa** teks petunjuk (KA-02).

## Keluaran

Tepat **sepuluh baris**, berurutan, dengan label persis seperti berikut:

```text
nama: <nama tanpa spasi tepi>
inisial: <huruf pertama nama, huruf besar>
tahun daftar: <4 karakter pertama tanggal>
bulan daftar: <karakter ke-6 dan ke-7 tanggal (indeks 5 dan 6)>
tahun berupa angka: <True atau False: apakah 4 karakter tahun seluruhnya digit 0–9>
tinggi: <tinggi dalam sentimeter tanpa angka di belakang titik> cm
hobi: <list hobi awal ditambah hobi tambahan di akhir, seperti dicetak Python>
hobi terakhir: <elemen terakhir list hobi>
suka membaca: <True atau False: apakah "membaca" adalah salah satu elemen list hobi>
profil: <dict dengan kunci "nama", "kota" (huruf besar), "jumlah_hobi" (bilangan bulat), urutan kunci persis ini, seperti dicetak Python>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.) Tinggi dihitung
`tinggi_m × 100` lalu ditampilkan dengan penentu `:.0f`.

## Contoh terlihat (juga test 1 proyek)

Masukan (stdin):

```text
Rina Wijaya;2024-07-15;bandung;1.62;membaca,menggambar
coding
```

Keluaran yang diharapkan:

```text
nama: Rina Wijaya
inisial: R
tahun daftar: 2024
bulan daftar: 07
tahun berupa angka: True
tinggi: 162 cm
hobi: ['membaca', 'menggambar', 'coding']
hobi terakhir: coding
suka membaca: True
profil: {'nama': 'Rina Wijaya', 'kota': 'BANDUNG', 'jumlah_hobi': 3}
```

Program diuji dengan **lima** test: test 1 di atas dan empat test
tersembunyi di dalam domain yang sama (misalnya spasi berlebih, tinggi yang
hasil kalinya tidak bulat, tahun berisi huruf, hobi tambahan yang sudah
ada). Masukan dan keluaran test tersembunyi tidak ditampilkan (D-36);
setelah evaluasi kamu melihat kode hasil dan deskripsi singkat setiap kasus.

## Deliverable (formulir di aplikasi)

| ID | Isian | Bentuk |
|---|---|---|
| P1 | Program Python (`program.py`) | Kode Python subset W9–W10 |
| F2 | Tanpa menjalankan program, tuliskan hasil `"2024-07-15"[5:7]` | Teks, ditulis seperti isinya |
| F3 | Tanpa menjalankan program, tuliskan keluaran `print(f"{3.14159:.2f}")` | Bilangan, persis seperti dicetak Python |
| K4 | Lima soal penjelasan proyek (tentang keputusan dalam program ini) | Pilihan tunggal |

## Aturan isian

- **F2:** tulis isi teksnya **tanpa** tanda kutip. Bentuk dengan tanda kutip
  tetap **dibaca** untuk nilai, tetapi kehilangan poin format.
- **F3:** tulis seperti keluaran Python (digit, titik, digit). Bentuk dengan
  koma desimal tetap **dibaca** untuk nilai, tetapi kehilangan poin format.
- F2 dan F3 dibandingkan dengan **kunci**, bukan dengan keluaran programmu.
  Program dinilai lewat test, terpisah dari F2 dan F3.

## Contoh bentuk isian (bukan jawaban proyek)

| Pertanyaan contoh | Bentuk terbaik | Dibaca, tetapi kehilangan poin format |
|---|---|---|
| Apa hasil `"sekolah"[0:3]`? | `sek` | `"sek"` |
| Apa yang dicetak `print(f"{2.5:.1f}")`? | `2.5` | `2,5` |

## Instruksi

1. Pecah baris 1 dengan `split(";")`, lalu `strip()` setiap bagian yang
   dipakai (pelajaran 2).
2. Ambil tahun dan bulan dari tanggal dengan slicing; periksa tahun dengan
   `isdigit()` (pelajaran 1–2). Baris `tahun berupa angka` adalah
   **pemeriksaan manual**: programmu menampilkan hasilnya, tetapi belum
   dapat memilih langkah berdasarkan hasil itu (validasi otomatis memakai
   `if`, W11). Karena itu jangan mengonversi tahun dengan `int()`: tahun
   mungkin bukan angka.
3. Ubah tinggi dengan `float()`; tampilkan sentimeter dengan `:.0f`
   (pelajaran 3).
4. Pecah hobi dengan `split(",")` menjadi list; tambahkan hobi baru dengan
   `append()` (pelajaran 4).
5. Buat dict profil dengan urutan kunci `nama`, `kota`, `jumlah_hobi`
   (pelajaran 4).
6. Cetak sepuluh baris persis sesuai format. Pakai tanda kutip yang
   berbeda di dalam kurung kurawal f-string (pelajaran 3).
7. Uji programmu dengan contoh terlihat **dan** kasus buatanmu sendiri:
   spasi berlebih, satu hobi saja, tinggi seperti `1.553`, tahun salah ketik
   seperti `20O4`.
8. Isi F2 dan F3, jawab lima soal penjelasan, lalu tekan **Serahkan**
   (dengan konfirmasi).

## Kesalahan umum yang membuat poin hilang

| Kesalahan | Akibat |
|---|---|
| Lupa `strip()` pada bagian hasil `split(";")` | Spasi ikut tercetak; nama, kota, atau hobi berbeda |
| Bulan diambil dengan `[4:6]` | Termasuk tanda `-`; indeks 4 adalah `-` (indeks dimulai dari 0) |
| `int()` pada tahun | `ValueError` bila tahun memuat huruf → `FAIL_ERROR` |
| Tinggi tanpa `:.0f` | Tampil `162.0` atau `155.29999999999998` → `FAIL_OUTPUT` |
| Hobi baru tidak di-`append` atau ditambah di awal | List, hobi terakhir, dan jumlah hobi salah |
| Urutan kunci dict berbeda | Baris `profil` berbeda (dict mempertahankan urutan sisipan) |
| Tanda kutip sama di dalam f-string | `SyntaxError` di Python 3.10–3.11 → semua test `FAIL_ERROR` |
| Teks petunjuk di `input()` | Teks itu ikut tercetak → semua test `FAIL_OUTPUT` |

## Penilaian (MR-A, rincian di `rubric.yaml`)

| Kriteria | Poin | Isi |
|---|---|---|
| K1 Kebenaran fungsional | 60 | Lima test program × 10 poin; F2 benar 5; F3 benar 5 |
| K2 Kelengkapan deliverable | 20 | P1 berisi kode (6); F2 dapat dibaca (7); F3 dapat dibaca (7) |
| K3 Struktur dan format | 10 | F2 tanpa tanda kutip (5); F3 dalam bentuk keluaran Python (5) |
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
remedial: R-STRING, R-CONVERT, R-FSTRING, R-LIST, R-DICT.

## Durasi

90 menit (memahami format masukan dan keluaran 10, menulis program 35,
menguji dengan kasus sendiri 20, F2–F3 5, soal penjelasan 10, memeriksa
sebelum menyerahkan 10).
