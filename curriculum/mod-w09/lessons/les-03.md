---
lesson_id: mod-w09.les-03
practice_id: mod-w09.prac-03
module_id: mod-w09
content_version: "1.1"   # TPL-17 minor: A-01 (== di W11), kontras int() vs // (review W09-F01)
title: "Variabel, Pemberian Nilai, Input, dan Konversi Tipe"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w09-var-01, comp-w09-input-01]
prerequisites: [mod-w09.les-02]
bridges: [KA-06]            # KA-06.1: `←` (W8) = `=` (Python); `=` bukan perbandingan
accessibility:
  diagrams:
    - id: dg-w09-05
      alt: "Pemberian nilai: ruas kanan dihitung dulu, lalu hasilnya disimpan ke nama di kiri."
      long_description: >
        Baris kode skor = skor + 5. Panah pertama dari ruas kanan
        skor + 5 menuju kotak hitung yang memakai nilai lama skor, yaitu
        10, sehingga hasilnya 15. Panah kedua dari hasil 15 menuju nama
        skor di ruas kiri. Nilai lama 10 dicoret dan diganti 15.
    - id: dg-w09-06
      alt: "Alur input: baris ketikan menjadi teks, lalu diubah menjadi bilangan."
      long_description: >
        Kotak kiri berisi baris yang diketik pengguna, yaitu 45.5. Panah
        berlabel input() menuju kotak tengah berisi teks "45.5" dengan
        tanda kutip dan label str. Panah berlabel float() menuju kotak
        kanan berisi bilangan 45.5 tanpa tanda kutip dan label float.
        Kotak kanan diberi tanda bisa dihitung.
  tables_with_core_data: ["Tabel jembatan notasi W8 ke Python", "Tabel aturan nama variabel", "Tabel penelusuran", "Tabel konversi sah dan tidak sah", "Tabel miskonsepsi"]
  english_terms: [variable, assignment, identifier, trace table, input, string, type conversion, integer, floating-point number, standard input]
---

# Pelajaran 3 — Variabel, Pemberian Nilai, Input, dan Konversi Tipe

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Membuat **variabel** dengan **pemberian nilai** `=` dan memakai
   nilainya dalam ekspresi.
2. Menghubungkan notasi W8 `x ← ekspresi` dengan Python `x = ekspresi`,
   dan menjelaskan mengapa `=` di Python **bukan** perbandingan.
3. Menelusuri nilai variabel baris demi baris dengan **tabel
   penelusuran**, termasuk ketika nilai lama diganti.
4. Membaca input dengan `input()` dan menjelaskan mengapa hasilnya selalu
   **teks (string)**.
5. Mengubah teks menjadi bilangan dengan `int()` atau `float()`, dan
   mengenali teks yang **tidak dapat** dikonversi.

## Mengapa ini penting?

Program di pelajaran 1–2 selalu menghasilkan keluaran yang sama karena
semua bilangannya ditulis langsung di kode. Program yang berguna menerima
**data dari pengguna** dan **mengingat** hasil perhitungan untuk dipakai
lagi. Dua kemampuan itu dipelajari sekarang: variabel untuk mengingat,
`input()` untuk menerima data. Lab dan mini-project W9 seluruhnya memakai
pola "baca input → ubah jenisnya → hitung → tampilkan".

## 1. Variabel dan pemberian nilai

**Variabel** adalah **nama** yang menyimpan (menunjuk) sebuah nilai.
Variabel dibuat dengan **pemberian nilai** (*assignment*):

```text
nama_variabel = ekspresi
```

*Deskripsi diagram dg-w09-05:* pada `skor = skor + 5`, ruas kanan dihitung
dengan nilai lama (10) menjadi 15, lalu 15 disimpan ke `skor`
menggantikan 10.

Python menjalankan pemberian nilai dalam **dua langkah** yang urutannya
penting:

1. **Hitung ruas kanan** sampai menjadi satu nilai, memakai nilai
   variabel **saat ini**.
