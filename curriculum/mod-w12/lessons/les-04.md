---
lesson_id: mod-w12.les-04
practice_id: mod-w12.prac-04
module_id: mod-w12
content_version: "1.0"
title: "Debugging: Penelusuran Balik, Penelusuran dengan print, dan Kasus Uji"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w12-debug-01, comp-w12-collection-01]
prerequisites: [mod-w11]
accessibility:
  diagrams:
    - id: dg-w12-06
      alt: "Siklus debugging lima langkah berbentuk lingkaran."
      long_description: >
        Lima kotak tersusun melingkar dengan panah searah jarum jam:
        "1 jalankan kasus uji yang hasilnya diketahui", "2 baca penelusuran
        balik atau bandingkan hasil", "3 telusuri nilai dengan print",
        "4 perbaiki satu penyebab", "5 jalankan ulang SEMUA kasus uji". Dari
        kotak 5 panah kembali ke kotak 1 bila masih ada kasus yang gagal; bila
        semua lulus, panah keluar ke "selesai, hapus print penelusuran".
  tables_with_core_data: ["Tabel tiga jenis bug", "Tabel membaca penelusuran balik", "Tabel kasus uji", "Tabel miskonsepsi"]
  english_terms: [debugging, bug, traceback, error, test case, expected result, actual result, trace print, regression test, off-by-one error]
---

# Pelajaran 4 — Debugging: Penelusuran Balik, Penelusuran dengan `print`, dan Kasus Uji

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Membedakan tiga jenis bug: kesalahan sintaks, error saat program
   berjalan, dan kesalahan logika (hasil salah tanpa error).
2. Membaca **penelusuran balik** (*traceback*): jenis error dan nomor baris
   tempat error terjadi, termasuk di dalam fungsi.
3. Menelusuri nilai variabel dengan `print` untuk menemukan kapan nilainya
   mulai salah.
4. Menyusun **kasus uji** dengan hasil yang diketahui, termasuk nilai
   batas, data kosong, serta elemen pertama dan terakhir.
5. Memperbaiki bug lalu menjalankan ulang semua kasus uji.

## Mengapa ini penting?

Hampir tidak ada program yang langsung benar. Perulangan dan fungsi
menambah jenis bug baru: kurang atau lebih satu putaran, akumulator yang
tereset, atau `return` di tempat yang salah. **Debugging** (*awakutu*)
adalah cara sistematis untuk menemukan dan memperbaiki bug. Kamu tidak
perlu menebak-nebak. Di mini-project W12, kamu memperbaiki fungsi yang
rusak, dan kebenaran perbaikanmu dibuktikan oleh **test regresi**, yaitu
kasus uji yang dulu gagal karena bug itu.

## 1. Tiga jenis bug

| Jenis | Tanda | Contoh |
|---|---|---|
| Kesalahan sintaks | Program tidak berjalan sama sekali; `SyntaxError` menyebut baris yang salah tulis | titik dua hilang setelah `while` |
| Error saat berjalan | Program berhenti di tengah dengan penelusuran balik | `IndexError` karena indeks terlalu besar; `KeyError` karena kunci belum ada |
| Kesalahan logika | Program selesai **tanpa** error, tetapi hasilnya salah | `range(1, len(data))` melewati elemen pertama |

Kesalahan logika paling sulit ditemukan, karena Python tidak memberi
peringatan apa pun. Hanya **kasus uji** dengan hasil yang diketahui yang
dapat menunjukkannya.

## 2. Membaca penelusuran balik

```python
nilai = [70, 80]
i = 0
while i <= len(nilai):
    print(nilai[i])
    i += 1
```

Program ini mencetak `70` dan `80`, lalu berhenti. Bagian akhir penelusuran
baliknya kurang lebih seperti ini:

```text
Traceback (most recent call last):
  File "program.py", line 4, in <module>
IndexError: list index out of range
```

