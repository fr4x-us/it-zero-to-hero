---
lesson_id: mod-w09.les-02
practice_id: mod-w09.prac-02
module_id: mod-w09
content_version: "1.1"   # TPL-17 minor: klarifikasi floor division (review W09-F01)
title: "Aritmetika Python: Operator, Prioritas, Bilangan Bulat dan Desimal"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w09-arith-01]
prerequisites: [mod-w09.les-01]
accessibility:
  diagrams:
    - id: dg-w09-03
      alt: "Pembagian bersusun 31 dibagi 4 dengan hasil bagi bulat dan sisa."
      long_description: >
        Pembagian bersusun: 31 dibagi 4. Di atas tertulis hasil bagi 7,
        diberi label 31 // 4. Di bawah, 4 kali 7 sama dengan 28, lalu
        31 dikurangi 28 menyisakan 3, diberi label 31 % 4. Di samping
        tertulis 31 = 7 × 4 + 3.
    - id: dg-w09-04
      alt: "Pohon perhitungan ekspresi 4 + 18 // 4 * 2 - 1."
      long_description: >
        Ekspresi dihitung bertahap dalam empat tingkat. Tingkat pertama
        18 // 4 menjadi 4. Tingkat kedua 4 * 2 menjadi 8. Tingkat ketiga
        4 + 8 menjadi 12. Tingkat keempat 12 - 1 menjadi 11, yang menjadi
        hasil akhir.
  tables_with_core_data: ["Tabel operator aritmetika", "Tabel tipe hasil", "Tabel prioritas operator", "Tabel miskonsepsi"]
  english_terms: [operator, operand, floor division, modulo, exponentiation, operator precedence, integer, floating-point number, expression, evaluate]
---

# Pelajaran 2 — Aritmetika Python: Operator, Prioritas, Bilangan Bulat dan Desimal

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Memakai tujuh operator aritmetika Python: `+ - * / // % **`, serta
   tanda minus di depan bilangan.
2. Menjelaskan hubungan **pembagian bulat** `//` dan **sisa bagi** `%`
   dengan pembagian bersusun.
3. Menghitung ekspresi sesuai **prioritas operator** dan tanda kurung,
   langkah demi langkah.
4. Memperkirakan apakah hasil sebuah ekspresi berupa **bilangan bulat**
   (`int`) atau **bilangan desimal** (`float`), dan bagaimana Python
   menampilkannya.

## Mengapa ini penting?

Hampir setiap program menghitung sesuatu: total belanja, rata-rata nilai,
sisa waktu, jumlah kotak yang dibutuhkan. Satu operator yang salah pilih
(`/` padahal maksudnya `//`) atau satu tanda kurung yang terlupa membuat
program berjalan **tanpa error** tetapi hasilnya **salah**. Kesalahan
seperti ini lebih sulit ditemukan daripada error, karena komputer tidak
memberi peringatan apa pun.

## 1. Operator aritmetika

Dalam ekspresi `19 + 4`, tanda `+` disebut **operator** dan `19`, `4`
disebut **operand**.

| Operator | Nama | Contoh | Hasil | Catatan |
|---|---|---|---|---|
| `+` | penjumlahan | `19 + 4` | `23` | |
| `-` | pengurangan | `19 - 4` | `15` | |
| `*` | perkalian | `19 * 4` | `76` | Bukan `×` dan bukan `x` |
| `/` | pembagian | `19 / 4` | `4.75` | Hasil **selalu** `float` |
| `//` | pembagian bulat | `19 // 4` | `4` | Hasil bagi dibulatkan **ke bawah** |
| `%` | sisa bagi (modulo) | `19 % 4` | `3` | Sisa setelah pembagian bulat |
| `**` | pangkat | `2 ** 5` | `32` | Bukan `^` |
| `-` di depan | negatif | `-5` | `-5` | Minus satu operand (unary) |

Python memakai **titik** untuk bilangan desimal: `4.75`, bukan `4,75`.
Penulisan dengan koma yang kamu pakai di W5 untuk bilangan desimal tidak
berlaku di dalam kode Python (koma di Python memisahkan argumen).

Spasi di sekitar operator tidak mengubah hasil: `19+4` dan `19 + 4` sama.
Menulis dengan spasi lebih mudah dibaca. Satu hal yang **tidak boleh**:
memisahkan operator dua karakter, misalnya `/ /` atau `* *`; itu menjadi
operator yang berbeda atau error.

## 2. Pembagian bulat `//` dan sisa bagi `%`