2. **Simpan** nilai itu ke nama di ruas kiri. Bila nama itu sudah punya
   nilai, **nilai lama diganti** dan hilang.

```python
harga_tiket = 4500
penonton = 3
pendapatan = harga_tiket * penonton
print("pendapatan:", pendapatan)
```

Keluaran:

```text
pendapatan: 13500
```

Pemberian nilai sendiri **tidak menampilkan apa pun**. Baris 1–3 tidak
menghasilkan keluaran; hanya `print` yang menampilkan.

### Jembatan dari W8: `←` menjadi `=`

Di W8 kamu menulis pemberian nilai dengan panah `←`. Python memakai
tanda `=` untuk **perintah yang sama**.

| Notasi langkah W8 | Python W9 | Arti |
|---|---|---|
| `volume ← p × l × t` | `volume = p * l * t` | Hitung `p * l * t`, simpan ke `volume` |
| `n ← n + 1` | `n = n + 1` | Ambil nilai `n` sekarang, tambah 1, simpan lagi ke `n` |
| `jumlah ← 0` | `jumlah = 0` | Beri `jumlah` nilai awal 0 |
| `Output: volume` | `print(volume)` | Tampilkan nilai `volume` |

**`=` di Python bukan tanda "sama dengan" matematika dan bukan
perbandingan.** Ia selalu berarti "simpan nilai ruas kanan ke nama di ruas
kiri". Karena itu:

- `n = n + 1` sah dan bermakna (di matematika mustahil);
- `5 = n` **tidak sah** (`SyntaxError`), karena ruas kiri harus sebuah
  nama tempat menyimpan, bukan bilangan;
- untuk **membandingkan** apakah dua nilai sama, Python memakai operator
  lain (`==`) yang dipelajari di W11 saat membahas kondisi.

Membaca `x = 7` dengan suara keras sebaiknya: "**x diberi nilai 7**",
bukan "x sama dengan 7".

### Aturan nama variabel

| Aturan | Sah | Tidak sah |
|---|---|---|
| Hanya huruf, angka, dan garis bawah `_` | `nilai_akhir`, `x2` | `nilai-akhir` (dibaca sebagai pengurangan), `harga$` |
| Tidak diawali angka | `kelas9` | `9kelas` |
| Tanpa spasi | `jumlah_siswa` | `jumlah siswa` |
| Bukan kata kunci Python | `jumlah` | `import`, `if`, `for` (kata yang punya arti khusus) |
| Huruf besar dan kecil berbeda | `umur` dan `Umur` adalah **dua** variabel berbeda | |

Kebiasaan yang disarankan (bukan aturan wajib, tetapi dipakai di seluruh
kursus): huruf kecil, kata dipisah garis bawah (`harga_satuan`), dan
nama yang **menjelaskan isi** (`jarak_km` lebih baik daripada `j`).
Jangan memakai nama fungsi bawaan seperti `print` atau `input` sebagai
nama variabel; setelah itu fungsi aslinya tidak dapat dipakai lagi.

### Memakai variabel yang belum diberi nilai

Variabel baru ada **setelah** baris pemberian nilainya dijalankan.
Memakainya lebih dulu menimbulkan `NameError`:

```python
# SENGAJA-SALAH: diskon dipakai sebelum diberi nilai
harga = 20000
bayar = harga - diskon
diskon = 2000
print(bayar)
```

Program ini berhenti di baris 3 dengan `NameError`, walaupun `diskon`
diberi nilai di baris 4. Interpreter menjalankan baris berurutan dan
tidak "melihat ke bawah". Perbaikannya: pindahkan `diskon = 2000` ke
atas baris yang memakainya.

## 2. Menelusuri nilai variabel

**Tabel penelusuran** (*trace table*) mencatat nilai setiap variabel
**setelah** setiap baris dijalankan. Ini cara paling andal untuk
memperkirakan keluaran program, dan cara yang akan kamu pakai untuk
mencari kesalahan.

