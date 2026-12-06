---
lesson_id: mod-w11.les-03
practice_id: mod-w11.prac-03
module_id: mod-w11
content_version: "1.0"
title: "Percabangan: if, else, dan elif"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w11-if-01, comp-w11-elif-01]
prerequisites: [mod-w10]
accessibility:
  diagrams:
    - id: dg-w11-05
      alt: "Diagram alir if–else: satu belah ketupat kondisi dengan dua jalur."
      long_description: >
        Dari atas, panah masuk ke belah ketupat bertuliskan "kondisi True?".
        Jalur kanan bertuliskan True menuju kotak "blok if". Jalur kiri
        bertuliskan False menuju kotak "blok else". Kedua jalur bertemu lagi di
        satu titik, lalu lanjut ke kotak "baris setelah if–else". Tulisan di
        samping: tepat satu dari dua blok dijalankan.
    - id: dg-w11-06
      alt: "Diagram alir if–elif–else: tiga belah ketupat berderet ke bawah."
      long_description: >
        Tiga belah ketupat berderet dari atas: "kondisi 1?", "kondisi 2?",
        "kondisi 3?". Dari setiap belah ketupat, jalur True ke kanan menuju
        blok cabangnya, lalu langsung ke titik akhir. Jalur False turun ke belah
        ketupat berikutnya. Dari belah ketupat terakhir, jalur False menuju blok
        else. Tulisan: kondisi diperiksa dari atas; cabang pertama yang True
        dijalankan; kondisi sesudahnya tidak diperiksa.
  tables_with_core_data: ["Tabel aturan penulisan if", "Tabel kesalahan sintaks if", "Tabel batas rentang", "Tabel elif dan if terpisah", "Tabel miskonsepsi"]
  english_terms: [if statement, else, elif, block, indentation, colon, branching, SyntaxError, IndentationError, boundary value, flowchart]
---

# Pelajaran 3 — Percabangan: `if`, `else`, dan `elif`

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menulis `if` dan `if`–`else` dengan titik dua dan indentasi yang benar.
2. Menentukan baris mana yang termasuk **blok** dan mana yang selalu
   dijalankan.
3. Mengenali `SyntaxError` karena `=` di kondisi dan karena titik dua yang
   hilang.
4. Menelusuri `if`–`elif`–`else`: kondisi diperiksa dari atas, dan hanya
   cabang pertama yang `True` yang dijalankan.
5. Menyusun urutan kondisi dan memilih `>=` atau `>` untuk rentang nilai,
   lalu mengujinya di **nilai batas**.

## Mengapa ini penting?

Di W8 kamu menggambar diagram alir dengan simbol keputusan (belah ketupat)
yang punya dua jalur: benar dan salah. `if` adalah bentuk Python dari
simbol itu. Dengan `if`, program yang sama dapat menghasilkan keluaran
berbeda untuk masukan yang berbeda. Inilah **percabangan**.

## 1. Bentuk `if`

```python
skor = int(input())
if skor >= 70:
    print("lulus")
    print("selamat")
print("program selesai")
```

Dengan masukan `82`:

```text
lulus
selamat
program selesai
```

Dengan masukan `65`:

```text
program selesai
```

| Bagian | Aturan |
|---|---|
| `if skor >= 70:` | Kata `if`, sebuah **kondisi**, lalu **titik dua** `:` |
| Blok | Baris yang **menjorok** (indentasi) sama di bawah `if`; kursus ini memakai 4 spasi |
| Kapan blok dijalankan | Hanya bila kondisi bernilai `True`; seluruh blok dijalankan atau seluruhnya dilewati |
| Akhir blok | Baris pertama yang kembali sejajar dengan `if` (tidak menjorok) |
| Baris setelah blok | Selalu dijalankan, apa pun hasil kondisinya |

Di Python, indentasi **bukan hiasan**: indentasi menentukan baris mana yang
termasuk blok.

## 2. `if`–`else`: tepat satu dari dua cabang

*Deskripsi diagram dg-w11-05:* kondisi True → blok if; False → blok else;
keduanya bertemu lagi di baris setelah if–else.