*Deskripsi diagram dg-w09-03:* pembagian bersusun 31 dibagi 4: hasil bagi
7 (`31 // 4`), sisa 3 (`31 % 4`), dan `31 = 7 × 4 + 3`.

Ingat pembagian bersusun di sekolah dasar. 31 dibagi 4 adalah 7 **sisa**
3, karena `7 × 4 = 28` dan `31 − 28 = 3`.

| Pertanyaan | Ekspresi Python | Hasil |
|---|---|---|
| Berapa kali 4 masuk utuh ke 31? | `31 // 4` | `7` |
| Berapa sisanya? | `31 % 4` | `3` |
| Pembagian biasa | `31 / 4` | `7.75` |

Untuk bilangan bulat positif `a` dan `b`, selalu berlaku:

```text
a == (a // b) * b + (a % b)        dan        0 ≤ a % b < b
```

Contoh: `31 == 7 * 4 + 3`. Hubungan ini berguna untuk **memeriksa
jawabanmu sendiri**.

### Definisi tepat: `//` membulatkan ke bawah (*floor division*)

`a // b` adalah **pembagian bulat ke bawah**: Python menghitung hasil bagi
`a / b`, lalu mengambil **bilangan bulat terbesar yang tidak lebih besar**
daripada hasil bagi itu. Dalam matematika ditulis ⌊a ÷ b⌋ ("lantai").

| Ekspresi | Hasil bagi biasa | Dibulatkan ke bawah | Hasil `//` |
|---|---|---|---|
| `31 // 4` | 7.75 | 7 (bukan 8, walaupun 7.75 lebih dekat ke 8) | `7` |
| `20 // 5` | 4.0 | 4 | `4` |
| `7.5 // 2` | 3.75 | 3 | `3.0` (ada operand `float`, jadi hasilnya `float`) |

Untuk hasil bagi **positif**, membulatkan ke bawah kebetulan sama dengan
"membuang angka di belakang titik". Itu **bukan** definisinya: untuk hasil
bagi negatif keduanya berbeda (lihat catatan lanjutan di bawah). Ingat
definisinya sebagai **pembulatan ke bawah**.

### Kegunaan `//` dan `%`

| Kebutuhan | Pola | Contoh | Hasil |
|---|---|---|---|
| Mengubah menit ke jam penuh | `menit // 60` | `135 // 60` | `2` |
| Sisa menit setelah jam penuh | `menit % 60` | `135 % 60` | `15` |
| Angka satuan sebuah bilangan | `n % 10` | `347 % 10` | `7` |
| Menghapus angka satuan (n ≥ 0) | `n // 10` | `347 // 10` | `34` |
| Genap atau ganjil? | `n % 2` | `14 % 2`, `15 % 2` | `0` (genap), `1` (ganjil) |
| Habis dibagi? | `a % b` bernilai `0` | `36 % 9` | `0` |

Bila `a` lebih kecil daripada `b` (keduanya positif), `a // b` bernilai `0`
dan `a % b` bernilai `a` sendiri. Contoh: `3 // 8` = `0`, `3 % 8` = `3`.
Kasus ini sering terlupa; ujilah programmu dengan input seperti ini.

### Pembagian dengan nol

`7 / 0`, `7 // 0`, dan `7 % 0` tidak terdefinisi. Python menghentikan
program dengan error `ZeroDivisionError`. Di W9 kamu cukup tahu bahwa
pembagi tidak boleh nol (ingat **domain input** di W8); penanganan
khususnya tidak dibahas di modul ini.

### Catatan lanjutan (tidak diujikan di W9): bilangan negatif

`//` membulatkan **ke bawah** (ke arah bilangan yang lebih kecil), bukan
"membuang angka di belakang titik". Untuk hasil bagi positif keduanya sama,
tetapi untuk hasil bagi negatif berbeda: `-7 / 2` = `-3.5`, dibulatkan ke
bawah menjadi `-4`, jadi `-7 // 2` bernilai `-4` (bukan `-3`). Sisa
mengikuti hubungan yang sama: `-7 % 2` bernilai `1`, sehingga
`-7 == (-4) * 2 + 1` tetap berlaku. "Membuang angka di belakang titik"
(memotong ke arah nol) adalah perilaku `int()` pada bilangan desimal
(pelajaran 3): `int(-3.5)` bernilai `-3`. Seluruh soal dan test W9 hanya memakai operand tidak negatif
untuk `//` dan `%`.

## 3. Bilangan bulat dan bilangan desimal

Python membedakan dua jenis bilangan:

- **bilangan bulat** (`int`), ditulis tanpa titik: `7`, `0`, `-12`;
- **bilangan desimal** (`float`), ditulis dengan titik: `7.0`, `2.5`,
  `-0.75`.

`7` dan `7.0` bernilai sama, tetapi jenisnya berbeda dan **tampilannya
berbeda**: `print(7)` menampilkan `7`, `print(7.0)` menampilkan `7.0`.
Di lab, `7` dan `7.0` dianggap keluaran yang berbeda.

### Aturan jenis hasil

| Operasi | Jenis operand | Jenis hasil | Contoh |
|---|---|---|---|
| `+ - * // % **` | keduanya `int` | `int` | `9 // 2` → `4` |
| `/` | apa pun | **selalu `float`** | `8 / 2` → `4.0` |
| `+ - * / // % **` | salah satu `float` | `float` | `9.0 // 2` → `4.0`, `3 * 1.5` → `4.5` |
| `**` dengan pangkat negatif | `int` | `float` | `2 ** -1` → `0.5` |

Contoh dalam program:

```python
print(8 / 2)
print(8 // 2)
print(3 * 1.5)
print(10 - 2.5)
print(2 ** 10)
```

Keluaran:

```text
4.0
4
4.5
7.5
1024
```

Baris 1 menampilkan `4.0`, bukan `4`, walaupun 8 habis dibagi 2: operator
`/` selalu menghasilkan `float`. Bila kamu membutuhkan hasil bulat dari
pembagian yang pasti habis, pakai `//`.

### Bilangan desimal adalah pendekatan

Komputer menyimpan `float` dalam bentuk biner dengan jumlah digit
terbatas. Sebagian besar pecahan desimal, misalnya `0.1`, **tidak dapat
disimpan persis**, mirip seperti 1/3 yang tidak dapat ditulis persis
sebagai 0,333... dalam desimal. Akibatnya kadang muncul digit "aneh":

```python
print(0.1 + 0.2)
print(1.5 + 2.25)
```

Keluaran:

```text
0.30000000000000004
3.75
```

Ini bukan kesalahan Python; semua bahasa yang memakai `float` standar
berperilaku sama. Bilangan seperti `1.5`, `2.25`, dan `0.75` (pecahan
dengan penyebut 2, 4, 8, ...) tersimpan persis. Karena W9 belum
mengajarkan cara membulatkan tampilan, semua test lab dan proyek W9
memakai bilangan yang hasilnya tampil sederhana (paling banyak tiga angka
di belakang titik). Bila keluaranmu menampilkan banyak digit seperti di
atas, periksa kembali rumusmu: mungkin urutan operasinya berbeda dari
yang diminta.

### Bilangan bulat besar

Bilangan bulat Python **tidak memiliki batas ukuran** selain memori:
`2 ** 100` dihitung persis menjadi `1267650600228229401496703205376`.
Ini berbeda dari kalkulator saku yang biasanya beralih ke notasi ilmiah.

## 4. Prioritas operator

Ketika satu ekspresi memuat beberapa operator, Python mengikuti
**prioritas operator** (*operator precedence*), seperti aturan "kali-bagi
dulu, baru tambah-kurang" di matematika, dengan beberapa tambahan.

| Urutan | Operator | Arah bila setingkat |
|---|---|---|
| 1 (paling dulu) | `( )` tanda kurung | dari dalam ke luar |
| 2 | `**` | **kanan ke kiri** |
| 3 | `-` di depan (negatif) | |
| 4 | `*  /  //  %` | kiri ke kanan |
| 5 (paling akhir) | `+  -` | kiri ke kanan |

Hal-hal yang sering mengejutkan:

| Ekspresi | Hasil | Alasan |
|---|---|---|
| `2 + 3 * 4` | `14` | `*` lebih dulu daripada `+` |
| `(2 + 3) * 4` | `20` | Tanda kurung lebih dulu |
| `20 - 6 - 4` | `10` | Setingkat: kiri ke kanan, `(20 - 6) - 4` |
| `36 / 6 * 2` | `12.0` | Setingkat: kiri ke kanan, `(36 / 6) * 2`, bukan `36 / 12` |
| `2 ** 3 ** 2` | `512` | `**` kanan ke kiri: `2 ** (3 ** 2)` = `2 ** 9` |
| `-3 ** 2` | `-9` | `**` lebih dulu daripada minus: `-(3 ** 2)` |
| `(-3) ** 2` | `9` | Tanda kurung membuat minus lebih dulu |
| `19 % 4 * 2` | `6` | `%` dan `*` setingkat: `(19 % 4) * 2` = `3 * 2` |

