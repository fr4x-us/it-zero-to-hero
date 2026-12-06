---
lesson_id: mod-w10.les-01
practice_id: mod-w10.prac-01
module_id: mod-w10
content_version: "1.2"   # TPL-17 minor: 1.1 batas domain digit ASCII, pemeriksaan manual vs validasi otomatis (W10-F01); 1.2 aturan bool() lengkap untuk list/dict kosong (W10-F02); tanda + pada int(teks) (audit horizontal)
title: "Tipe Data, type(), Nilai Boolean, dan Konversi Lengkap"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w10-type-01, comp-w10-convert-01]
prerequisites: [mod-w09]
bridges: [KA-07]            # KA-07.1: nilai W6 1/0 dan BENAR/SALAH → True/False
accessibility:
  diagrams:
    - id: dg-w10-01
      alt: "Empat kotak tipe data dengan contoh nilainya."
      long_description: >
        Empat kotak berjajar. Kotak int berisi 2024 dan -3. Kotak float
        berisi 0.75 dan 2024.0. Kotak str berisi "halo" dan "2024" dengan
        tanda kutip. Kotak bool berisi True dan False. Di bawahnya
        tulisan: bentuk penulisan menentukan tipe; "2024" dan 2024
        berbeda tipe.
    - id: dg-w10-02
      alt: "Alur memeriksa teks lalu mengonversinya."
      long_description: >
        Tiga kotak berpanah. Kotak pertama teks dari input dengan spasi,
        " 15 ". Panah berlabel strip() ke kotak kedua "15". Panah
        berlabel isdigit() bernilai True ke kotak ketiga bilangan 15
        hasil int(). Cabang samping: teks "1,5" dengan isdigit() bernilai
        False diberi tanda: jangan dikonversi dengan int(). Catatan di
        bawah alur: jaminan ini berlaku untuk masukan berkarakter keyboard
        biasa (digit ASCII 0–9).
  tables_with_core_data: ["Tabel empat tipe dasar", "Tabel tipe hasil operasi", "Tabel jembatan Boolean W6", "Tabel konversi", "Tabel isdigit", "Tabel batas domain isdigit", "Tabel pemeriksaan manual dan validasi otomatis", "Tabel miskonsepsi"]
  english_terms: [data type, integer, floating-point number, string, Boolean value, type conversion, truthiness, ValueError, TypeError, ASCII character, input validation]
---

# Pelajaran 1 — Tipe Data, type(), Nilai Boolean, dan Konversi Lengkap

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menyebutkan empat **tipe data** dasar Python (`int`, `float`, `str`,
   `bool`) dan menentukan tipe sebuah nilai dari cara penulisannya.
2. Memakai `type()` untuk melihat tipe sebuah nilai, dan memperkirakan
   tipe **hasil** sebuah operasi.
3. Menghubungkan nilai Boolean W6 (1/0, BENAR/SALAH) dengan `True` dan
   `False` di Python.
4. Mengonversi antartipe dengan `int()`, `float()`, `str()`, dan `bool()`,
   serta menjelaskan kapan konversi gagal (`ValueError`).
5. Memeriksa teks dengan `strip()` dan `isdigit()` **sebelum** mengubahnya
   dengan `int()`, dan menjelaskan batasnya: jaminan berlaku untuk masukan
   ASCII (digit 0–9), dan di W10 hasil pemeriksaan hanya ditampilkan.

## Mengapa ini penting?

Di W9 kamu sudah mengalami dua hal yang terjadi karena **tipe**:
`input()` selalu menghasilkan teks, dan `"12" + "5"` menghasilkan `"125"`.
Setiap nilai di Python punya tipe, dan tipe menentukan **apa yang boleh
dilakukan** terhadap nilai itu serta **apa hasilnya**. Programmer yang
memahami tipe dapat memperkirakan perilaku program sebelum menjalankannya,
dan dapat mencegah error konversi sebelum terjadi. Kemampuan memeriksa teks
sebelum mengonversi adalah dasar validasi data di mini-project W10 dan di
capstone W16.

