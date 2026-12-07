---
lesson_id: mod-w12.les-01
practice_id: mod-w12.prac-01
module_id: mod-w12
content_version: "1.2"   # TPL-17 minor: 1.1 syarat berhenti while (W12-F01), judul tabel penelusuran (W12-F04), jaminan sentinel; 1.2 lima keadaan berhenti while (N03)
title: "Perulangan while dan Pemberian Nilai Gabungan"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w12-while-01, comp-w12-accum-01]
prerequisites: [mod-w11]
accessibility:
  diagrams:
    - id: dg-w12-01
      alt: "Diagram alir while: belah ketupat kondisi dengan panah kembali dari badan perulangan."
      long_description: >
        Dari atas, panah masuk ke belah ketupat bertuliskan "kondisi True?".
        Jalur True turun ke kotak "badan perulangan (mengubah variabel)". Dari
        kotak itu, panah kembali naik ke belah ketupat yang sama. Jalur False
        dari belah ketupat menuju kotak "baris setelah perulangan". Tulisan di
        samping: kondisi diperiksa sebelum setiap putaran; bila False sejak
        awal, badan tidak dijalankan sama sekali.
    - id: dg-w12-02
      alt: "Tabel penelusuran perulangan while: satu baris per pemeriksaan kondisi."
      long_description: >
        Tabel tiga kolom: nilai n sebelum pemeriksaan, hasil kondisi n < 15,
        dan tindakan. Baris: 2, True, n menjadi 6; 6, True, n menjadi 10; 10,
        True, n menjadi 14; 14, True, n menjadi 18; 18, False, keluar dari
        perulangan dan mencetak 18.
  tables_with_core_data: ["Tabel bagian while", "Tabel penelusuran", "Tabel pemberian nilai gabungan", "Tabel tiga syarat berhenti", "Tabel miskonsepsi"]
  english_terms: [loop, while loop, loop body, iteration, infinite loop, augmented assignment, trace table, condition, counter]
---

# Pelajaran 1 — Perulangan `while` dan Pemberian Nilai Gabungan

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menulis perulangan `while` dengan kondisi, titik dua, dan badan yang
   menjorok.
2. Menelusuri `while` dengan tabel penelusuran (seperti *trace table* W8):
   kondisi diperiksa **sebelum** setiap putaran.
3. Memakai `+=` dan `-=` untuk mengubah variabel dari nilai lamanya.
4. Memprediksi banyak putaran, termasuk **nol putaran**, dan nilai akhir
   yang dapat melewati batas.
5. Mengenali perulangan yang tidak pernah berhenti dan memperbaikinya.

## Mengapa ini penting?

Sampai W11, setiap baris program dijalankan paling banyak satu kali. Di W11
kamu bahkan menulis pemeriksaan yang sama dua kali untuk dua baris data,
karena belum ada cara mengulang. **Perulangan** (*loop*) membuat program
mengulang sekelompok baris selama sebuah kondisi terpenuhi: menabung sampai
target tercapai, mengurangi stok sampai habis, atau membaca data sampai
tanda selesai. Di W8 kamu sudah menggambar perulangan di diagram alir dan
menelusurinya dengan tabel; sekarang bentuk itu ditulis dalam Python.

## 1. Bentuk `while`

```python
n = 2
while n < 15:
    n = n + 4
print(n)
```

```text
18
```

| Bagian | Arti |
|---|---|
| `while n < 15:` | Kata kunci `while`, **kondisi**, lalu titik dua (seperti `if`) |
| Baris yang menjorok | **Badan perulangan**: dijalankan setiap kali kondisi `True` |
| Baris yang tidak menjorok | Dijalankan **setelah** perulangan selesai |

*Deskripsi diagram dg-w12-01:* kondisi True? → ya: badan, lalu kembali ke
kondisi; tidak: baris setelah perulangan.

Perbedaannya dengan `if`: setelah badan selesai, Python **kembali** ke
kondisi dan memeriksanya lagi. Setiap pengulangan badan disebut satu
**putaran** (*iteration*).

## 2. Menelusuri `while` dengan tabel

*Deskripsi tabel dg-w12-02.* Tabel penelusuran program di bagian 1
(`n = 2`, `while n < 15:`, `n = n + 4`) mencatat nilai variabel setiap
kali kondisi diperiksa:

