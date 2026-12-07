---
lesson_id: mod-w11.les-04
practice_id: mod-w11.prac-04
module_id: mod-w11
content_version: "1.1"   # TPL-17 minor: batas panjang dengan len() sebelum int() pada contoh, latihan, dan ringkasan (W11-F05)
title: "Kondisi Bersarang dan Validasi Masukan"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w11-nested-01, comp-w11-validate-01]
prerequisites: [mod-w10]
accessibility:
  diagrams:
    - id: dg-w11-07
      alt: "Diagram alir kondisi bersarang: belah ketupat kedua berada di jalur True belah ketupat pertama."
      long_description: >
        Belah ketupat pertama "anggota?". Jalur False ke kiri menuju kotak
        "daftar dulu". Jalur True ke bawah menuju belah ketupat kedua
        "pinjaman kurang dari 3?". Dari belah ketupat kedua, jalur True menuju
        kotak "boleh pinjam" dan jalur False menuju kotak "batas pinjam
        penuh". Tulisan: kondisi kedua hanya diperiksa bila kondisi pertama
        True.
    - id: dg-w11-08
      alt: "Alur validasi otomatis: strip, isdigit, batas panjang, int, pemeriksaan rentang."
      long_description: >
        Kotak "teks dari input" menuju kotak "strip()". Lalu belah ketupat
        "isdigit()?". Jalur False menuju kotak "tolak: bukan bilangan bulat";
        int() tidak dijalankan. Jalur True menuju belah ketupat "panjang
        paling banyak 3?". Jalur False menuju kotak "tolak: terlalu panjang";
        int() tidak dijalankan. Jalur True menuju kotak "int()", lalu belah
        ketupat "di dalam rentang?". Jalur True menuju "pakai nilai", jalur
        False menuju "tolak: di luar rentang". Catatan: berlaku untuk masukan
        ASCII.
  tables_with_core_data: ["Tabel bersarang dan and", "Tabel pemeriksaan manual dan validasi otomatis", "Tabel pola validasi", "Tabel if k in d", "Tabel miskonsepsi"]
  english_terms: [nested condition, input validation, guard condition, short-circuit evaluation, key, KeyError, IndexError, accumulation]
---

# Pelajaran 4 — Kondisi Bersarang dan Validasi Masukan

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menulis dan menelusuri `if` di dalam `if` (kondisi bersarang), dan
   menentukan pasangan setiap `else` dari indentasinya.
2. Menjelaskan kapan kondisi bersarang setara dengan `and` dan kapan tidak.
3. Memvalidasi masukan **secara otomatis** sebelum `int()`: `strip()`,
   `isdigit()`, batas panjang dengan `len()`, lalu pemeriksaan rentang,
   untuk masukan ASCII.
4. Memakai `len()` dan evaluasi hubung-singkat sebagai pengaman saat
   membaca bagian hasil `split()`.
5. Memakai `if k in d` untuk menambah nilai lama atau memberi nilai awal
   di dict tanpa `KeyError`.

## Mengapa ini penting?

Data dari pengguna sering salah ketik: huruf O di tempat angka nol, kolom
yang hilang, nilai di luar rentang. Di W10 program hanya dapat
**menampilkan** hasil `isdigit()`, lalu tetap memanggil `int()` dan
berhenti dengan `ValueError` bila datanya salah. Dengan `if`, program
sendiri menolak data yang salah **sebelum** mengubahnya. Pola ini dipakai
lagi di lab, di mini-project, dan di capstone W16.

## 1. Kondisi bersarang

*Deskripsi diagram dg-w11-07:* "anggota?" False → daftar dulu; True →
"pinjaman kurang dari 3?" → boleh pinjam / batas pinjam penuh.

```python
anggota = input().strip()
pinjaman = int(input())
if anggota == "ya":
    if pinjaman < 3:
        print("boleh pinjam")
    else:
        print("batas pinjam penuh")
else:
    print("daftar dulu")
print("layanan selesai")
```

Dengan masukan `ya` lalu `3`:

```text
batas pinjam penuh
layanan selesai
```

