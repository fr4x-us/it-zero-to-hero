---
lesson_id: mod-w11.les-01
practice_id: mod-w11.prac-01
module_id: mod-w11
content_version: "1.0"
title: "Perbandingan dan Nilai Boolean"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w11-compare-01]
prerequisites: [mod-w10]
accessibility:
  diagrams:
    - id: dg-w11-01
      alt: "Dua nilai masuk ke operator perbandingan dan keluar sebagai True atau False."
      long_description: >
        Di kiri dua kotak berisi nilai: 68 dan 70. Panah dari keduanya menuju
        lingkaran berlabel ">=" (lebih besar atau sama dengan). Dari lingkaran
        keluar satu panah menuju kotak berisi False. Di bawahnya tulisan:
        operator perbandingan selalu menghasilkan nilai bool, True atau False,
        bukan bilangan.
    - id: dg-w11-02
      alt: "Urutan kode karakter ASCII: digit, huruf besar, huruf kecil."
      long_description: >
        Satu garis bilangan dari kiri (kode kecil) ke kanan (kode besar).
        Kelompok pertama: digit 0 sampai 9, kode 48 sampai 57. Kelompok kedua:
        huruf besar A sampai Z, kode 65 sampai 90. Kelompok ketiga: huruf kecil
        a sampai z, kode 97 sampai 122. Spasi berkode 32, di paling kiri.
        Tulisan di bawahnya: teks dibandingkan karakter demi karakter menurut
        kode ini.
  tables_with_core_data: ["Tabel enam operator perbandingan", "Tabel = dan ==", "Tabel kode karakter ASCII", "Tabel perbandingan beda tipe", "Tabel miskonsepsi"]
  english_terms: [comparison operator, Boolean value, equality, inequality, character code, ASCII, lexicographic order, membership operator, TypeError]
---

# Pelajaran 1 — Perbandingan dan Nilai Boolean

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Memakai enam **operator perbandingan** `==`, `!=`, `<`, `<=`, `>`, `>=`
   dan menjelaskan bahwa hasilnya selalu `True` atau `False` (tipe `bool`).
2. Membedakan `=` (pemberian nilai) dari `==` (perbandingan).
3. Membandingkan bilangan `int` dan `float` menurut nilainya, dan
   menjelaskan mengapa hasil hitung `float` jangan dibandingkan dengan `==`.
4. Membandingkan teks: `==` membedakan huruf besar/kecil dan spasi, dan
   urutan teks ditentukan **kode karakter**, bukan abjad kamus.
5. Memperkirakan hasil perbandingan antartipe (`False` atau `TypeError`)
   dan memakai `in` serta `not in`.

## Mengapa ini penting?

Di W10, program hanya **menampilkan** hasil pemeriksaan seperti
`isdigit()`: orang yang membaca keluaran yang menilainya. Mulai W11,
program dapat **memilih langkah sendiri**: mencetak "lulus" atau "belum",
menolak data yang salah, atau memberi diskon. Setiap pilihan itu bergantung
pada sebuah pertanyaan ya/tidak, misalnya "apakah skor lebih dari atau sama
dengan 70?". Di Python, pertanyaan seperti itu ditulis sebagai
**perbandingan**, dan jawabannya adalah nilai Boolean `True` atau `False`
yang kamu kenal sejak W6 dan W10.

## 1. Enam operator perbandingan

*Deskripsi diagram dg-w11-01:* nilai 68 dan 70 masuk ke operator `>=`;
hasilnya `False`. Operator perbandingan selalu menghasilkan `bool`.

| Operator | Arti | Contoh | Hasil |
|---|---|---|---|
| `==` | sama dengan | `4 + 4 == 8` | `True` |
| `!=` | tidak sama dengan | `12 != 21` | `True` |
| `<` | kurang dari | `15 < 15` | `False` |
| `<=` | kurang dari atau sama dengan | `15 <= 15` | `True` |
| `>` | lebih dari | `3 > -3` | `True` |
| `>=` | lebih dari atau sama dengan | `68 >= 70` | `False` |

Perhatikan pasangan `<` dan `<=`: bedanya hanya pada nilai yang **sama**.
`15 < 15` bernilai `False`, sedangkan `15 <= 15` bernilai `True`. Perbedaan
kecil ini menentukan hasil pada **nilai batas**, dan kesalahan di batas
adalah kesalahan program yang paling sering (pelajaran 3).