| `n` sebelum diperiksa | `n < 15` | Tindakan |
|---|---|---|
| 2 | `True` | badan: `n` menjadi 6 |
| 6 | `True` | badan: `n` menjadi 10 |
| 10 | `True` | badan: `n` menjadi 14 |
| 14 | `True` | badan: `n` menjadi 18 |
| 18 | `False` | keluar, lalu `print(n)` mencetak 18 |

Perhatikan dua hal:

- Kondisi diperiksa **lima** kali, tetapi badan hanya dijalankan **empat**
  kali. Pemeriksaan terakhir yang menghasilkan `False` menghentikan
  perulangan.
- Nilai akhir (18) **tidak** berhenti "sebelum melewati batas". Perulangan
  tidak tahu batasnya akan dilewati; ia hanya memeriksa kondisi di awal
  putaran berikutnya.

## 3. Pemberian nilai gabungan: `+=` dan `-=`

Mengubah variabel dari nilai lamanya sangat sering ditulis, sehingga Python
menyediakan bentuk singkat:

| Bentuk singkat | Sama dengan | Arti |
|---|---|---|
| `x += 5` | `x = x + 5` | ambil nilai lama `x`, tambah 5, simpan lagi di `x` |
| `x -= 4` | `x = x - 4` | ambil nilai lama `x`, kurangi 4, simpan lagi di `x` |
| `teks += "!"` | `teks = teks + "!"` | gabungkan teks (W10) |

```python
x = 8
x += 5
x -= 4
print(x)
skor = "A"
skor += "B"
print(skor)
```

```text
9
AB
```

`+=` **bukan** `= +`. Baris `x =+ 5` sah secara sintaks, tetapi artinya
`x = +5`: nilai lama dibuang dan diganti 5. Tulis tanda operasi **sebelum**
tanda sama dengan.

## 4. Nol putaran dan nilai akhir

Karena kondisi diperiksa sebelum putaran pertama, badan bisa **tidak
dijalankan sama sekali**:

```python
antre = 0
while antre > 0:
    print("layani")
    antre -= 1
print("tutup")
```

```text
tutup
```

`0 > 0` sudah `False` sejak awal, jadi `print("layani")` tidak pernah
dijalankan. `while` tidak "mencoba sekali dulu".

Variabel yang dipakai di dalam perulangan tetap ada setelah perulangan
selesai, dengan nilai terakhirnya:

```python
total = 0
i = 2
while i <= 6:
    total += i
    i += 2
print(total, i)
```

```text
12 8
```

Setelah putaran ketiga, `i` menjadi 8, kondisi `8 <= 6` bernilai `False`,
dan perulangan berhenti. Karena itu `i` bernilai 8, bukan 6.

## 5. Tiga syarat agar `while` berhenti dengan benar

Di W12, perulangan `while` berhenti karena **kondisinya menjadi `False`**.
Untuk pola ini ada tiga syarat:

| Syarat | Contoh di program bagian 6 | Bila dilupakan |
|---|---|---|
| Variabel kondisi diberi nilai awal **sebelum** `while` | `jumlah = int(input())` | `NameError`, atau perulangan mulai dari nilai yang salah |
| Kondisi memakai operator batas yang tepat | `jumlah < batas` (berhenti saat jumlah tepat sama dengan batas) | satu putaran terlalu banyak atau terlalu sedikit |
| Badan **mengubah** variabel kondisi ke arah yang membuat kondisi `False` | `jumlah = jumlah * 2` | bila kondisi `True` di awal: perulangan tidak pernah berhenti |

```python
# SENGAJA-SALAH: perulangan tidak pernah berhenti
k = 10
while k > 0:
    print(k)
```

Badan tidak pernah mengubah `k`, jadi `k > 0` selalu `True`: program
mencetak `10` terus-menerus. Perubahan ke arah yang salah juga tidak
berhenti, misalnya `k += 1` untuk kondisi `k > 0`. Di aplikasi, program
seperti ini dihentikan oleh batas waktu dan dinilai `FAIL_TIMEOUT`. Saat
mencoba sendiri di komputer, hentikan program yang tidak berhenti dengan
**Ctrl+C**.