| Bagian | Cara membaca |
|---|---|
| Baris terakhir | **Jenis error** (`IndexError`) dan pesannya |
| `line 4` terakhir | Baris **tempat error terjadi** (`print(nilai[i])`), bukan baris `while` |
| Bentuk lain di versi Python berbeda | Versi baru menambah baris kode dan tanda `^`; isi pesan bisa berbeda. Yang dinilai di kursus ini hanya **jenis** dan **nomor baris** (KA-08.2) |

Penyebabnya: `i <= len(nilai)` membuat `i` mencapai 2, padahal indeks
terbesar adalah 1. Perbaikannya `while i < len(nilai):`.

**Error di dalam fungsi.** Penelusuran balik menyebut dua tempat: baris
pemanggilan, lalu baris di dalam fungsi tempat error terjadi.

```python
def ambil_kedua(data):
    return data[1]

print(ambil_kedua([5]))
```

```text
Traceback (most recent call last):
  File "program.py", line 4, in <module>
  File "program.py", line 2, in ambil_kedua
IndexError: list index out of range
```

Baca dari **bawah**: error terjadi di baris 2 (di dalam `ambil_kedua`),
dan fungsi itu dipanggil dari baris 4. Perbaiki penyebab di baris 2, atau
pastikan pemanggil memberi data sesuai domain fungsi.

## 3. Penelusuran dengan `print`

Untuk kesalahan logika, tampilkan nilai variabel di setiap putaran.

```python
def total_genap(data):
    total = 0
    for i in range(1, len(data)):
        print("i =", i, "total =", total)
        if data[i] % 2 == 0:
            total += data[i]
    return total

print(total_genap([4, 7, 6]))
```

```text
i = 1 total = 0
i = 2 total = 0
6
```

Seharusnya hasilnya 10 (4 + 6). Penelusuran menunjukkan `i` mulai dari 1,
sehingga `data[0]` (4) tidak pernah diperiksa. Perbaikannya
`range(len(data))`. Setelah bug ditemukan, **hapus** `print` penelusuran.
Di lab fungsi, `print` di dalam fungsi diabaikan pemeriksa, tetapi tetap
membuat programmu sulit dibaca.

## 4. Kasus uji

**Kasus uji** (*test case*) berisi masukan dan **hasil yang diharapkan**
yang kamu hitung tangan **sebelum** menjalankan program. Hasil program
dibandingkan dengan hasil yang diharapkan itu.

| Jenis kasus | Contoh untuk `total_genap` | Mengapa |
|---|---|---|
| Biasa | `[4, 7, 6]` → 10 | Memeriksa perilaku utama |
| Elemen pertama/terakhir memenuhi syarat | `[2, 3]` → 2; `[3, 8]` → 8 | Menangkap bug kurang/lebih satu di awal atau akhir |
| Data kosong | `[]` → 0 | Badan perulangan tidak dijalankan sama sekali |
| Tidak ada yang memenuhi | `[1, 3]` → 0 | Akumulator tetap pada nilai awal |
| Nilai batas aturan | untuk aturan `> 75`: data berisi tepat 75 | Menangkap `>` yang tertukar dengan `>=` |

Kasus uji yang baik dipilih agar bagian yang dicurigai **benar-benar
diuji**. Pada `total_genap` versi rusak, kasus `[3, 8]` lulus (hasilnya 8),
sedangkan `[2, 3]` gagal (hasilnya 0, seharusnya 2). Satu kasus yang lulus
belum membuktikan program benar.

## 5. Langkah debugging

*Deskripsi diagram dg-w12-06:* jalankan kasus uji → baca penelusuran balik
atau bandingkan hasil → telusuri dengan `print` → perbaiki satu penyebab →
jalankan ulang semua kasus uji.

1. **Reproduksi:** temukan kasus uji yang gagal dan catat hasil yang
   diharapkan.
2. **Baca:** untuk error, baca jenis dan baris di penelusuran balik; untuk
   hasil salah, bandingkan hasil program dengan hasil yang diharapkan.