## 1. Empat tipe data dasar

*Deskripsi diagram dg-w10-01:* int (2024, -3), float (0.75, 2024.0), str
("halo", "2024"), bool (True, False); bentuk penulisan menentukan tipe.

| Tipe | Nama Indonesia | Cara mengenali | Contoh |
|---|---|---|---|
| `int` | bilangan bulat | angka tanpa titik desimal, boleh diawali `-` | `2024`, `0`, `-3` |
| `float` | bilangan desimal | angka dengan titik desimal | `0.75`, `2024.0`, `-0.5` |
| `str` | teks (string) | di antara tanda kutip `"..."` atau `'...'` | `"halo"`, `"2024"`, `""` |
| `bool` | nilai Boolean | tepat `True` atau `False` (huruf awal besar, tanpa kutip) | `True`, `False` |

Perhatikan tiga pasangan yang sering tertukar:

- `2024` (`int`) dan `"2024"` (`str`): tanda kutip mengubah bilangan menjadi
  teks yang **kebetulan** berisi digit.
- `2024` (`int`) dan `2024.0` (`float`): nilainya sama, tipenya berbeda.
- `True` (`bool`) dan `"True"` (`str`): tanpa kutip berarti nilai Boolean;
  dengan kutip berarti teks empat huruf.

`""` (dua tanda kutip tanpa isi) adalah **teks kosong**: tipenya `str`,
panjangnya nol.

## 2. Melihat tipe dengan `type()`

Fungsi bawaan `type()` menghasilkan tipe dari nilai yang diberikan.

```python
print(type(2024))
print(type(0.75))
print(type("2024"))
print(type(False))
```

Keluaran:

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

Kata `class` di keluaran adalah istilah Python untuk "jenis". Untuk kursus
ini, `<class 'int'>` cukup dibaca "tipe int".

`type()` paling berguna ketika kamu **tidak yakin** tipe sebuah variabel,
misalnya hasil `input()` atau hasil sebuah perhitungan:

```python
jawaban = input()
print(type(jawaban))
```

Apa pun yang diketik pengguna, keluarannya selalu `<class 'str'>`.

## 3. Tipe hasil operasi

Tipe **hasil** sebuah operasi ditentukan oleh operator dan tipe operandnya.

| Operasi | Contoh | Hasil | Tipe hasil |
|---|---|---|---|
| `int` dengan `int` (`+ - * // % **`) | `7 * 6` | `42` | `int` |
| Pembagian `/` apa pun | `9 / 3` | `3.0` | `float` |
| `int` dengan `float` | `4 + 0.5` | `4.5` | `float` |
| `str` + `str` | `"ma" + "kan"` | `"makan"` | `str` (penggabungan) |
| `str` * `int` | `"ha" * 3` | `"hahaha"` | `str` (pengulangan) |
| `str` + `int` | `"Kelas " + 9` | — | **TypeError** |

Baris terakhir penting: Python **tidak** menebak apakah kamu ingin
menjumlah atau menggabung. Teks dan bilangan tidak dapat digabung dengan
`+`; program berhenti dengan `TypeError` (jenis error untuk operasi yang
tidak cocok dengan tipe nilainya). Solusinya adalah **konversi**
(bagian 5) atau f-string (pelajaran 3).

```python
# SENGAJA-SALAH: teks digabung dengan bilangan
kelas = 9
print("Kelas " + kelas)
```

```text
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    print("Kelas " + kelas)
TypeError: can only concatenate str (not "int") to str
```

Seperti di W9, yang penting dibaca adalah **jenis error** (`TypeError`) dan
**nomor baris** (3).

## 4. Nilai Boolean: jembatan dari W6

Di W6 kamu memakai nilai logika dengan dua penulisan: **1/0** dan
**BENAR/SALAH**. Python memakai tipe `bool` dengan dua nilai saja.

| W6 (biner) | W6 (kata) | Python | Catatan |
|---|---|---|---|
| 1 | BENAR | `True` | Huruf **T** besar, tanpa tanda kutip |
| 0 | SALAH | `False` | Huruf **F** besar, tanpa tanda kutip |

