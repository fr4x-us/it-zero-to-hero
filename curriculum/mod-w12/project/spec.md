---
component: mod-w12.project
content_version: "4.1"   # 4.1 minor: aturan isian F2/F3 diperjelas (putaran 4: N12, N13). TPL-17 mayor: 2.0 contoh terlihat dan kesalahan umum mengikuti fixture baru (W12-R01/R02); 3.0 fixture dan pembagian test proyek N02; 4.0 empat test tambahan dan poin per test (putaran 3: N06–N09, L-5)
competencies: [comp-w12-while-01, comp-w12-for-01, comp-w12-accum-01, comp-w12-func-01, comp-w12-collection-01, comp-w12-debug-01]
max_points: 100
estimated_minutes: 90
project_kind: python
rubric_file: rubric.yaml       # test, kunci, versi rusak, soal K4, dan contoh evaluasi; tidak ditampilkan kepada pelajar sebelum dinilai
rubric_model: MR-A (60/20/10/10, D-33)
remedial: MPV-A — attempt baru dapat dimulai dari salinan submission sebelumnya (D-30)
---

# Mini-project W12 — Rekap Nilai dan Perbaikan Bug

## Skenario

Seorang wali kelas (fiktif) mengumpulkan nilai ulangan sebagai **teks**
yang diketik tangan. Ada yang benar, ada yang salah ketik (huruf `O` di
tempat nol), kosong, bertanda minus, atau terlalu panjang. Ia membutuhkan
dua hal:

1. **Rekap nilai**: fungsi yang memeriksa setiap teks nilai dan meringkas
   nilai-nilai yang sah.
2. **Perbaikan bug**: rekan guru menulis fungsi `hitung_remedial`, tetapi
   hasilnya kadang salah. Kamu menemukan bugnya, memperbaikinya, dan
   memastikan perbaikannya dengan kasus uji.

## Tujuan belajar

Menerapkan seluruh tujuan W12 dalam satu program: perulangan `for` dan
akumulasi (LO2–LO3), fungsi dengan parameter posisi dan `return` (LO4),
fungsi atas list dengan validasi sebelum `int()` dan kontrak test fungsi
(LO5), serta debugging dengan kasus uji dan penelusuran balik (LO6, LO1).
Pola yang sama dipakai capstone W16 untuk fungsi bertanda tangan tetap
(KA-10.8).

## Fungsi yang diminta (tanda tangan tetap, KA-03)

Programmu **hanya** berisi definisi tiga fungsi berikut (boleh dengan
komentar). Jangan memanggil `input()` atau `print()` di luar fungsi.
Ini aturan kontrak (KA-03.1). Penilaian program hanya membandingkan nilai
kembali fungsi: tidak ada pemeriksaan struktur kode dan tidak ada
pengurangan poin karena aturan ini, tetapi `input()` di luar fungsi
menghentikan program saat dimuat sehingga setiap test gagal
(`FAIL_ERROR`).
Pemeriksa memanggil fungsimu dan membandingkan **nilai kembali** beserta
**tipenya**.

### 1. `nilai_valid(teks)` → `bool`

| Parameter | Domain |
|---|---|
| `teks` | Teks ASCII apa pun (boleh kosong, berspasi di tepi, berhuruf, bertanda minus atau plus, atau berupa digit yang sangat panjang) |

Kembalikan `True` bila, setelah spasi tepi dibuang, teks itu terdiri atas
**1–3 digit** dan nilainya **0–100**. Selain itu kembalikan `False`. Batas
3 karakter termasuk nol di depan: `085` sah (85), `0085` tidak sah.
Fungsi **tidak boleh** berhenti dengan error untuk teks apa pun di domain.
Ingat bahwa CPython menolak `int()` pada teks digit yang lebih dari 4300
digit, sehingga panjang diperiksa **sebelum** `int()`.

### 2. `rekap_nilai(daftar)` → `dict`

| Parameter | Domain |
|---|---|
| `daftar` | List berisi 0–50 teks nilai (domain setiap teks sama dengan `teks` di atas) |