Bedakan lima keadaan:

| Keadaan | Yang terjadi |
|---|---|
| Kondisi sudah `False` sejak awal | Badan dijalankan 0 kali, ke mana pun arah perubahannya (bagian 4) |
| Kondisi `True`, badan mengubah variabel ke arah batas | Berhenti setelah beberapa putaran, saat kondisi menjadi `False` |
| `return` di dalam fungsi (pelajaran 3) | Perulangan dan fungsinya berhenti seketika, walau kondisi masih `True` |
| Error di dalam badan | Seluruh program berhenti dengan penelusuran balik (pelajaran 4) |
| Kondisi `True`, variabel tidak diubah atau menjauhi batas, tanpa `return` dan tanpa error | Tidak pernah berhenti, seperti contoh di atas |

Syarat ketiga di tabel atas berlaku untuk keadaan kedua: perulangan yang
berhenti lewat kondisinya.

## 6. Menghitung putaran dengan penghitung

Variabel yang bertambah 1 di setiap putaran disebut **penghitung**
(*counter*). Contoh: sebuah koloni bakteri (fiktif) berlipat dua setiap
jam. Berapa jam sampai jumlahnya mencapai atau melewati batas? (Masukan:
jumlah awal 1–999 dan batas 1–999999, keduanya bilangan bulat yang dijamin
sah. Jumlah awal minimal 1 penting: dengan 0, `jumlah * 2` tetap 0, sehingga
kondisi tidak pernah menjadi `False`.)

```python
jumlah = int(input())
batas = int(input())
jam = 0
while jumlah < batas:
    jumlah = jumlah * 2
    jam += 1
print("jam:", jam)
print("jumlah akhir:", jumlah)
```

Dengan masukan `3` lalu `50`:

```text
jam: 5
jumlah akhir: 96
```

| `jumlah` sebelum diperiksa | `jumlah < batas` | `jam` setelah badan |
|---|---|---|
| 3 | `True` | 1 (jumlah 6) |
| 6 | `True` | 2 (jumlah 12) |
| 12 | `True` | 3 (jumlah 24) |
| 24 | `True` | 4 (jumlah 48) |
| 48 | `True` | 5 (jumlah 96) |
| 96 | `False` | keluar |

Dengan masukan `60` lalu `50`, program mencetak `jam: 0` dan
`jumlah akhir: 60`, karena batas sudah tercapai sebelum perulangan. Uji
juga nilai yang membuat jumlah **tepat sama** dengan batas, misalnya `5`
lalu `40`: hasilnya 3 jam (5, 10, 20, 40), karena `40 < 40` bernilai
`False`.

## 7. Contoh terbimbing: membaca sampai tanda selesai

**Soal:** Baca bilangan bulat satu per baris (masing-masing 1–3 digit,
0–999, dijamin sah). Bilangan `0` menandakan data selesai dan tidak ikut
dijumlahkan; masukan dijamin diakhiri `0`. Cetak banyak bilangan dan jumlahnya.

**Penyelesaian:**

1. Baca bilangan pertama **sebelum** perulangan, supaya kondisi punya nilai
   awal.
2. Selama bilangan bukan 0: tambahkan ke jumlah, tambah penghitung, lalu
   baca bilangan berikutnya di **akhir** badan.
3. Setelah perulangan, cetak hasil.

```python
angka = int(input())
banyak = 0
jumlah = 0
while angka != 0:
    jumlah += angka
    banyak += 1
    angka = int(input())
print("banyak:", banyak)
print("jumlah:", jumlah)
```

Dengan masukan `12`, `30`, `8`, `0`:

```text
banyak: 3
jumlah: 50
```

Bila masukan pertama sudah `0`, program mencetak `banyak: 0` dan
`jumlah: 0`. Membaca bilangan berikutnya di akhir badan adalah perubahan
yang membuat perulangan dapat berhenti.