Penulisan harus persis. `true` (huruf kecil) bukan nilai Boolean: Python
menganggapnya nama variabel, sehingga muncul `NameError`. `"True"` dengan
tanda kutip adalah teks, bukan Boolean.

Di W10, nilai Boolean paling sering muncul sebagai **hasil pemeriksaan**,
misalnya operator `in` yang memeriksa apakah sebuah teks ada di dalam teks
lain:

```python
print("ma" in "lima")
print("mu" in "lima")
print(type("ma" in "lima"))
```

```text
True
False
<class 'bool'>
```

Operator perbandingan (`==`, `<`, `>`, dan lainnya) serta operator logika
`and`, `or`, `not` yang memetakan tabel kebenaran W6 dipelajari di **W11**
(Kondisi), karena di sanalah nilai Boolean dipakai untuk memilih langkah
program.

## 5. Konversi tipe lengkap

**Konversi tipe** mengubah nilai dari satu tipe ke tipe lain. W9 sudah
memakai `int()` dan `float()` untuk teks masukan. W10 melengkapinya dengan
`str()` dan `bool()`.

| Fungsi | Contoh | Hasil | Catatan |
|---|---|---|---|
| `int(teks)` | `int("2024")` | `2024` | Teks harus bilangan bulat yang ditulis dengan digit; boleh tanda `-` atau `+` di depan dan spasi di tepi |
| `int(float)` | `int(3.99)` | `3` | Bagian desimal **dibuang** ke arah nol (bukan dibulatkan) |
| `float(teks)` | `float("0.75")` | `0.75` | Titik desimal, bukan koma |
| `float(int)` | `float(8)` | `8.0` | |
| `str(nilai)` | `str(2024)` | `"2024"` | Selalu berhasil, untuk tipe apa pun |
| `str(nilai)` | `str(True)` | `"True"` | |
| `bool(bilangan)` | `bool(-3)`, `bool(0)` | `True`, `False` | `False` hanya untuk nol |
| `bool(teks)` | `bool("a")`, `bool("")` | `True`, `False` | `False` hanya untuk teks kosong |
| `bool(list atau dict)` | `bool([])`, `bool({})`, `bool([0])` | `False`, `False`, `True` | `False` hanya untuk list kosong dan dict kosong (list dan dict: pelajaran 4) |

Aturan `bool()` sering mengejutkan: `bool()` **tidak** membaca isi teks.
`bool("False")` bernilai `True`, karena teks `"False"` tidak kosong (berisi
lima huruf). Aturan lengkapnya untuk nilai di W10: `bool()` bernilai
`False` **hanya** untuk nilai nol atau kosong, yaitu `False`, `0`, `0.0`,
teks kosong `""`, list kosong `[]`, dan dict kosong `{}` (juga hasil
`keys()`/`values()` dari dict kosong). Semua nilai lain bernilai `True`.
Isi tidak dibaca: `bool([0])` dan `bool("False")` bernilai `True` karena
tidak kosong.

`str()` memperbaiki masalah `TypeError` di bagian 3:

```python
kelas = 9
print("Kelas " + str(kelas))
print("Kelas " + str(kelas + 1))
```

```text
Kelas 9
Kelas 10
```

### Kapan konversi gagal: `ValueError`

`int()` dan `float()` dari **teks** gagal bila teks itu bukan penulisan
bilangan yang sah. Program berhenti dengan `ValueError`. Di W10 kesalahan
ini **dibaca dan dicegah dengan pemeriksaan** (bagian 6), tidak ditangani
dengan cara lain.

| Kode | Hasil | Alasan |
|---|---|---|
| `int("15.0")` | `ValueError` | `int()` dari teks tidak menerima titik |
| `int("lima")` | `ValueError` | Bukan digit |
| `int("")` | `ValueError` | Teks kosong |
| `float("2,5")` | `ValueError` | Koma bukan tanda desimal Python |
| `float("  2.5 ")` | `2.5` | Spasi di tepi diabaikan |
| `int(float("15.0"))` | `15` | Dua langkah: teks → float → int |