Kembalikan dict dengan **tepat lima kunci dalam urutan ini**:

| Kunci | Nilai (`int`) |
|---|---|
| `"valid"` | banyak teks yang sah menurut `nilai_valid` |
| `"tidak_valid"` | banyak teks yang tidak sah |
| `"total"` | jumlah nilai yang sah |
| `"tertinggi"` | nilai sah terbesar; `0` bila tidak ada nilai sah |
| `"lulus"` | banyak nilai sah yang **≥ 75** |

Contoh: `rekap_nilai(["90", "abc"])` mengembalikan
`{"valid": 1, "tidak_valid": 1, "total": 90, "tertinggi": 90, "lulus": 1}`.

### 3. `hitung_remedial(daftar_nilai, batas)` → `int` (perbaikan bug)

| Parameter | Domain |
|---|---|
| `daftar_nilai` | List berisi 0–50 bilangan bulat 0–100 (sudah sah) |
| `batas` | Bilangan bulat 0–100 |

Kembalikan banyak nilai yang **kurang dari** `batas` (siswa yang perlu
remedial). Nilai yang **tepat sama** dengan `batas` sudah lulus dan tidak
dihitung.

Versi yang ditulis rekan guru (**rusak**):

```python
def hitung_remedial(daftar_nilai, batas):
    jumlah = 0
    for i in range(1, len(daftar_nilai)):
        if daftar_nilai[i] <= batas:
            jumlah += 1
    return jumlah
```

Laporan rekan guru: "`hitung_remedial([80, 60, 70], 75)` memberi 2 dan itu
benar, tetapi untuk beberapa kelas hasilnya salah." Temukan **semua** bug
dengan kasus uji yang hasilnya kamu hitung tangan, perbaiki fungsinya, lalu
jalankan ulang semua kasus ujimu. Satu kasus yang lulus belum membuktikan
fungsi benar.

## Contoh terlihat (juga test 1, 5, dan 6 proyek)

```python
nilai_valid(" 100 ")
```

Nilai kembali yang diharapkan: `True` (spasi tepi dibuang; 100 masih termasuk 0–100)

```python
nilai_valid("+5")
```

Nilai kembali yang diharapkan: `False` (tanda plus bukan digit; `isdigit()` bernilai `False`, sehingga `int()` tidak dijalankan)

```python
rekap_nilai(["80", " 75 ", "74", "8O"])
```

Nilai kembali yang diharapkan:

```python
{"valid": 3, "tidak_valid": 1, "total": 229, "tertinggi": 80, "lulus": 2}
```

Contoh `hitung_remedial` dari laporan rekan guru (bukan test bernilai):
`hitung_remedial([80, 60, 70], 75)` mengembalikan `2`, baik pada versi
rusak maupun versi yang benar. Karena itu contoh ini **tidak** membuktikan
perbaikan; tulis kasus ujimu sendiri.

Program diuji dengan **empat belas** test fungsi: tiga terlihat di atas dan
sebelas tersembunyi di dalam domain yang sama. Tujuh test memanggil
`nilai_valid` langsung, tiga memanggil `rekap_nilai`, dan empat memanggil
`hitung_remedial`; setiap fungsi dinilai sendiri, jadi `nilai_valid` harus
benar walaupun `rekap_nilai` memeriksa nilai dengan caranya sendiri.
Test tersembunyi `nilai_valid` memeriksa teks sah dan tidak sah langsung:
nol di depan yang masih dalam batas panjang (termasuk nilai 0) dan yang
melebihi panjang, nilai di atas 100, serta teks bertanda minus. Batas
nilai 0 dan 100 diuji langsung di `nilai_valid` dan juga di
`rekap_nilai`; batas lulus 75 diuji lewat `rekap_nilai` (bukan langsung
di `nilai_valid`). Test `rekap_nilai` juga memeriksa daftar kosong dan
posisi nilai tertinggi. Untuk `hitung_remedial` ada dua **test regresi**
terpisah untuk bug versi rusak (dengan `batas` selain 75 dan panjang
daftar yang berbeda), ditambah satu test daftar nilai kosong dan satu
test dengan `batas` 0. Masukan
dan nilai kembali test tersembunyi tidak ditampilkan (D-36); setelah
evaluasi kamu melihat kode hasil dan deskripsi singkat setiap kasus.