```python
a = 4
b = a * 3
a = b - a
b = b + 1
print(a, b)
```

| Baris | Kode | `a` | `b` | Keluaran |
|---|---|---|---|---|
| 1 | `a = 4` | 4 | belum ada | |
| 2 | `b = a * 3` | 4 | 12 | |
| 3 | `a = b - a` | 8 | 12 | |
| 4 | `b = b + 1` | 8 | 13 | |
| 5 | `print(a, b)` | 8 | 13 | `8 13` |

Hal penting dari tabel ini:

- Di baris 3, ruas kanan `b - a` memakai `a` **lama** (4), sehingga hasilnya
  `12 - 4 = 8`. Baru setelah itu `a` diganti menjadi 8.
- Di baris 2, `b` dihitung dari `a` **saat itu**. Ketika `a` berubah di
  baris 3, nilai `b` **tidak ikut berubah**. Pemberian nilai menyimpan
  **hasil**, bukan rumus. Ini berbeda dari rumus di sel spreadsheet yang
  dihitung ulang otomatis.

### Contoh penelusuran: menukar dua nilai

Misalkan `kiri = 5` dan `kanan = 9`, dan kita ingin menukar isinya.
Percobaan pertama yang sering ditulis pemula:

```python
kiri = 5
kanan = 9
kiri = kanan
kanan = kiri
print(kiri, kanan)
```

Keluarannya `9 9`, bukan `9 5`: nilai 5 hilang di baris 3 karena
ditimpa. Solusinya memakai variabel bantu yang **menyimpan nilai lama
dulu**:

```python
kiri = 5
kanan = 9
simpan = kiri
kiri = kanan
kanan = simpan
print(kiri, kanan)
```

Keluaran: `9 5`. Telusuri sendiri dengan tabel untuk meyakinkan dirimu.

## 3. Membaca input dengan `input()`

*Deskripsi diagram dg-w09-06:* baris ketikan `45.5` → `input()` → teks
`"45.5"` (`str`) → `float()` → bilangan `45.5` yang dapat dihitung.

`input()` adalah fungsi bawaan yang **menunggu satu baris** dari
pengguna, lalu menghasilkan baris itu sebagai **teks (string)**, tanpa
karakter pindah baris di ujungnya. Setiap pemanggilan `input()` membaca
**baris berikutnya**.

```python
nama = input()
kota = input()
print(nama, "tinggal di", kota)
```

Jika pengguna mengetik dua baris berikut:

```text
Nadia
Bogor
```

keluarannya:

```text
Nadia tinggal di Bogor
```

### Mengapa `input()` di kursus ini tanpa teks petunjuk

`input()` dapat diberi teks petunjuk, misalnya teks "Nama kamu: " di
dalam kurung. Teks petunjuk itu **ditampilkan sebagai keluaran**. Di lab
dan mini-project, pemeriksa otomatis membandingkan **seluruh** keluaran
programmu dengan keluaran yang diharapkan; teks petunjuk yang tidak
diminta membuat keluaran berbeda sehingga test gagal. Karena itu, **di
seluruh lab dan mini-project W9 selalu tulis `input()` tanpa isi di dalam
kurung**. Urutan dan arti setiap baris input dijelaskan di spesifikasi
soal.

### Hasil `input()` selalu teks

Walaupun pengguna mengetik angka, `input()` menghasilkan **teks** yang
kebetulan berisi karakter angka. Teks tidak dapat dihitung secara
aritmetika seperti bilangan:

```python
a = input()
b = input()
print(a + b)
```

Bila input `12` lalu `5`, keluarannya:

```text
125
```

`+` pada dua teks **menyambung** teks (pelajaran 1), jadi `"12" + "5"`
menjadi `"125"`. Programnya tidak error, tetapi hasilnya salah. Ini salah
satu kesalahan paling sering di minggu pertama pemrograman.

## 4. Konversi tipe: `int()` dan `float()`

**Konversi tipe** (*type conversion*) mengubah nilai dari satu jenis ke
jenis lain.