Baris terakhir menunjukkan cara mengubah teks berisi desimal menjadi
bilangan bulat: ubah dulu ke `float`, lalu ke `int` (bagian desimal
dibuang).

## 6. Memeriksa sebelum mengonversi: `strip()` dan `isdigit()`

*Deskripsi diagram dg-w10-02:* teks `" 15 "` → `strip()` → `"15"` →
`isdigit()` bernilai `True` → `int()` menghasilkan 15; teks `"1,5"` →
`isdigit()` bernilai `False` → jangan dikonversi dengan `int()`. Alur ini
berlaku untuk masukan berkarakter keyboard biasa (digit ASCII 0–9).

`isdigit()` adalah **metode** teks (perintah yang ditulis setelah titik,
`teks.isdigit()`). Hasilnya `True` bila teks tidak kosong **dan setiap**
karakternya dianggap **digit oleh Python**; selain itu `False`. Untuk
karakter yang dapat diketik di keyboard biasa (karakter **ASCII**: huruf
Latin, angka, spasi, tanda baca), satu-satunya digit adalah `0`–`9`.

| Teks (karakter ASCII) | `.isdigit()` | Aman untuk `int()`? |
|---|---|---|
| `"15"` | `True` | Ya |
| `"0050"` | `True` | Ya, hasilnya `50` (nol di depan dibuang) |
| `" 15 "` | `False` | Spasi bukan digit: **strip dulu** |
| `"1,5"` | `False` | Tidak |
| `"-4"` | `False` | `int("-4")` sebenarnya sah, tetapi `isdigit()` menolak tanda minus |
| `""` | `False` | Tidak |

Jadi, untuk teks ASCII, `isdigit()` adalah pemeriksaan **bilangan bulat
tidak negatif** yang ditulis dengan digit 0–9. Itu cocok untuk data seperti
umur, jumlah barang, atau menit: semuanya tidak pernah negatif.

### Batas domain: digit menurut Python tidak hanya 0–9

Python juga menganggap sebagian karakter **non-ASCII** sebagai digit,
misalnya angka pangkat `²` (seperti pada "m²"). Sebagian karakter itu
**tidak** dapat diubah oleh `int()`:

| Teks | `.isdigit()` | `int(teks)` |
|---|---|---|
| `"²"` | `True` | `ValueError` |
| `"15²"` | `True` | `ValueError` |

Jadi `isdigit()` bernilai `True` **tidak selalu** berarti `int()` berhasil.
Jaminan "`strip()` → `isdigit()` bernilai `True` → `int()` berhasil" hanya
berlaku bila masukan dibatasi pada karakter ASCII. Kursus ini menetapkan
batas itu: semua masukan lab, mini-project, dan soal hanya memuat karakter
yang dapat diketik di keyboard biasa, dan batas itu ditulis di setiap
spesifikasi. Bila suatu hari kamu menulis program untuk masukan bebas
(misalnya teks salinan dari dokumen lain), batas domain ini harus diperiksa
ulang.

Pola yang akan dipakai sampai capstone, untuk masukan ASCII:

1. `strip()` untuk membuang spasi di awal dan akhir (detail di pelajaran 2);
2. `isdigit()` untuk memeriksa;
3. `int()` hanya bila pemeriksaan bernilai `True`.

### Pemeriksaan manual dan validasi otomatis

Ada dua cara memakai hasil `isdigit()`:

| | Pemeriksaan manual (W10) | Validasi otomatis (mulai W11) |
|---|---|---|
| Yang terjadi | Program **menampilkan** hasil `isdigit()`; orang yang membaca keluaran menilai hasilnya | Program **sendiri** memilih: `int()` hanya dijalankan bila `isdigit()` bernilai `True` |
| Yang dibutuhkan | `print()` atau f-string | Percabangan `if` (W11) |
| Bila masukan bukan angka lalu `int()` tetap dipanggil | Program berhenti dengan `ValueError` | `int()` tidak dijalankan |