## Deliverable (formulir di aplikasi)

| ID | Isian | Bentuk |
|---|---|---|
| P1 | Program Python (`program.py`) berisi tiga fungsi di atas | Kode Python subset W9–W12 |
| F2 | Tanpa menjalankan program, tuliskan **nomor baris** yang disebut penelusuran balik saat program F2 di bawah berhenti dengan error | Bilangan bulat |
| F3 | Tanpa menjalankan program, tuliskan keluaran program F3 di bawah | Teks, ditulis seperti isinya |
| K4 | Lima soal penjelasan proyek (tentang keputusan dalam tugas ini) | Pilihan tunggal |

Program untuk F2:

```python
data = [12, 7, 9]
i = 0
total = 0
while i <= len(data):
    total += data[i]
    i += 1
print(total)
```

Program untuk F3:

```python
x = 1
langkah = 0
while x < 40:
    x = x * 3
    langkah += 1
print(x, langkah)
```

## Aturan isian

- **F2:** tulis nomor baris sebagai angka saja, misalnya `3`. Bentuk
  `baris 3` tetap **dibaca** untuk nilai, tetapi kehilangan poin format.
  Isian yang bukan angka tidak terbaca. Nol di depan tidak mengubah nilai
  (`03` bernilai 3), berapa pun panjangnya.
- **F3:** tulis isi keluarannya **tanpa** tanda kutip. Bentuk dengan
  sepasang tanda kutip di awal dan akhir tetap **dibaca** untuk nilai,
  tetapi kehilangan poin format. Tanda kutip di bagian lain (tidak
  berpasangan atau di tengah) ikut dibaca sebagai isi dan juga kehilangan
  poin format.
- F2 dan F3 dibandingkan dengan **kunci**, bukan dengan programmu. Fungsi
  dinilai lewat test, terpisah dari F2 dan F3.

## Instruksi

1. Tulis `nilai_valid` lebih dulu: `strip()`, lalu periksa `isdigit()`,
   `len(...) <= 3`, dan nilai ≤ 100 dengan `and`, dengan `int()` di operand
   paling kanan (W11, pelajaran 2 dan 4). Bentuk bersarang dengan beberapa
   `return` juga boleh.
2. Tulis `rekap_nilai` dengan satu `for` atas `daftar` dan akumulator yang
   diberi nilai awal **sebelum** perulangan (pelajaran 2). Panggil
   `nilai_valid` untuk setiap teks.
3. Tulis `return` **sejajar** `for`, bukan di dalamnya (pelajaran 3).
4. Untuk `hitung_remedial`, tulis kasus uji sendiri **sebelum** mengubah
   kode: masukan dan hasil yang diharapkan. Pilih kasus yang menguji elemen
   pertama dan nilai yang tepat sama dengan `batas` (pelajaran 4).
5. Uji ketiga fungsi dengan contoh terlihat **dan** kasus buatanmu sendiri,
   termasuk daftar kosong, `""`, `"-5"`, `"+5"`, `"101"`, `"0085"`, `"085"`, dan
   `"100"`. Untuk menguji sendiri, kamu boleh menambahkan `print(...)`
   sementara di bawah fungsi, tetapi **hapus** sebelum menyerahkan.
6. Isi F2 dan F3, jawab lima soal penjelasan, lalu tekan **Serahkan**
   (dengan konfirmasi).

## Kesalahan umum yang membuat poin hilang