```python
jam = int(input())
if jam < 12:
    print("selamat pagi")
else:
    print("selamat siang")
print("absen dicatat")
```

Dengan masukan `12`:

```text
selamat siang
absen dicatat
```

`else` tidak punya kondisi sendiri: blok `else` dijalankan bila kondisi
`if` bernilai `False`. Karena itu `if`–`else` selalu menjalankan **tepat
satu** cabang. `else:` ditulis sejajar dengan `if` pasangannya dan juga
diakhiri titik dua.

## 3. Kesalahan penulisan yang sering terjadi

| Penulisan | Akibat |
|---|---|
| `if jam = 12:` | `SyntaxError`: di kondisi harus `==`, bukan `=` |
| `if jam < 12` (tanpa `:`) | `SyntaxError`: titik dua hilang |
| Baris di bawah `if` tidak menjorok | `IndentationError`, jenis khusus `SyntaxError`: blok tidak ada |
| Baris menjorok tanpa `if` di atasnya | `IndentationError`: indentasi tidak terduga |
| Indentasi blok tidak sama (4 lalu 2 spasi) | `IndentationError`, atau baris itu menjadi bagian blok lain |

Semua kesalahan ini ditemukan Python **sebelum** program dijalankan, jadi
tidak ada satu baris pun yang dijalankan, termasuk `input()` di baris 1.

```python
# SENGAJA-SALAH
jam = int(input())
if jam = 12:
    print("tengah hari")
```

Program ini berhenti dengan `SyntaxError` di **baris 3**. Pesan lengkapnya
dapat berbeda antarversi Python; yang dibaca adalah jenis error dan nomor
barisnya (W9).

## 4. `if`–`elif`–`else`: memilih satu dari banyak cabang

*Deskripsi diagram dg-w11-06:* kondisi diperiksa dari atas; cabang pertama
yang True dijalankan; kondisi sesudahnya tidak diperiksa; else bila semua
False.

```python
km = int(input())
if km >= 40:
    print("jauh")
elif km >= 10:
    print("sedang")
elif km >= 1:
    print("dekat")
else:
    print("di tempat")
```

Dengan masukan `10`:

```text
sedang
```

Cara Python menjalankannya:

1. Periksa `km >= 40` → `10 >= 40` False.
2. Periksa `km >= 10` → `10 >= 10` True → cetak `sedang`.
3. **Berhenti memeriksa.** Kondisi `km >= 1` tidak dihitung lagi walaupun
   10 juga ≥ 1, dan `else` dilewati.

Aturannya:

- kondisi diperiksa **berurutan dari atas**;
- hanya **cabang pertama** yang kondisinya `True` yang dijalankan;
- `else` (boleh tidak ada) dijalankan hanya bila **semua** kondisi `False`;
- `elif` adalah singkatan "else if" dan selalu menjadi bagian dari satu
  rangkaian `if` di atasnya.

### Urutan kondisi menentukan hasil

Karena cabang pertama yang True yang menang, kondisi rentang dengan `>=`
harus ditulis dari **ambang terbesar**. Bila urutannya terbalik:

```python
km = int(input())
if km >= 1:
    print("dekat")
elif km >= 10:
    print("sedang")
elif km >= 40:
    print("jauh")
```

Dengan masukan `55`:

```text
dekat
```

`55 >= 1` sudah True, jadi `dekat` dicetak, dan cabang `sedang` serta
`jauh` **tidak pernah tercapai** untuk masukan apa pun. Python tidak mencari
kondisi yang "paling cocok".

### Memilih `>=` atau `>` di batas

Aturan "jauh bila 40 km atau lebih" ditulis `km >= 40`. Aturan "jauh bila
lebih dari 40 km" ditulis `km > 40`. Bedanya hanya pada nilai 40, sehingga
setiap aturan rentang perlu diuji di **nilai batas** dan nilai di sekitarnya:

| Aturan | Kondisi | Uji | Hasil yang diharapkan |
|---|---|---|---|
| 40 km atau lebih → jauh | `km >= 40` | 39, 40, 41 | sedang, jauh, jauh |
| lebih dari 40 km → jauh | `km > 40` | 39, 40, 41 | sedang, sedang, jauh |