Aturan menelusurinya:

- Kondisi **luar** (`anggota == "ya"`) diperiksa lebih dulu. Kondisi
  **dalam** (`pinjaman < 3`) hanya diperiksa bila kondisi luar `True`.
- Setiap `else` berpasangan dengan `if` yang **indentasinya sama**, bukan
  dengan `if` terdekat. `else` yang menjorok 4 spasi milik
  `if pinjaman < 3`; `else` yang tidak menjorok milik `if anggota == "ya"`.
- Blok dalam punya indentasi dua tingkat (8 spasi).

Dengan masukan `tidak` lalu `0`, output `daftar dulu` dan `layanan selesai`;
kondisi `pinjaman < 3` tidak diperiksa sama sekali.

## 2. Bersarang atau `and`?

| Kode | Setara? |
|---|---|
| `if a:` lalu di dalamnya `if b:` (tanpa `else` di mana pun) | Ya, setara dengan `if a and b:` |
| Bersarang dengan `else` di dalam atau di luar | Tidak selalu; setiap `else` menangani keadaan yang berbeda |

```python
anggota = "ya"
pinjaman = 1
if anggota == "ya":
    if pinjaman < 3:
        print("boleh pinjam")
if anggota == "ya" and pinjaman < 3:
    print("boleh pinjam")
```

```text
boleh pinjam
boleh pinjam
```

Pakai `and` bila hanya ada satu keputusan "keduanya terpenuhi atau tidak".
Pakai bersarang bila setiap kegagalan perlu pesan yang berbeda, seperti
"daftar dulu" dan "batas pinjam penuh" di bagian 1.

## 3. Validasi otomatis sebelum konversi

*Deskripsi diagram dg-w11-08:* teks → `strip()` → `isdigit()`? False →
tolak (int tidak dijalankan); True → panjang paling banyak 3? False → tolak
(int tidak dijalankan); True → `int()` → di dalam rentang? → pakai /
tolak.

| | W10: pemeriksaan manual | W11: validasi otomatis |
|---|---|---|
| Kode | `print(teks.isdigit())` lalu `int(teks)` | `if teks.isdigit():` lalu, setelah batas panjang, `int(teks)` di dalam blok |
| Siapa yang memutuskan | Orang yang membaca keluaran | Program sendiri |
| Masukan `8O` (huruf O) | Mencetak `False`, lalu `ValueError` | Menjalankan cabang penolakan; `int()` tidak dijalankan |

Dalam contoh ini nilai sah ditulis dengan paling banyak 3 digit (0–100).

```python
teks = input().strip()
if teks.isdigit():
    if len(teks) <= 3:
        nilai = int(teks)
        if nilai <= 100:
            print("nilai diterima:", nilai)
        else:
            print("di luar rentang 0-100")
    else:
        print("terlalu panjang")
else:
    print("bukan bilangan bulat")
```

| Masukan | Output | Alasan |
|---|---|---|
| ` 88 ` | `nilai diterima: 88` | `strip()` membuang spasi; semua digit; 2 karakter; ≤ 100 |
| `8O` | `bukan bilangan bulat` | Huruf O bukan digit; `int()` tidak dijalankan |
| `250` | `di luar rentang 0-100` | Lolos `isdigit()` dan batas panjang, gagal pemeriksaan rentang |
| `0085` | `terlalu panjang` | 4 karakter (nol di depan ikut dihitung); `int()` tidak dijalankan |
| ribuan digit `9` | `terlalu panjang` | Tanpa batas panjang, `int()` berhenti dengan `ValueError` |
| `-3` | `bukan bilangan bulat` | Tanda `-` bukan digit |
| (kosong) | `bukan bilangan bulat` | Teks kosong: `isdigit()` bernilai False |