Hasil perbandingan adalah nilai biasa: dapat dicetak, disimpan di variabel,
dan dicek tipenya.

```python
skor = 68
print(skor >= 70)
print(skor < 70)
lulus = skor >= 70
print(lulus, type(lulus))
```

```text
False
True
False <class 'bool'>
```

Baris 4 dibaca: "hitung `skor >= 70`, lalu simpan hasilnya di `lulus`".
Operator perbandingan dikerjakan **sebelum** pemberian nilai `=`.

## 2. `=` dan `==` adalah hal yang berbeda

| Tanda | Nama | Arti | Contoh |
|---|---|---|---|
| `=` | pemberian nilai | Simpan nilai di kanan ke variabel di kiri | `skor = 70` |
| `==` | perbandingan sama dengan | Tanyakan apakah kedua sisi bernilai sama; hasilnya `True`/`False` | `skor == 70` |

`skor = 70` adalah **perintah** (tidak menghasilkan nilai), sedangkan
`skor == 70` adalah **pertanyaan** (menghasilkan `True` atau `False`).
Menulis `=` di tempat yang membutuhkan pertanyaan, misalnya di kondisi
`if`, membuat program berhenti dengan `SyntaxError` sebelum dijalankan
(pelajaran 3).

## 3. Membandingkan bilangan

`int` dan `float` dibandingkan menurut **nilainya**, walaupun tipenya
berbeda.

```python
print(7 == 7.0, 2 < 2.5, -1 > -4)
print(0.1 + 0.2 == 0.3)
print(0.1 + 0.2)
```

```text
True True True
False
0.30000000000000004
```

Baris kedua mengejutkan. Di W9 kamu melihat bahwa `float` disimpan sebagai
**pendekatan**: `0.1 + 0.2` tersimpan sebagai `0.30000000000000004`, jadi
tidak tepat sama dengan `0.3`. Karena itu:

- jangan memakai `==` untuk hasil hitung `float`;
- untuk batas, pakai `<`, `<=`, `>`, `>=`. Di W11, sebagian besar data
  berupa **bilangan bulat** (skor, umur, persen, menit), yang dibandingkan
  tepat.

## 4. Membandingkan teks

**Sama atau tidak.** `==` membandingkan teks **persis**: huruf besar/kecil
dan spasi ikut dibandingkan. Karena itu teks dari `input()` biasanya
dinormalisasi dulu dengan `strip()` dan `upper()` (W10).

```python
kota = "  jakarta "
print(kota == "Jakarta")
print(kota.strip() == "jakarta")
print(kota.strip().upper() == "JAKARTA")
```

```text
False
True
True
```

**Urutan teks.** Untuk `<`, `>`, `<=`, `>=`, teks dibandingkan **karakter
demi karakter dari kiri**. Karakter pertama yang berbeda menentukan
hasilnya, menurut **kode karakter**-nya. Untuk karakter ASCII (karakter
keyboard biasa), urutan kodenya:

*Deskripsi diagram dg-w11-02:* spasi (32) → digit `0`–`9` (48–57) → huruf
besar `A`–`Z` (65–90) → huruf kecil `a`–`z` (97–122).

| Karakter | Kode |
|---|---|
| spasi | 32 |
| `0` … `9` | 48 … 57 |
| `A` … `Z` | 65 … 90 |
| `a` … `z` | 97 … 122 |

Akibatnya ada tiga hal yang berbeda dari abjad kamus:

1. Semua huruf besar lebih kecil daripada semua huruf kecil:
   `"Kucing" < "anjing"` bernilai `True`, karena `"K"` (75) < `"a"` (97).
2. Bila satu teks adalah awal teks lain, teks yang lebih pendek lebih
   kecil: `"bola" < "bolang"` bernilai `True`.
3. Teks berisi angka **tidak** dibandingkan sebagai bilangan:
   `"100" < "25"` bernilai `True`, karena karakter pertama `"1"` (49) < `"2"`
   (50). Untuk membandingkan besarnya, ubah dulu dengan `int()`.

```python
print("Kucing" < "anjing", "bola" < "bolang", "kopi" < "kopa")
print("100" < "25", int("100") < int("25"))
```

```text
True True False
True False
```