### Menghitung langkah demi langkah

*Deskripsi diagram dg-w09-04:* `4 + 18 // 4 * 2 - 1` dihitung bertahap:
`18 // 4` → `4`; `4 * 2` → `8`; `4 + 8` → `12`; `12 - 1` → `11`.

Cara aman menghitung ekspresi panjang: **tulis ulang ekspresi setiap kali
satu operasi dihitung**.

```text
4 + 18 // 4 * 2 - 1
= 4 + 4 * 2 - 1        (// dan * setingkat, kiri dulu: 18 // 4 = 4)
= 4 + 8 - 1            (4 * 2 = 8)
= 12 - 1               (+ dan - setingkat, kiri dulu: 4 + 8 = 12)
= 11
```

Bila ragu, **tambahkan tanda kurung**. Tanda kurung yang tidak diperlukan
tidak mengubah hasil tetapi membuat maksudmu jelas bagi pembaca:
`4 + ((18 // 4) * 2) - 1` sama dengan ekspresi di atas.

### Menerjemahkan rumus ke Python

Rumus matematika sering memakai garis pecahan yang "mengurung" pembilang
dan penyebut secara diam-diam. Di Python, kurung itu harus ditulis.

| Rumus | Python benar | Python salah | Mengapa salah |
|---|---|---|---|
| (a + b) dibagi 2 | `(a + b) / 2` | `a + b / 2` | Hanya `b` yang dibagi |
| 2 dikali (p + l) | `2 * (p + l)` | `2 * p + l` | Hanya `p` yang dikali |
| x pangkat (n + 1) | `x ** (n + 1)` | `x ** n + 1` | Pangkat `n`, lalu ditambah 1 |

(Nama seperti `a`, `p`, `x` di sini adalah **variabel**; cara membuatnya
dipelajari di pelajaran 3.)

## 5. Contoh terbimbing

**Soal:** Sebuah video berdurasi 500 menit. Tampilkan durasinya dalam jam
penuh dan sisa menit, lalu tampilkan rata-rata menit per hari bila video
itu ditonton habis dalam 4 hari.

**Penyelesaian:**

1. Jam penuh: berapa kali 60 masuk utuh ke 500 → `500 // 60`.
2. Sisa menit: `500 % 60`.
3. Rata-rata per hari: pembagian biasa → `500 / 4` (hasil `float`).
4. Periksa: `8 * 60 + 20` harus sama dengan 500.

```python
# Durasi video dalam jam dan menit
print("jam:", 500 // 60)
print("menit:", 500 % 60)
print("per hari:", 500 / 4)
```

Keluaran:

```text
jam: 8
menit: 20
per hari: 125.0
```

Pemeriksaan: `8 * 60 + 20 = 480 + 20 = 500`. Benar. Perhatikan `125.0`:
walaupun 500 habis dibagi 4, operator `/` menghasilkan `float`.

## 6. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`8 / 2` menghasilkan `4`" | `/` selalu `float`: `4.0` |
| "`//` membulatkan ke bilangan terdekat" | `//` membulatkan **ke bawah**: `29 // 10` = `2`, bukan `3` |
| "`//` artinya membuang angka di belakang titik" | `//` membulatkan **ke bawah** (*floor*); hasilnya kebetulan sama hanya untuk hasil bagi positif (`-7 // 2` = `-4`, bukan `-3`) |
| "`%` adalah persen" | `%` adalah **sisa bagi**: `29 % 10` = `9` |
| "`2 ^ 3` adalah pangkat" | Pangkat ditulis `2 ** 3` |
| "Python menghitung dari kiri ke kanan saja" | Ikuti prioritas operator; hanya operator setingkat yang kiri ke kanan (kecuali `**`) |
| "`a + b / 2` adalah rata-rata a dan b" | Perlu kurung: `(a + b) / 2` |
| "`3,5` adalah tiga setengah di Python" | Desimal Python memakai titik: `3.5` |
| "`0.1 + 0.2` harus tepat `0.3`" | `float` adalah pendekatan; hasilnya `0.30000000000000004` |

## 7. Latihan terbimbing (`mod-w09.prac-02`, tidak dinilai)

1. Tentukan hasil dan jenisnya (`int` atau `float`) tanpa menjalankan:
   (a) `29 // 10` (b) `29 % 10` (c) `29 / 10` (d) `6 / 3` (e) `2.0 * 3`
   (f) `4 // 9` (g) `4 % 9`