Di W10 belum ada `if`, jadi semua pemeriksaan di W10 adalah pemeriksaan
manual: program menampilkan hasilnya, dan `int()` hanya dipakai pada data
yang **domainnya menjamin** bilangan bulat dengan digit 0–9. Validasi
otomatis dengan `if` dipelajari di W11 dan dipakai di capstone; batas
domain ASCII di atas tetap berlaku untuk keduanya.

```python
teks = input()
bersih = teks.strip()
print("berupa angka:", bersih.isdigit())
```

Dengan masukan ` 15 `, keluarannya `berupa angka: True`. Dengan masukan
`1,5`, keluarannya `berupa angka: False`.

## 7. Contoh terbimbing

**Soal:** Program membaca jumlah halaman buku (bilangan bulat, mungkin
diketik dengan spasi di tepi). Tampilkan tipe masukan mentah, hasil
pemeriksaan angka, dan jumlah halaman setelah ditambah 10 halaman lampiran.

**Penyelesaian:**

1. `input()` menghasilkan teks; tampilkan tipenya dengan `type()`.
2. Buang spasi tepi dengan `strip()`, lalu periksa dengan `isdigit()`.
   Hasilnya hanya **ditampilkan** (pemeriksaan manual).
3. Domain soal menjamin bilangan bulat yang ditulis dengan digit 0–9, jadi
   `int()` aman setelah strip. Program ini tidak memilih langkah: bila
   masukan di luar domain, `int()` tetap dijalankan dan menghasilkan
   `ValueError`.

```python
mentah = input()
print("tipe masukan:", type(mentah))
halaman = mentah.strip()
print("berupa angka:", halaman.isdigit())
total = int(halaman) + 10
print("total halaman:", total)
```

Dengan masukan ` 230 `:

```text
tipe masukan: <class 'str'>
berupa angka: True
total halaman: 240
```

## 8. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`"2024"` adalah bilangan karena isinya angka" | Tanda kutip membuatnya `str` |
| "`2024.0` sama tipenya dengan `2024`" | Nilainya sama, tipenya `float` vs `int` |
| "`true` dan `True` sama saja" | Hanya `True` (huruf T besar) nilai Boolean; `true` dianggap nama variabel |
| "`bool("False")` bernilai False" | Teks tidak kosong selalu `True`; `bool()` tidak membaca isi teks |
| "`int(3.99)` menghasilkan 4" | `int()` membuang bagian desimal: `3` |
| "`"Kelas " + 9` menghasilkan `"Kelas 9"`" | `TypeError`; pakai `str(9)` atau f-string |
| "`isdigit()` mengubah teks menjadi bilangan" | `isdigit()` hanya memeriksa dan menghasilkan `True`/`False` |
| "`" 15 ".isdigit()` bernilai True" | Spasi bukan digit: `False`. Strip dulu |
| "Bila `isdigit()` bernilai `True`, `int()` pasti berhasil" | Hanya untuk teks ASCII (digit 0–9). `"²".isdigit()` bernilai `True`, tetapi `int("²")` → `ValueError` |
| "Mencetak hasil `isdigit()` mencegah `ValueError`" | Mencetak hanya menampilkan hasil (pemeriksaan manual); program tetap menjalankan `int()` |

## 9. Latihan terbimbing (`mod-w10.prac-01`, tidak dinilai)

1. Tentukan tipe setiap nilai: (a) `-12` (b) `"-12"` (c) `12.0`
   (d) `False` (e) `"False"` (f) `""`
2. Tentukan tipe hasilnya: (a) `8 // 2` (b) `8 / 2` (c) `"ab" * 2`
   (d) `1 + 1.0`
3. Tentukan hasilnya atau jenis errornya: (a) `int("08")` (b) `int("8.0")`
   (c) `str(0.5)` (d) `bool(0)` (e) `bool("0.0")` (f) `"umur " + 15`
4. Isi tabel: `"2025".isdigit()`, `"20 25".isdigit()`,
   `" 2025".strip().isdigit()`, `"2025a".isdigit()`.