3. **Telusuri:** tambahkan `print` sebelum baris yang dicurigai.
4. **Perbaiki satu penyebab**, lalu
5. **Jalankan ulang semua kasus uji**, termasuk yang tadinya lulus. Kasus
   yang dulu gagal karena bug disebut **test regresi**: ia harus tetap
   lulus setelah perbaikan dan setelah perubahan berikutnya.

Perbaikan yang "membuat error hilang" belum tentu benar. Misalnya,
mengganti `nilai[i]` dengan `nilai[0]` menghilangkan `IndexError`, tetapi
kasus uji akan menunjukkan hasilnya salah.

## 6. Contoh terbimbing

**Soal:** Fungsi berikut seharusnya mengembalikan banyak nilai yang
**kurang dari** `batas` di `data` (list bilangan bulat, boleh kosong).
Temukan dan perbaiki bugnya.

```python
def hitung_kurang(data, batas):
    jumlah = 0
    for i in range(len(data) - 1):
        if data[i] <= batas:
            jumlah += 1
    return jumlah

print(hitung_kurang([5, 9, 2], 4))
print(hitung_kurang([3, 1, 8], 3))
```

```text
0
2
```

**Penyelesaian:**

1. Kasus uji dengan hasil yang dihitung tangan: `([5, 9, 2], 4)` → 1
   (hanya 2, di posisi terakhir); `([3, 1, 8], 3)` → 1 (hanya 1; 3 tidak
   kurang dari 3); `([], 4)` → 0.
2. Kedua kasus pertama gagal: hasilnya 0 dan 2.
3. Penelusuran `print(i, data[i])` di awal badan menampilkan indeks 0 dan 1
   saja. Elemen **terakhir** tidak pernah diperiksa (`range(len(data) - 1)`).
4. Pada kasus kedua, 3 ikut terhitung karena `<=`. Aturannya "kurang dari",
   jadi operatornya `<`.
5. Perbaiki **keduanya**, lalu jalankan ulang semua kasus uji:

```python
def hitung_kurang(data, batas):
    jumlah = 0
    for x in data:
        if x < batas:
            jumlah += 1
    return jumlah

print(hitung_kurang([5, 9, 2], 4))
print(hitung_kurang([3, 1, 8], 3))
print(hitung_kurang([], 4))
```

```text
1
1
0
```

Perhatikan: setiap kasus uji di atas menguji **satu** bug. Versi yang hanya
memperbaiki `range` masih memberi 2 untuk `([3, 1, 8], 3)`, dan versi yang
hanya memperbaiki `<` masih memberi 0 untuk `([5, 9, 2], 4)`. Kasus
`([], 4)` lulus pada semua versi, jadi kasus itu tidak membuktikan apa pun
tentang kedua bug. Pilih kasus uji yang membuat setiap bug terlihat.

## 7. Pratinjau capstone (tidak dinilai di W12)

Capstone W16 meminta empat fungsi bertanda tangan tetap: `parse_line`,
`validasi`, `total_per_modul`, dan `buat_laporan` (kontrak KA-10). Semua
yang dibutuhkan sudah kamu pelajari:

- `split`, `strip`, `isdigit`, `len`, dict, dan list (W10);
- kondisi dan `and`/`or`/`not` (W11);
- `for` atas list record, akumulasi per kunci dengan `if k in d`, `def`,
  dan `return` (W12).

Setiap fungsi capstone dinilai dengan test fungsi (KA-03), sehingga
kebiasaan menulis kasus uji sendiri sebelum menyerahkan akan sangat
membantu. Rincian aturan validasi capstone ditetapkan kontrak KA-10 dan
dibahas di W16.