| Fungsi | Mengubah teks menjadi | Contoh | Hasil |
|---|---|---|---|
| `int(teks)` | bilangan bulat | `int("42")` | `42` |
| `float(teks)` | bilangan desimal | `float("2.75")` | `2.75` |

Program penjumlahan yang benar:

```python
a = int(input())
b = int(input())
print(a + b)
```

Dengan input `12` lalu `5`, keluarannya `17`.

Baris `a = int(input())` memuat dua pemanggilan fungsi bersarang. Python
menjalankan yang **paling dalam dulu**: `input()` membaca teks `"12"`,
lalu `int("12")` mengubahnya menjadi `12`, lalu `12` disimpan ke `a`.

### Teks yang sah dan tidak sah

Konversi hanya berhasil bila **seluruh** teks (spasi di awal dan akhir
diabaikan) merupakan penulisan bilangan yang sah untuk jenis itu. Bila
tidak, program berhenti dengan **`ValueError`**.

| Kode | Hasil | Alasan |
|---|---|---|
| `int("250")` | `250` | |
| `int("-8")` | `-8` | Tanda minus boleh |
| `int(" 31 ")` | `31` | Spasi di awal/akhir diabaikan |
| `int("4.0")` | `ValueError` | `int()` dari **teks** tidak menerima titik desimal |
| `int("sepuluh")` | `ValueError` | Bukan angka |
| `int("")` | `ValueError` | Teks kosong (pengguna langsung menekan Enter) |
| `float("6")` | `6.0` | Bilangan bulat boleh; hasilnya `float` |
| `float("-0.25")` | `-0.25` | |
| `float("1,25")` | `ValueError` | Python memakai titik, bukan koma |
| `float("1.2.3")` | `ValueError` | Lebih dari satu titik |

Hubungan dengan W5 (aturan NB-5): di W5 **koma** adalah tanda desimal
(`7,5`) dan **titik** adalah pemisah ribuan (`4.200` = empat ribu dua
ratus). Python memakai aturan yang **berbeda**:

| Yang dimaksud | Penulisan W5 (NB-5) | Penulisan untuk Python |
|---|---|---|
| tujuh setengah | `7,5` | `7.5` |
| empat ribu dua ratus | `4.200` atau `4200` | `4200` (tanpa pemisah ribuan) |

Hati-hati: bila kamu mengetik `4.200` untuk program Python dengan maksud
"empat ribu dua ratus", `float("4.200")` menghasilkan `4.2` (empat koma
dua) tanpa error, dan `int("4.200")` menghasilkan `ValueError`. Saat
**mengetik input atau menulis bilangan di kode Python**, pakai titik
hanya untuk desimal dan jangan memakai pemisah ribuan.

Di W9 `ValueError` hanya **dibaca dan dipahami** (pelajaran 4), tidak
dicegah atau ditangani. Domain input setiap soal lab menjamin teks yang
diberikan selalu sah.

### Memilih `int()` atau `float()`

| Situasi | Pilihan | Alasan |
|---|---|---|
| Data pasti bilangan bulat (jumlah orang, jumlah barang) | `int()` | Keluaran tidak berakhiran `.0` |
| Data **boleh** berisi desimal (berat, jarak, suhu) | `float()` | `int()` akan gagal pada `"2.5"` |

Bacalah **domain input** di spesifikasi soal. Bila domain menyebut
"bilangan desimal" atau memberi contoh seperti `0.5`, gunakan `float()`.
Memakai `int()` untuk data seperti itu membuat program berhenti dengan
`ValueError` pada sebagian test.

### Catatan: `int()` dari bilangan desimal

`int()` juga dapat menerima **bilangan** `float` (bukan teks). Hasilnya
bagian bulatnya, dengan membuang bagian desimal ke arah nol:
`int(7.9)` bernilai `7` dan `int(-3.5)` bernilai `-3`. Ini berbeda dari
`int("7.9")` yang menghasilkan `ValueError`, dan juga berbeda dari `//`
(pelajaran 2) yang membulatkan **ke bawah**: `-7 // 2` bernilai `-4`. Di W9 kamu jarang membutuhkannya; yang penting adalah
mengonversi teks input dengan fungsi yang tepat.