5. Tulis padanan Python untuk nilai W6 berikut: BENAR, 0.

## 10. Cek pemahaman (tidak dinilai)

- Mengapa `isdigit()` sebaiknya dipanggil **setelah** `strip()`?
- Data "suhu udara" boleh negatif. Apakah `isdigit()` pemeriksaan yang
  cukup untuk data itu? Mengapa?
- Program W10 mencetak `berupa angka: False`, lalu baris berikutnya
  memanggil `int()` pada teks yang sama. Apa yang terjadi, dan mengapa
  pemeriksaan itu disebut pemeriksaan manual?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `int` (b) `str` (c) `float` (d) `bool` (e) `str` (f) `str` (teks
   kosong).
2. (a) `int` (`4`) (b) `float` (`4.0`) (c) `str` (`"abab"`) (d) `float`
   (`2.0`).
3. (a) `8` (b) `ValueError` (c) `"0.5"` (d) `False` (e) `True` (teks tidak
   kosong) (f) `TypeError`.
4. `True`, `False` (ada spasi di tengah), `True`, `False`.
5. `True`, `False`.

Cek pemahaman: (1) spasi bukan digit, sehingga teks bersih saja yang dapat
lolos pemeriksaan. (2) Tidak. `isdigit()` menolak tanda minus, sehingga
suhu `-3` akan dinilai bukan angka padahal sah. Pemeriksaan harus sesuai
domain data. (3) Program berhenti dengan `ValueError` pada baris `int()`.
Hasil pemeriksaan hanya ditampilkan untuk dibaca orang; program W10 belum
dapat memilih langkah berdasarkan hasil itu (validasi otomatis memakai
`if`, W11).

## Ringkasan

- Empat tipe dasar: `int`, `float`, `str`, `bool`; bentuk penulisan
  menentukan tipe. `type()` menampilkan tipe.
- Tipe hasil ditentukan operator dan operand; `str` + `int` → `TypeError`.
- W6 BENAR/1 = `True`, SALAH/0 = `False` (huruf awal besar).
- Konversi: `int()`, `float()`, `str()`, `bool()`. `bool()` bernilai
  `False` hanya untuk nilai nol atau kosong: `False`, `0`, `0.0`, `""`,
  `[]`, `{}`; selain itu `True`.
- Teks bukan bilangan sah → `ValueError`. Periksa dulu: `strip()` lalu
  `isdigit()`, baru `int()`. Jaminan ini hanya untuk masukan ASCII (digit
  0–9): `"²".isdigit()` bernilai `True`, tetapi `int("²")` → `ValueError`.
- W10: hasil pemeriksaan ditampilkan (pemeriksaan manual). Validasi
  otomatis, yaitu program sendiri yang memilih, memakai `if` (W11).

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Tipe data | data type | Jenis nilai yang menentukan operasi apa yang sah |
| Bilangan bulat | integer (`int`) | Bilangan tanpa titik desimal |
| Bilangan desimal | floating-point number (`float`) | Bilangan dengan titik desimal |
| Teks (string) | string (`str`) | Urutan karakter di antara tanda kutip |
| Nilai Boolean | Boolean value (`bool`) | `True` atau `False`; di W6 ditulis 1/0 atau BENAR/SALAH |
| Konversi tipe | type conversion | Mengubah nilai ke tipe lain dengan `int()`, `float()`, `str()`, `bool()` |
| Metode | method | Perintah yang ditulis setelah titik pada sebuah nilai, mis. `teks.isdigit()` |
| Karakter ASCII | ASCII character | Karakter yang dapat diketik di keyboard biasa: huruf Latin, digit 0–9, spasi, tanda baca |
| Pemeriksaan manual | manual check | Program menampilkan hasil pemeriksaan; orang yang membaca keluaran yang menilainya |
| Validasi otomatis | input validation | Program sendiri memilih langkah berdasarkan hasil pemeriksaan (memakai `if`, W11) |
| Galat (error) | error | Kesalahan yang menghentikan program; di sini `ValueError` dan `TypeError` |