`"kopi" < "kopa"` bernilai `False`: tiga karakter pertama sama, lalu
`"i"` (105) dibandingkan dengan `"a"` (97), dan 105 tidak lebih kecil.

*Batas domain:* kursus ini hanya memakai teks ASCII. Huruf di luar ASCII
(misalnya huruf beraksen) punya kode yang lebih besar dan urutannya
tidak dibahas di sini.

## 5. Membandingkan tipe yang berbeda

| Ekspresi | Hasil | Alasan |
|---|---|---|
| `8 == "8"` | `False` | Bilangan dan teks tidak pernah sama; **tidak** error |
| `8 != "8"` | `True` | Kebalikan dari `==` |
| `10 > "9"` | `TypeError` | **Urutan** bilangan dan teks tidak dapat dibandingkan |
| `3 == 3.0` | `True` | `int` dan `float` dibandingkan menurut nilai |

```python
umur = input()
print(umur == 15)
print(int(umur) == 15)
```

Dengan masukan `15`:

```text
False
True
```

Baris 2 bernilai `False` walaupun yang diketik `15`, karena `input()` selalu
menghasilkan **teks** dan `"15" == 15` bernilai `False`. Ini salah satu
kesalahan yang paling sulit ditemukan, karena programnya tidak error.

```python
# SENGAJA-SALAH
harga = 10
print(harga > "9")
```

Program ini berhenti dengan `TypeError` di **baris 3**: urutan bilangan dan
teks tidak dapat dibandingkan.

*Catatan:* `True == 1` bernilai `True` di Python, karena `bool` adalah
bentuk khusus bilangan bulat. Kursus ini tidak memakai perbandingan seperti
itu; bandingkan nilai `bool` dengan `True`/`False` atau pakai langsung
(pelajaran 2).

## 6. `in` dan `not in`

`in` (W10) memeriksa keanggotaan: potongan teks di dalam teks, elemen di
dalam list, atau **kunci** di dalam dict. `not in` adalah kebalikannya:
`x not in y` sama dengan `not (x in y)` (pelajaran 2).

```python
warna = ["merah", "hijau"]
stok = {"pensil": 4}
print("biru" not in warna, "hijau" not in warna)
print("pensil" in stok, 4 in stok)
print("@" not in "ani.mail.com")
```

```text
True False
True False
True
```

`4 in stok` bernilai `False` karena `in` pada dict memeriksa **kunci**,
bukan nilai (W10).

## 7. Contoh terbimbing

**Soal:** Sebuah kode kupon sah bila panjangnya tepat 6 karakter, diawali
`KP`, dan bukan kupon yang sudah dipakai (`KP1001` dan `KP1002`). Program
membaca satu kode (boleh huruf kecil dan berspasi) dan mencetak tiga hasil
pemeriksaan.

**Penyelesaian:**

1. Normalisasi masukan dengan `strip()` dan `upper()`.
2. Panjang: `len(kode) == 6`.
3. Awalan: `kode[:2] == "KP"` (slicing W10).
4. Belum dipakai: `kode not in ["KP1001", "KP1002"]`.

```python
kode = input().strip().upper()
print("panjang 6:", len(kode) == 6)
print("awalan KP:", kode[:2] == "KP")
print("belum dipakai:", kode not in ["KP1001", "KP1002"])
```

Dengan masukan ` kp1002 `:

```text
panjang 6: True
awalan KP: True
belum dipakai: False
```

Program ini masih **menampilkan** tiga hasil, seperti di W10. Di pelajaran 2
ketiganya digabung menjadi satu keputusan dengan `and`, dan di pelajaran 3
keputusan itu dipakai untuk memilih langkah dengan `if`.

## 8. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`=` dan `==` sama saja" | `=` menyimpan nilai; `==` membandingkan dan menghasilkan `True`/`False` |
| "`>=` sama dengan `>`" | Berbeda pada nilai yang sama: `5 >= 5` True, `5 > 5` False |
| "Perbandingan menghasilkan bilangan" | Hasilnya selalu `bool`, atau error bila tidak sah |
| "`"25" < "100"` bernilai True karena 25 lebih kecil" | Teks dibandingkan per karakter: `"2"` > `"1"`, jadi False. Ubah dengan `int()` dulu |
| "Huruf besar dan kecil diurutkan seperti kamus" | Menurut kode karakter: semua huruf besar < semua huruf kecil |
| "`input() == 15` benar bila diketik 15" | `input()` menghasilkan teks; `"15" == 15` False |
| "`0.1 + 0.2 == 0.3` pasti True" | False; float adalah pendekatan. Hindari `==` pada hasil hitung float |
| "`8 < "9"` bernilai True" | `TypeError`: urutan bilangan dan teks tidak dapat dibandingkan |