## 8. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Badan `while` selalu dijalankan minimal sekali" | Kondisi diperiksa dulu; badan bisa dijalankan 0 kali |
| "Perulangan berhenti sebelum nilainya melewati batas" | Kondisi diperiksa di awal putaran; nilai akhir dapat melewati batas (mis. 18 untuk `n < 15`, atau 96 untuk batas 50) |
| "`x =+ 1` sama dengan `x += 1`" | `x =+ 1` berarti `x = +1` (nilai lama hilang) |
| "Kondisi diperiksa terus-menerus di tengah badan" | Kondisi hanya diperiksa di awal setiap putaran; badan dijalankan sampai selesai dulu (kecuali error, atau `return` di dalam fungsi, pelajaran 3) |
| "Variabel perulangan hilang setelah perulangan selesai" | Variabel tetap ada dengan nilai terakhirnya |

## 9. Latihan terbimbing (`mod-w12.prac-01`, tidak dinilai)

1. Tulis tabel penelusuran dan output:
   `n = 30` lalu `while n > 8: n -= 7` lalu `print(n)`.
2. Berapa kali `print("coba")` dijalankan bila awalnya `k = 7` dan
   kondisinya `while k < 4:` dengan badan `print("coba")` dan `k += 1`?
3. Untuk program di bagian 6, tulis output untuk masukan
   (a) `7` lalu `100` (b) `100` lalu `100`.
4. Program berikut tidak pernah berhenti. Perbaiki satu baris:

   ```python
   # SENGAJA-SALAH: perulangan tidak pernah berhenti
   sisa = 10
   while sisa > 0:
       sisa += 2
   print(sisa)
   ```

## 10. Cek pemahaman (tidak dinilai)

- Mengapa `while` dapat menjalankan badannya nol kali?
- Sebutkan tiga syarat agar `while` berhenti lewat kondisinya.

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. `n` diperiksa dengan nilai 30, 23, 16, 9 (True) lalu 2 (False); output
   `2`.
2. Nol kali: `7 < 4` sudah `False` sejak awal.
3. (a) `jam: 4`, `jumlah akhir: 112` (7, 14, 28, 56, 112) (b) `jam: 0`,
   `jumlah akhir: 100` (jumlah sudah sama dengan batas).
4. Ganti `sisa += 2` menjadi `sisa -= 2`. Perulangan berhenti saat `sisa`
   menjadi 0, lalu mencetak `0`.

Cek pemahaman: (1) Kondisi diperiksa sebelum putaran pertama; bila sudah
`False`, badan dilewati. (2) Nilai awal sebelum `while`, operator batas
yang tepat, dan perubahan variabel kondisi di badan ke arah yang membuat
kondisi `False` (untuk perulangan yang berhenti lewat kondisinya; `return`
di dalam fungsi dan error juga menghentikan perulangan).

## Ringkasan

- `while kondisi:` mengulang badan selama kondisi `True`; kondisi diperiksa
  **sebelum** setiap putaran, jadi badan bisa dijalankan 0 kali.
- `x += a` sama dengan `x = x + a`; `x -= a` sama dengan `x = x - a`.
- Nilai akhir dapat melewati batas; uji nilai yang membuat perulangan
  berhenti **tepat** di batas.
- Bila kondisi `True` di awal, perulangan berhenti lewat kondisinya hanya
  bila badan mengubah variabel kondisi ke arah yang membuat kondisi
  `False`; tanpa perubahan itu (dan tanpa `return` di dalam fungsi atau
  error), perulangan tidak pernah berhenti. Bila kondisi `False` sejak
  awal, badan tidak dijalankan sama sekali.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Perulangan | loop | Bagian program yang dijalankan berulang kali |
| Kondisi | condition | Ekspresi bernilai benar atau salah yang diperiksa sebelum setiap putaran |
| Badan perulangan | loop body | Baris-baris yang menjorok di bawah `while` |
| Putaran | iteration | Satu kali badan perulangan dijalankan |
| Perulangan tak berhenti | infinite loop | Perulangan yang kondisinya tidak pernah menjadi `False` dan tidak diakhiri cara lain (`return` di dalam fungsi atau error) |
| Pemberian nilai | assignment | Menyimpan nilai ke variabel dengan `=` |
| Pemberian nilai gabungan | augmented assignment | `+=` atau `-=`: mengubah variabel dari nilai lamanya |
| Penghitung | counter | Variabel yang bertambah 1 di setiap putaran |
| Tabel penelusuran | trace table | Tabel nilai variabel di setiap langkah (W8) |