| Kesalahan | Akibat |
|---|---|
| Nama fungsi atau banyak parameter berbeda dari tanda tangan | Fungsi tidak ditemukan → `FAIL_ERROR` |
| Mencetak hasil tanpa `return` | Nilai kembali `None` → `FAIL_OUTPUT` |
| `return` di dalam perulangan | Hanya teks pertama yang dihitung → `FAIL_OUTPUT` |
| Menolak semua nilai bernol di depan | `085` (sah) dianggap tidak sah → `FAIL_OUTPUT` |
| Menghitung panjang sebelum spasi tepi dibuang | Nilai sah berspasi dianggap terlalu panjang → `FAIL_OUTPUT` |
| Tanpa batas panjang sebelum `int()` | `0085` diterima sebagai 85 → `FAIL_OUTPUT`; teks berisi ribuan digit membuat `int()` berhenti dengan `ValueError` |
| `int()` sebelum `isdigit()` | `ValueError` untuk teks berhuruf → `FAIL_ERROR` |
| Lulus memakai `> 75` | Nilai tepat 75 tidak dihitung lulus → `FAIL_OUTPUT` |
| Kunci dict berbeda nama atau urutan, atau nilainya teks | Dict dibandingkan beserta urutan kunci dan tipe → `FAIL_OUTPUT` |
| `hitung_remedial` memakai angka 75, bukan parameter `batas` | Hasil salah untuk batas lain → `FAIL_OUTPUT` |
| `nilai_valid` menolak 0 atau 100 | Batas 0–100 inklusif; `nilai_valid` diuji langsung → `FAIL_OUTPUT` |
| `nilai_valid` menerima tanda minus atau plus | Teks bertanda bukan nilai sah; `nilai_valid` diuji langsung → `FAIL_OUTPUT` |
| `hitung_remedial` tidak mengembalikan `0` untuk daftar kosong, atau mengganti `batas` yang diberikan | Nilai kembali harus bilangan bulat dan memakai `batas` apa adanya → `FAIL_OUTPUT` |
| `hitung_remedial` hanya diperbaiki sebagian | Salah satu test regresi gagal → `FAIL_OUTPUT` |

## Penilaian (MR-A, rincian di `rubric.yaml`)

| Kriteria | Poin | Isi |
|---|---|---|
| K1 Kebenaran fungsional | 60 | Empat belas test fungsi, 50 poin: tujuh test `nilai_valid` × 2, tiga test `rekap_nilai` × 6, dua test regresi `hitung_remedial` × 5, dua test `hitung_remedial` lain × 4; F2 benar 5; F3 benar 5 |
| K2 Kelengkapan deliverable | 20 | P1 berisi kode (6); F2 dapat dibaca (7); F3 dapat dibaca (7) |
| K3 Struktur dan format | 10 | F2 hanya angka (5); F3 tanpa tanda kutip (5). Bentuk dinilai terpisah dari kebenaran nilai di K1: nilai salah dengan bentuk benar tetap mendapat poin K3, dan nilai benar dengan bentuk salah tetap mendapat poin K1 |
| K4 Penjelasan proyek | 10 | 5 soal × 2 poin (komposisi K-A) |
| **Total** | **100** | |

Setiap test dinilai terpisah dengan kode hasil yang sama seperti lab
(`PASS`, `FAIL_OUTPUT`, `FAIL_ERROR`, `FAIL_TIMEOUT`, `FAIL_OUTPUT_LIMIT`,
`NOT_RUN_LEARNER`); batas waktu 200 ms per test (Σ 2.800 ms).
`EVALUATION_ERROR` berarti gangguan sistem, dan evaluasi diulang tanpa skor
0 (D-24 IE-2). Isian yang kosong atau tidak terbaca membuat pemeriksaan
yang membutuhkannya bernilai 0; isian lain tetap dinilai (MR-2). Struktur
kode tidak dinilai; yang dinilai nilai kembali fungsi (D-33 CR-2). Bentuk
setara (validasi bersarang, `while` dengan indeks, nilai tertinggi dari
nilai sah pertama) lulus semua test.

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
remedial: R-KOLEKSI, R-FUNGSI, R-DEBUG, R-AKUM.

## Durasi

90 menit (memahami aturan dan tanda tangan 10, menulis `nilai_valid` dan
`rekap_nilai` 30, mencari dan memperbaiki bug dengan kasus uji 25, F2–F3
5, soal penjelasan 10, memeriksa sebelum menyerahkan 10).