Dalam rantai `elif` dari ambang terbesar, batas bawah setiap cabang sudah
dijamin cabang sebelumnya. `elif km >= 10` hanya diperiksa bila
`km >= 40` bernilai False, jadi cabang itu berarti 10 sampai 39. Menulis
`elif km >= 10 and km < 40` juga benar, tetapi bagian `km < 40` tidak
diperlukan.

## 5. `elif` berbeda dari beberapa `if` terpisah

| Ditulis | Yang diperiksa |
|---|---|
| `if` … `elif` … `elif` | Berhenti di kondisi pertama yang True; paling banyak satu cabang dijalankan |
| `if` … `if` … `if` (masing-masing berdiri sendiri) | **Setiap** `if` diperiksa; beberapa blok dapat dijalankan |

```python
km = 55
if km >= 40:
    print("jauh")
if km >= 10:
    print("sedang")
```

```text
jauh
sedang
```

Untuk memilih **satu** kategori, pakai `elif`. Pakai `if` terpisah bila
memang setiap pemeriksaan berdiri sendiri, misalnya "beri diskon member"
dan, terpisah, "beri gratis ongkir".

## 6. Kondisi yang bukan perbandingan

Kondisi `if` boleh berupa nilai apa pun. Python memakai aturan `bool()` dari
W10: nilai nol atau kosong (`0`, `0.0`, `""`, `[]`, `{}`) dianggap salah,
selain itu benar. Jadi `if nama:` sama dengan `if nama != "":` untuk teks.
Di kursus ini kondisi ditulis sebagai **perbandingan yang eksplisit** agar
maksudnya jelas, dan agar kesalahan seperti `if x == 1 or 2:`
(pelajaran 2) tidak terjadi.

## 7. Contoh terbimbing

**Soal:** Tarif parkir: 1 jam atau kurang 3000; lebih dari 1 sampai 3 jam
5000; lebih dari 3 jam 8000. Pemegang kartu langganan (`ya`) mendapat
potongan 2000. Program membaca lama parkir (jam, bilangan bulat 0–24) dan
status langganan, lalu mencetak tarif.

**Penyelesaian:**

1. Rantai `elif` dari batas terkecil memakai `<=`: `jam <= 1`, lalu
   `jam <= 3`, lalu `else`. Batas "1 jam atau kurang" termasuk 1, jadi
   `<=`.
2. Potongan langganan adalah pemeriksaan **terpisah** (`if` sendiri),
   bukan cabang dari rantai tarif.
3. Uji batas: 1 dan 2, 3 dan 4.

```python
jam = int(input())
langganan = input().strip() == "ya"
if jam <= 1:
    tarif = 3000
elif jam <= 3:
    tarif = 5000
else:
    tarif = 8000
if langganan:
    tarif = tarif - 2000
print("tarif:", tarif)
```

Dengan masukan `3` dan `ya`:

```text
tarif: 3000
```

Rantai ini memakai `<=` dari ambang **terkecil**, kebalikan contoh `km`
yang memakai `>=` dari ambang terbesar. Keduanya benar asalkan arah
perbandingan dan urutannya cocok. `if langganan:` boleh dipakai karena
`langganan` sudah bernilai `bool` (hasil `==`).

## 8. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Hanya baris pertama di bawah `if` yang termasuk blok" | Semua baris yang menjorok sama adalah satu blok |
| "Baris setelah `if` yang tidak menjorok hanya dijalankan bila kondisi True" | Baris itu di luar blok dan selalu dijalankan |
| "Python memilih kondisi `elif` yang paling cocok" | Cabang **pertama** yang True dijalankan; sisanya tidak diperiksa |
| "Semua cabang yang True dijalankan" | Pada `if`–`elif`, hanya satu; pada `if` terpisah, setiap `if` diperiksa |
| "`else` selalu dijalankan di akhir" | `else` hanya bila semua kondisi False |
| "Urutan `elif` tidak penting" | Urutan salah membuat cabang tidak pernah tercapai |
| "`>` dan `>=` hasilnya sama" | Berbeda tepat di nilai batas; uji batasnya |
| "Indentasi hanya untuk kerapian" | Indentasi menentukan blok; salah indentasi → error atau logika salah |