**Batas domain (W10-F01, W11-F05).** `isdigit()` bernilai True belum
menjamin `int()` berhasil. Pertama, jaminan itu hanya untuk masukan
**ASCII** (digit 0–9): Python juga menganggap karakter seperti `²` sebagai
digit, padahal `int("²")` gagal. Semua masukan kursus ini dibatasi ASCII,
dan batas itu ditulis di setiap spesifikasi. Kedua, teks digit ASCII yang
sangat panjang pun ditolak: CPython yang dipakai untuk verifikasi
(3.10–3.13) menolak teks digit lebih dari 4300 digit (nol di depan ikut
dihitung) dengan `ValueError`. Karena itu validasi memeriksa panjang
dengan `len()` **sebelum** `int()`, dengan batas yang sesuai data: nilai
0–100 cukup 3 digit. Batas dari data jauh lebih kecil daripada batas
Python, sehingga program tidak bergantung pada batas interpreter.

`isdigit()` juga menolak tanda minus dan titik desimal. Itu cocok untuk
data yang memang bilangan bulat tidak negatif (nilai, menit, jumlah
barang). Untuk data yang boleh negatif atau desimal, pemeriksaan ini tidak
cukup, dan kursus ini tidak memakai data seperti itu untuk validasi.

**Bentuk singkat dengan hubung-singkat.** Ketiga pemeriksaan dapat
digabung dengan `and`, asalkan `isdigit()` dan `len()` ditulis di **kiri**
`int()`:

```python
teks = "8O"
if teks.isdigit() and len(teks) <= 3 and int(teks) <= 100:
    print("diterima")
else:
    print("ditolak")
```

```text
ditolak
```

`int(teks)` tidak dijalankan karena operand pertama sudah `False`
(pelajaran 2). Bentuk ini hanya punya satu pesan penolakan; bentuk
bersarang di atas membedakan "bukan bilangan bulat", "terlalu panjang",
dan "di luar rentang".

## 4. Memeriksa bagian hasil `split()`

Baris data berformat `nama;jumlah` (jumlah paling banyak 4 digit) dapat
rusak: pemisahnya hilang, jumlahnya bukan angka, atau jumlahnya terlalu
panjang. Membaca `bagian[1]` dari baris tanpa `;` menimbulkan
`IndexError`, karena list hasil `split` hanya punya satu elemen.

```python
baris = input()
bagian = baris.split(";")
if len(bagian) == 2 and bagian[1].strip().isdigit() and len(bagian[1].strip()) <= 4 and int(bagian[1]) > 0:
    print("data sah:", bagian[0].strip(), int(bagian[1]))
else:
    print("data rusak")
```

| Masukan | Output | Pemeriksaan yang menolak |
|---|---|---|
| `kapur;12` | `data sah: kapur 12` | — |
| `kapur` | `data rusak` | `len(bagian) == 2` False; `bagian[1]` tidak dibaca |
| `kapur;1a` | `data rusak` | `isdigit()` False; `int()` tidak dijalankan |
| `kapur;12345` | `data rusak` | Lebih dari 4 karakter; `int()` tidak dijalankan |
| `kapur;0` | `data rusak` | `int(bagian[1]) > 0` False |

Urutan keempat pemeriksaan **wajib** seperti itu. Setiap pemeriksaan
menjaga pemeriksaan di kanannya: `len(bagian) == 2` menjaga `bagian[1]`,
lalu `isdigit()` dan batas panjang menjaga `int()`. `int(bagian[1])` boleh memakai teks yang belum di-strip karena
`int()` menerima spasi di tepi (W10).

## 5. `if k in d`: menambah nilai lama atau memberi nilai awal

Membaca `d[k]` untuk kunci yang belum ada menimbulkan `KeyError` (W10).
Saat menjumlahkan per kategori, periksa dulu apakah kuncinya sudah ada:

| Keadaan | Yang dilakukan |
|---|---|
| `k in d` True | Tambah nilai lama: `d[k] = d[k] + x` |
| `k in d` False | Beri nilai awal: `d[k] = x` (kunci baru ditambah di akhir) |

```python
poin = {"merah": 10, "biru": 7}
tim = input().strip()
if tim in poin:
    poin[tim] = poin[tim] + 3
else:
    poin[tim] = 3
print(poin)
```

Dengan masukan `kuning`:

```text
{'merah': 10, 'biru': 7, 'kuning': 3}
```