2. Hitung langkah demi langkah dengan menulis ulang ekspresi:
   (a) `10 - 2 * 3 + 1` (b) `(10 - 2) * (3 + 1)` (c) `40 // 6 % 4`
   (d) `3 ** 2 * 2`
3. Seorang panitia punya 100 kursi dan ingin menyusunnya dalam baris
   berisi 12 kursi. Tulis program dua baris yang menampilkan
   `baris penuh: ...` dan `kursi sisa: ...`.
4. Ubah rumus "keliling lingkaran = 2 × 3.14 × r" untuk r = 5 menjadi
   satu pemanggilan `print`. Lalu tulis versi yang **salah** karena kurang
   tanda kurung untuk rumus "luas trapesium = (a + b) × t ÷ 2" dengan
   a = 6, b = 4, t = 3, dan jelaskan mengapa hasilnya berbeda.

## 8. Cek pemahaman (tidak dinilai)

- Mengapa `n % 2` dapat dipakai untuk mengetahui bilangan genap atau
  ganjil?
- Kamu membutuhkan jumlah bus berkapasitas 40 untuk 85 siswa. Apakah
  `85 // 40` sudah menjawab? Apa yang kurang?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `2` `int` (b) `9` `int` (c) `2.9` `float` (d) `2.0` `float`
   (e) `6.0` `float` (f) `0` `int` (g) `4` `int`.
2. (a) `10 - 6 + 1` → `4 + 1` → `5`.
   (b) `8 * 4` → `32`.
   (c) `//` dan `%` setingkat, kiri dulu: `40 // 6` = `6`, lalu
   `6 % 4` = `2`.
   (d) `**` dulu: `9 * 2` → `18`.
3. Salah satu jawaban:

   ```python
   print("baris penuh:", 100 // 12)
   print("kursi sisa:", 100 % 12)
   ```

   Keluaran `baris penuh: 8` dan `kursi sisa: 4`. Periksa:
   `8 * 12 + 4 = 100`.
4. `print(2 * 3.14 * 5)` menampilkan `31.400000000000002`: contoh nyata
   `float` sebagai pendekatan (`3.14` tidak tersimpan persis). Versi
   salah trapesium: `print(6 + 4 * 3 / 2)` menampilkan `12.0` karena hanya
   `4 * 3 / 2` yang dihitung dulu; versi benar
   `print((6 + 4) * 3 / 2)` menampilkan `15.0`.

Cek pemahaman: (1) bilangan genap habis dibagi 2 sehingga sisanya `0`;
bilangan ganjil selalu bersisa `1`. (2) Belum. `85 // 40` = `2` bus penuh,
tetapi `85 % 40` = `5` siswa tersisa masih membutuhkan satu bus lagi,
jadi dibutuhkan 3 bus. Memilih rumus yang benar menuntut kamu memahami
**arti** hasil, bukan hanya menghitungnya.

## Ringkasan

- Operator: `+ - * / // % **` dan minus di depan bilangan.
- `a // b` = hasil bagi dibulatkan ke bawah (⌊a ÷ b⌋, *floor*); `a % b` = sisanya;
  `a == (a // b) * b + a % b`.
- `/` selalu menghasilkan `float`; operasi dengan `float` menghasilkan
  `float`; `int` dengan `int` (selain `/`) menghasilkan `int`.
- `float` adalah pendekatan; test W9 memakai bilangan sederhana.
- Prioritas: kurung → `**` (kanan ke kiri) → minus di depan →
  `* / // %` → `+ -` (setingkat: kiri ke kanan).
- Bila ragu, pakai tanda kurung dan hitung langkah demi langkah.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Operator | operator | Simbol operasi, misalnya `+` atau `//` |
| Operand | operand | Nilai yang dikenai operator |
| Pembagian bulat | floor division | `//`: hasil bagi dibulatkan ke bawah (bilangan bulat terbesar yang tidak lebih besar daripada `a / b`) |
| Sisa bagi | modulo | `%`: sisa setelah pembagian bulat |
| Pangkat | exponentiation | `**` |
| Prioritas operator | operator precedence | Aturan operator mana yang dihitung lebih dulu |
| Bilangan bulat | integer (`int`) | Bilangan tanpa bagian desimal, misalnya `7` |
| Bilangan desimal | floating-point number (`float`) | Bilangan dengan titik desimal, misalnya `7.0` atau `2.5` |
| Ekspresi | expression | Bagian kode yang dihitung menjadi sebuah nilai |