## 8. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Penelusuran balik menunjuk baris `for`/`while`" | Menunjuk baris tempat error **terjadi**; baca baris `line N` terakhir |
| "Tidak ada error berarti program benar" | Kesalahan logika tidak memberi error; hanya kasus uji yang menunjukkannya |
| "Satu kasus uji yang lulus membuktikan perbaikan" | Jalankan ulang semua kasus uji, termasuk nilai batas, data kosong, dan elemen pertama/terakhir |
| "`print` penelusuran mengubah hasil fungsi" | `print` hanya menampilkan; nilai kembali tetap sama |
| "Perbaikan yang menghilangkan error pasti benar" | Bandingkan hasilnya dengan hasil yang diharapkan |

## 9. Latihan terbimbing (`mod-w12.prac-04`, tidak dinilai)

1. Program berikut berhenti dengan error. Tulis jenis error dan nomor
   barisnya tanpa menjalankan:

   ```python
   stok = {"pena": 3}
   barang = "buku"
   stok[barang] += 1
   print(stok)
   ```

2. Fungsi `total_genap` versi rusak di bagian 3: kasus uji mana yang lulus
   dan mana yang gagal di antara `[]`, `[6, 1]`, `[1, 6]`?
3. Tulis tiga kasus uji (masukan dan hasil yang diharapkan) untuk fungsi
   yang mengembalikan nilai **terbesar** sebuah list tidak kosong, termasuk
   satu kasus yang menangkap bug "nilai awal 0".
4. Mengapa mengganti `while i <= len(nilai):` di bagian 2 menjadi
   `while i < len(nilai) + 1:` **tidak** memperbaiki bug?

## 10. Cek pemahaman (tidak dinilai)

- Apa yang kamu cari lebih dulu di penelusuran balik?
- Mengapa test regresi tetap dijalankan setelah bug diperbaiki?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. `KeyError` di baris 3: kunci `"buku"` belum ada; periksa
   `if barang in stok` dulu (W11).
2. `[]` lulus (0); `[1, 6]` lulus (6); `[6, 1]` gagal (0, seharusnya 6),
   karena elemen pertama dilewati.
3. Contoh: `[3, 9, 4]` → 9 (terbesar di tengah); `[9, 2]` → 9 (terbesar
   di awal); `[-5, -2]` → -2 (semua negatif; menangkap nilai awal 0).
4. `i < len(nilai) + 1` sama dengan `i <= len(nilai)`, jadi `i` tetap
   mencapai 2. Yang benar `i < len(nilai)`.

Cek pemahaman: (1) Baris terakhir (jenis error) dan `line N` terakhir
(tempat error terjadi). (2) Agar bug yang sama tidak muncul lagi tanpa
disadari setelah perubahan berikutnya.

## Ringkasan

- Tiga jenis bug: sintaks, error saat berjalan, dan kesalahan logika.
- Penelusuran balik dibaca dari bawah: jenis error, lalu baris tempat error
  terjadi (di dalam fungsi bila error terjadi di sana).
- `print` penelusuran menampilkan nilai di setiap putaran; hapus setelah
  selesai.
- Kasus uji = masukan + hasil yang diharapkan, dihitung tangan lebih dulu;
  sertakan nilai batas, data kosong, dan elemen pertama/terakhir.
- Perbaiki satu penyebab, lalu jalankan ulang **semua** kasus uji (test
  regresi).

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Awakutu (debugging) | debugging | Proses menemukan dan memperbaiki bug secara sistematis |
| Bug | bug | Kesalahan di program yang membuat hasilnya salah atau program berhenti |
| Penelusuran balik | traceback | Laporan Python saat error: jenis error dan baris-baris yang sedang dijalankan |
| Galat (error) | error | Di sini `SyntaxError`, `IndexError`, `KeyError`, `NameError`, `ValueError` |
| Kasus uji | test case | Masukan beserta hasil yang diharapkan, dipakai untuk memeriksa program |
| Test regresi | regression test | Kasus uji yang dulu gagal karena bug, dijalankan ulang setelah setiap perubahan |
| Fungsi | function | Kelompok langkah bernama yang dapat dipanggil berkali-kali |
| Nilai kembali | return value | Nilai yang dikirim fungsi dengan `return` |