## 5. Contoh terbimbing

**Soal:** Sebuah sepeda motor melaju dengan kecepatan tetap. Program
menerima dua baris input: kecepatan (km/jam, boleh desimal) lalu lama
perjalanan (jam, boleh desimal). Tampilkan jarak tempuh dengan format
`jarak: ...`.

**Penyelesaian:**

1. Input: dua baris, keduanya boleh desimal → `float(input())` dua kali,
   dalam urutan yang ditentukan (kecepatan dulu).
2. Proses: `jarak = kecepatan * waktu` (W8: `jarak ← kecepatan × waktu`).
3. Output: `print("jarak:", jarak)`.
4. Periksa dengan contoh yang mudah dihitung manual.

```python
# Jarak tempuh dari kecepatan dan waktu
kecepatan = float(input())
waktu = float(input())
jarak = kecepatan * waktu
print("jarak:", jarak)
```

| Input | Perhitungan manual | Keluaran |
|---|---|---|
| `45.5` lalu `2` | 45,5 × 2 = 91 | `jarak: 91.0` |
| `60` lalu `1.5` | 60 × 1,5 = 90 | `jarak: 90.0` |
| `30` lalu `0.25` | 30 × 0,25 = 7,5 | `jarak: 7.5` |

Keluarannya selalu `float` (berakhiran `.0` bila bulat) karena kedua
input dikonversi dengan `float()`.

**Periksa diri:** bila baris 2 ditulis `kecepatan = int(input())`, input
`45.5` menghentikan program di baris 2 dengan `ValueError`.

## 6. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`x = 7` artinya x sama dengan 7, seperti persamaan" | `=` memberi nilai: simpan 7 ke `x` |
| "`=` dapat dipakai untuk membandingkan" | `=` hanya pemberian nilai; perbandingan memakai operator lain (W11) |
| "Setelah `b = a * 3`, `b` ikut berubah bila `a` berubah" | `b` menyimpan **hasil** saat baris itu dijalankan |
| "Variabel boleh dipakai sebelum diberi nilai asalkan diberi nilai di bawahnya" | Baris dijalankan berurutan; pemakaian lebih dulu menimbulkan `NameError` |
| "`input()` menghasilkan bilangan bila yang diketik angka" | `input()` selalu menghasilkan teks |
| "`"12" + "5"` sama dengan 17" | Menyambung teks: `"125"` |
| "`int("4.0")` menghasilkan 4" | `ValueError`; teks bertitik desimal perlu `float()` |
| "Bilangan desimal diketik dengan koma" | Python memakai titik: `2.5` |
| "Teks petunjuk di `input()` membantu pemeriksa" | Di lab, teks petunjuk ikut keluaran dan membuat test gagal |

## 7. Latihan terbimbing (`mod-w09.prac-03`, tidak dinilai)

1. Buat tabel penelusuran dan tentukan keluarannya:

   ```python
   u = 6
   v = u + 2
   u = u * v
   v = v - 1
   print(u, v)
   ```

2. Tulis padanan Python untuk langkah W8 berikut:
   `saldo ← 50000`, `saldo ← saldo − 12000`, `Output: saldo`.
3. Mana nama variabel yang sah? (a) `harga_baru` (b) `2harga` (c) `harga baru`
   (d) `Harga` (e) `harga-baru` (f) `_harga`
4. Tentukan hasil atau tuliskan `ValueError`: (a) `int("75")`
   (b) `float("75")` (c) `int("7.5")` (d) `float("0.125")`
   (e) `int("1 000")` (f) `float("4,0")`
5. Program berikut seharusnya menampilkan total dua harga. Dengan input
   `3000` lalu `2500`, keluarannya `30002500`. Jelaskan penyebabnya dan
   perbaiki.

   ```python
   harga1 = input()
   harga2 = input()
   print(harga1 + harga2)
   ```