## 9. Latihan terbimbing (`mod-w11.prac-03`, tidak dinilai)

1. Tulis output program `km` (bagian 4, urutan benar) untuk masukan:
   (a) `40` (b) `39` (c) `1` (d) `0`.
2. Untuk program tarif parkir, tentukan tarif untuk: (a) `0`, `tidak`
   (b) `1`, `ya` (c) `4`, `tidak` (d) `2`, `ya`.
3. Temukan dan perbaiki dua kesalahan:

   ```python
   # SENGAJA-SALAH
   suhu_air = int(input())
   if suhu_air = 100
       print("mendidih")
   ```

4. Aturan medali: nilai 90 atau lebih "emas", 80–89 "perak", di bawah 80
   "perunggu". Tulis rantai `if`–`elif`–`else`-nya, lalu sebutkan empat nilai
   batas yang harus diuji.
5. Mengapa dua `if` terpisah pada bagian 5 mencetak dua baris? Ubah menjadi
   `if`–`elif` lalu tulis outputnya untuk `km = 55`.

## 10. Cek pemahaman (tidak dinilai)

- Pada program `km` dengan urutan benar, apakah kondisi `km >= 1` dihitung
  untuk masukan 55? Mengapa?
- Mengapa batas "lebih dari 1 sampai 3 jam" di contoh terbimbing cukup
  ditulis `elif jam <= 3`?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `jauh` (b) `sedang` (c) `dekat` (d) `di tempat`.
2. (a) `tarif: 3000` (b) `tarif: 1000` (c) `tarif: 8000` (d) `tarif: 3000`.
3. Ganti `=` menjadi `==` dan tambahkan titik dua: `if suhu_air == 100:`.
4. Salah satu jawaban:

   ```python
   n = int(input())
   if n >= 90:
       print("emas")
   elif n >= 80:
       print("perak")
   else:
       print("perunggu")
   ```

   Nilai batas: 79, 80, 89, 90.
5. Setiap `if` terpisah diperiksa sendiri, dan 55 memenuhi keduanya. Dengan
   `elif km >= 10:`, output hanya `jauh`.

Cek pemahaman: (1) Tidak. `km >= 40` sudah True, jadi cabang `jauh`
dijalankan dan kondisi sesudahnya tidak diperiksa. (2) Cabang itu hanya
diperiksa bila `jam <= 1` False, artinya jam sudah lebih dari 1.

## Ringkasan

- `if kondisi:` lalu blok menjorok; blok dijalankan seluruhnya bila kondisi
  True. Baris setelah blok selalu dijalankan.
- `if`–`else`: tepat satu cabang. `if`–`elif`–`else`: dari atas, cabang
  pertama yang True, sisanya tidak diperiksa; `else` bila semua False.
- `=` di kondisi, titik dua hilang, atau indentasi salah → `SyntaxError` /
  `IndentationError` sebelum program dijalankan.
- Urutan kondisi dan pilihan `>=`/`>` menentukan hasil di batas: uji nilai
  batas dan nilai di sekitarnya.
- `elif` berhenti di kondisi pertama yang True; `if` terpisah selalu
  diperiksa semuanya.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Percabangan | branching | Program memilih langkah berdasarkan kondisi |
| Kondisi | condition | Ekspresi yang bernilai benar atau salah, ditulis setelah `if`/`elif` |
| Pernyataan if | if statement | `if kondisi:` beserta bloknya |
| Blok | block | Baris-baris yang menjorok sama di bawah `if`, `elif`, atau `else` |
| Indentasi | indentation | Spasi di awal baris; menentukan blok |
| Nilai batas | boundary value | Nilai tepat di ambang aturan, mis. 40 untuk `km >= 40` |
| Diagram alir | flowchart | Gambar langkah dan keputusan program (W8) |
| Galat (error) | error | Di sini `SyntaxError` dan `IndentationError` |