Dengan masukan `biru`, outputnya `{'merah': 10, 'biru': 10}`: nilai lama
ditambah, dan kunci tetap di posisinya (urutan sisipan, W10). Tanpa
`if tim in poin`, baris `poin[tim] = poin[tim] + 3` untuk tim baru
menimbulkan `KeyError`.

## 6. Pratinjau capstone (tidak dinilai di W11)

Capstone W16 membaca baris `tanggal;modul;menit`, memvalidasi formatnya,
dan menjumlahkan menit per modul. Semua bagian keputusan di dalamnya
sudah kamu pelajari minggu ini:

- jumlah bagian dengan `len(...) == 3`;
- angka dengan `isdigit()` **sebelum** `int()`, dan nilainya dengan
  `> 0`;
- penjumlahan per kunci dengan `if k in d`.

W12 menambahkan perulangan dan fungsi, sehingga pemeriksaan yang sama dapat
diulang untuk banyak baris tanpa menyalin kode.

## 7. Contoh terbimbing

**Soal:** Pendaftaran lomba menerima satu baris `nama;umur` (karakter ASCII).
Program dimulai dengan `peserta = {"Ani": 14}`. Baris sah bila tepat dua
bagian, dan umur berupa bilangan bulat 13 sampai 17 yang ditulis dengan
paling banyak 2 digit. Peserta baru dicatat
dengan umurnya. Nama yang sudah terdaftar **tidak** ditimpa; program
mencetak `sudah terdaftar`. Baris yang tidak sah dijawab `ditolak`.
Terakhir, cetak `peserta`.

**Penyelesaian:**

1. `split(";")`, lalu periksa `len`, `isdigit()`, panjang umur, dan
   rentang umur dengan `and`, dalam urutan pengaman (bagian 4). Rentang memakai perbandingan
   berantai (pelajaran 2).
2. Strip nama agar ` Budi ` dan `Budi` dianggap sama.
3. Untuk mencegah data ganda, pakai `not in` (pelajaran 1): catat hanya
   bila nama belum ada.

```python
peserta = {"Ani": 14}
bagian = input().split(";")
if len(bagian) == 2 and bagian[1].strip().isdigit() and len(bagian[1].strip()) <= 2 and 13 <= int(bagian[1]) <= 17:
    nama = bagian[0].strip()
    if nama not in peserta:
        peserta[nama] = int(bagian[1])
    else:
        print("sudah terdaftar")
else:
    print("ditolak")
print(peserta)
```

Dengan masukan ` Budi ; 15`:

```text
{'Ani': 14, 'Budi': 15}
```

Uji juga `Ani;16` (sudah terdaftar), `Citra;12` (di luar rentang), `Dodi`
(tanpa umur), `Eka;1x` (bukan angka), dan `Fajar;015` (lebih dari 2
digit). Kelimanya harus berjalan **tanpa error**, begitu juga umur berisi
ribuan digit.

## 8. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Kondisi dalam selalu diperiksa" | Hanya bila kondisi luar True |
| "`else` berpasangan dengan `if` terdekat di atasnya" | Berpasangan dengan `if` yang indentasinya sama |
| "Mencetak hasil `isdigit()` sudah mencegah ValueError" | Hanya `if` yang mencegah `int()` dijalankan |
| "`isdigit()` True selalu berarti `int()` berhasil" | Tidak: di luar ASCII (`²`) dan untuk teks digit yang sangat panjang (lebih dari 4300 digit di CPython) `int()` gagal; periksa juga panjangnya (W10-F01, W11-F05) |
| "Urutan pemeriksaan di `and` bebas" | Pengaman ditulis di kiri; bila ditukar, error kembali muncul |
| "`d[k] = d[k] + x` aman untuk kunci baru" | `KeyError`; periksa `k in d` dulu |
| "Kunci yang nilainya diubah pindah ke akhir dict" | Posisinya tetap; hanya kunci baru yang ditambah di akhir |

## 9. Latihan terbimbing (`mod-w11.prac-04`, tidak dinilai)