6. Tulis program yang membaca jumlah menit (bilangan bulat) dan
   menampilkan `jam: ...` lalu `menit: ...` (gunakan `//` dan `%` dari
   pelajaran 2). Input contoh `200` → `jam: 3`, `menit: 20`.

## 8. Cek pemahaman (tidak dinilai)

- Mengapa `n = n + 1` sah di Python tetapi tidak benar sebagai persamaan
  matematika?
- Program membaca berat dengan `int(input())`. Untuk input `3` program
  berjalan benar. Mengapa program itu tetap dianggap salah?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. | Baris | `u` | `v` |
   |---|---|---|
   | 1 | 6 | belum ada |
   | 2 | 6 | 8 |
   | 3 | 48 | 8 |
   | 4 | 48 | 7 |

   Keluaran `48 7`.
2. `saldo = 50000`, `saldo = saldo - 12000`, `print(saldo)`. Keluaran
   `38000`.
3. Sah: (a), (d), (f). Tidak sah: (b) diawali angka, (c) ada spasi,
   (e) tanda `-` dibaca sebagai pengurangan. Catatan: (d) `Harga` sah
   tetapi berbeda dari `harga`.
4. (a) `75` (b) `75.0` (c) `ValueError` (d) `0.125` (e) `ValueError`
   (spasi di tengah) (f) `ValueError` (koma).
5. `input()` menghasilkan teks, dan `+` menyambung teks. Perbaikan:

   ```python
   harga1 = int(input())
   harga2 = int(input())
   print(harga1 + harga2)
   ```

   Keluaran `5500`.
6. Salah satu jawaban:

   ```python
   menit_total = int(input())
   print("jam:", menit_total // 60)
   print("menit:", menit_total % 60)
   ```

Cek pemahaman: (1) `=` adalah perintah "hitung ruas kanan dengan nilai
lama, lalu simpan ke ruas kiri", bukan pernyataan bahwa dua sisi sama.
(2) Domain berat memuat bilangan desimal seperti `2.5`; untuk input itu
`int()` menghasilkan `ValueError`. Program harus benar untuk **seluruh**
domain input, bukan hanya untuk contoh yang kebetulan dicoba.

## Ringkasan

- **Variabel** = nama yang menyimpan nilai; dibuat dengan **pemberian
  nilai** `nama = ekspresi`.
- Ruas kanan dihitung dulu dengan nilai **saat ini**, lalu disimpan; nilai
  lama diganti. `←` di W8 sama dengan `=` di Python; `=` bukan
  perbandingan.
- Variabel menyimpan **hasil**, bukan rumus. Gunakan tabel penelusuran.
- `input()` membaca satu baris sebagai **teks**; di lab selalu tanpa teks
  petunjuk.
- `int()` dan `float()` mengubah teks menjadi bilangan; teks yang tidak
  sah menghasilkan `ValueError`. Desimal diketik dengan titik.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Variabel | variable | Nama yang menyimpan sebuah nilai |
| Pemberian nilai | assignment | Perintah `=` yang menyimpan hasil ruas kanan ke nama di ruas kiri (W8: `←`) |
| Tabel penelusuran | trace table | Tabel nilai variabel setelah setiap baris dijalankan |
| Teks (string) | string (`str`) | Jenis nilai berupa urutan karakter; hasil `input()` |
| Bilangan bulat | integer (`int`) | Bilangan tanpa bagian desimal; hasil `int()` |
| Bilangan desimal | floating-point number (`float`) | Bilangan dengan titik desimal; hasil `float()` |
| Konversi tipe | type conversion | Mengubah nilai dari satu jenis ke jenis lain, misalnya teks ke bilangan |
| Masukan standar | standard input | Sumber baris yang dibaca `input()` (ketikan pengguna atau data test) |
| Galat (error) | error | Kesalahan yang membuat program ditolak atau berhenti |