## 9. Latihan terbimbing (`mod-w11.prac-01`, tidak dinilai)

1. Tentukan hasilnya: (a) `12 > 12` (b) `12 >= 12` (c) `4 != 4.0`
   (d) `-2 < -1` (e) `3 * 4 == 12`
2. Tentukan hasilnya atau jenis errornya: (a) `"Mawar" == "mawar"`
   (b) `"Mawar".upper() == "MAWAR"` (c) `"Bandung" < "bandung"`
   (d) `"9" > "10"` (e) `9 > "10"`
3. `x = input()` lalu pengguna mengetik `40`. Tentukan hasil `x == 40` dan
   `int(x) == 40`.
4. Tentukan hasilnya: (a) `"ra" in "Surabaya"` (b) `"Ra" not in "Surabaya"`
   (c) `3 not in [1, 2, 3]` (d) `"a" in {"a": 0}`
5. Tulis satu baris yang mencetak `True` bila `nama` (sudah di-strip) tidak
   kosong. Petunjuk: bandingkan dengan teks kosong `""`.

## 10. Cek pemahaman (tidak dinilai)

- Mengapa `"Zara" < "ali"` bernilai `True`, padahal Z ada di akhir abjad?
- Sebuah program membandingkan `input()` dengan bilangan dan hasilnya
  selalu `False`. Apa penyebab yang paling mungkin?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `False` (b) `True` (c) `False` (nilainya sama) (d) `True` (e) `True`.
2. (a) `False` (huruf besar/kecil dibedakan) (b) `True` (c) `True` (`"B"` 66
   < `"b"` 98) (d) `True` (`"9"` 57 > `"1"` 49) (e) `TypeError`.
3. `x == 40` → `False` (teks dibandingkan dengan bilangan); `int(x) == 40`
   → `True`.
4. (a) `True` (b) `True` (`"Ra"` dengan R besar tidak ada) (c) `False`
   (d) `True` (`"a"` adalah kunci).
5. `print(nama != "")`.

Cek pemahaman: (1) teks dibandingkan menurut kode karakter, bukan abjad
kamus; `"Z"` (90) lebih kecil daripada `"a"` (97). (2) `input()`
menghasilkan teks, dan teks tidak pernah sama dengan bilangan; ubah dengan
`int()` lebih dulu (untuk masukan yang dijamin berupa bilangan bulat).

## Ringkasan

- Enam operator perbandingan menghasilkan `True` atau `False` (`bool`).
  `<=`/`>=` mencakup nilai yang sama; `<`/`>` tidak.
- `=` menyimpan nilai; `==` membandingkan.
- `int` dan `float` dibandingkan menurut nilai; hindari `==` pada hasil
  hitung `float`.
- Teks: `==` persis (huruf besar/kecil, spasi); urutan per karakter menurut
  kode (ASCII: spasi < digit < huruf besar < huruf kecil); teks angka tidak
  dibandingkan sebagai bilangan.
- Bilangan `==` teks → `False`; urutan bilangan dengan teks → `TypeError`.
- `not in` adalah kebalikan `in`.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Operator perbandingan | comparison operator | `==`, `!=`, `<`, `<=`, `>`, `>=`; hasilnya `True`/`False` |
| Nilai Boolean | Boolean value (`bool`) | `True` atau `False`; di W6 ditulis 1/0 atau BENAR/SALAH |
| Kesamaan | equality | Perbandingan `==` |
| Ketidaksamaan | inequality | Perbandingan `!=` |
| Kode karakter | character code | Bilangan yang mewakili sebuah karakter; menentukan urutan teks |
| ASCII | ASCII | Kumpulan karakter keyboard biasa beserta kodenya (0–127) |
| Operator keanggotaan | membership operator | `in` dan `not in` |
| Galat (error) | error | Di sini `TypeError`: urutan bilangan dan teks dibandingkan |