1. Untuk program perpustakaan (bagian 1), tulis output untuk:
   (a) `ya`, `0` (b) `ya`, `5` (c) `tidak`, `5`.
2. Tulis satu `if` dengan `and` yang mencetak `boleh pinjam` pada keadaan
   yang sama persis dengan cabang `boleh pinjam` di bagian 1.
3. Untuk program validasi nilai (bagian 3), tulis output untuk masukan:
   (a) `100` (b) `101` (c) `1.5` (d) `  7` (e) `0085`.
4. Tentukan mana yang aman (tanpa error) untuk semua masukan ASCII:
   (a) `if int(t) > 0 and t.isdigit():` (b) `if t.isdigit() and int(t) > 0:`
   (c) `if t.isdigit() or int(t) > 0:`
   (d) `if t.isdigit() and len(t) <= 3 and int(t) > 0:`
5. Untuk contoh terbimbing, tulis output untuk `Ani;16` dan `Citra;12`.

## 10. Cek pemahaman (tidak dinilai)

- Kapan kondisi bersarang **tidak** dapat diganti satu `and`?
- Mengapa `len(bagian) == 2` harus ditulis sebelum `bagian[1].strip().isdigit()`?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `boleh pinjam` / `layanan selesai` (b) `batas pinjam penuh` /
   `layanan selesai` (c) `daftar dulu` / `layanan selesai`.
2. `if anggota == "ya" and pinjaman < 3: print("boleh pinjam")` (ditulis dua
   baris, dengan `print` menjorok).
3. (a) `nilai diterima: 100` (b) `di luar rentang 0-100`
   (c) `bukan bilangan bulat` (d) `nilai diterima: 7` (e) `terlalu panjang`.
4. Hanya (d). (a) menjalankan `int()` lebih dulu; (b) aman untuk teks yang
   bukan angka, tetapi teks berisi ribuan digit lolos `isdigit()` lalu
   `int()` berhenti dengan `ValueError`; (c) tetap menjalankan `int()` bila
   `isdigit()` False, karena `or` menghitung operand kanan.
5. `Ani;16` → `sudah terdaftar` lalu `{'Ani': 14}` (umur lama tidak
   ditimpa); `Citra;12` → `ditolak` lalu `{'Ani': 14}`.

Cek pemahaman: (1) Bila ada `else` yang menangani kegagalan kondisi luar
dan kegagalan kondisi dalam secara berbeda. (2) Untuk baris tanpa `;`,
`bagian` hanya punya indeks 0; `len(bagian) == 2` yang False membuat
`bagian[1]` tidak pernah dibaca (hubung-singkat).

## Ringkasan

- Bersarang: kondisi dalam hanya diperiksa bila kondisi luar True; `else`
  berpasangan dengan `if` yang indentasinya sama. Tanpa `else`, bersarang
  setara dengan `and`.
- Validasi otomatis (masukan ASCII): `strip()` → `if isdigit()` → batas
  panjang dengan `len()` → `int()` → periksa rentang. Program sendiri yang
  menolak; `int()` tidak dijalankan untuk teks yang bukan angka atau
  terlalu panjang.
- Gabungan dengan `and`: pengaman di kiri (`len` sebelum indeks, `isdigit`
  dan batas panjang sebelum `int`).
- `if k in d`: tambah nilai lama atau beri nilai awal; tanpa `KeyError`.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Kondisi bersarang | nested condition | `if` di dalam blok `if` lain |
| Validasi masukan | input validation | Memeriksa bentuk dan rentang data sebelum dipakai |
| Kondisi pengaman | guard condition | Pemeriksaan di kiri `and` yang mencegah operand kanan error |
| Evaluasi hubung-singkat | short-circuit evaluation | `and`/`or` berhenti menghitung begitu hasilnya pasti |
| Kunci | key | Label untuk mengakses nilai di dict |
| Akumulasi | accumulation | Menambahkan nilai baru ke total yang sudah ada |
| Kondisi | condition | Ekspresi yang bernilai benar atau salah |
| Galat (error) | error | Di sini `ValueError`, `IndexError`, `KeyError` yang dicegah validasi |
