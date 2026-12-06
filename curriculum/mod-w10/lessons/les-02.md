---
lesson_id: mod-w10.les-02
practice_id: mod-w10.prac-02
module_id: mod-w10
content_version: "1.2"   # TPL-17 minor: 1.1 definisi isdigit() dengan batas domain ASCII (W10-F01); 1.2 syarat rumus b − a slicing, tipe hasil metode vs imutabilitas (W10-F03, W10-F04); indeks terbesar untuk teks tidak kosong (audit horizontal)
title: "Mengolah Teks: len, Indeks, Slicing, dan Metode String"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w10-string-01, comp-w10-convert-01]
prerequisites: [mod-w10.les-01]
bridges: [KA-06]            # KA-06.2: A[1] (W8, elemen pertama) ↔ a[0] (Python, elemen pertama)
accessibility:
  diagrams:
    - id: dg-w10-03
      alt: "Teks KOMPUTER dengan nomor indeks positif dan negatif."
      long_description: >
        Delapan kotak berisi huruf K, O, M, P, U, T, E, R. Di atas setiap
        kotak tertulis indeks positif 0 sampai 7. Di bawah setiap kotak
        tertulis indeks negatif -8 sampai -1. Panah menunjuk kotak K
        dengan label indeks 0, elemen pertama; panah menunjuk kotak R
        dengan label indeks -1, elemen terakhir.
    - id: dg-w10-04
      alt: "Slicing [2:5] pada KOMPUTER sebagai potongan di antara kotak."
      long_description: >
        Kotak huruf K O M P U T E R dengan garis potong vertikal di
        antara kotak. Garis diberi nomor 0 sampai 8 di batas kiri setiap
        kotak. Potongan dari garis 2 sampai garis 5 diwarnai, mencakup
        M, P, U. Label: [2:5] mengambil indeks 2, 3, 4; indeks 5 tidak
        ikut.
  tables_with_core_data: ["Tabel jembatan indeks W8", "Tabel slicing", "Tabel batas rumus b - a", "Tabel metode string", "Tabel tipe hasil metode", "Tabel split", "Tabel miskonsepsi"]
  english_terms: [string, concatenation, length, index, negative index, slicing, method, immutable, whitespace, IndexError]
---

# Pelajaran 2 — Mengolah Teks: len, Indeks, Slicing, dan Metode String

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menggabung dan mengulang teks, serta menghitung panjangnya dengan
   `len()`.
2. Mengambil satu karakter dengan **indeks** (dimulai dari 0, termasuk
   indeks negatif) dan menjelaskan perbedaannya dengan notasi `A[1]` di W8.
3. Mengambil potongan teks dengan **slicing** `[a:b]` dan bentuk
   singkatnya.
4. Memakai metode `upper()`, `strip()`, `split()`, dan `isdigit()`,
   menyebutkan tipe hasil masing-masing (teks, list, atau `bool`), dan
   menjelaskan bahwa metode tidak mengubah teks aslinya.
5. Memeriksa apakah sebuah potongan teks ada di dalam teks lain dengan
   `in`.

## Mengapa ini penting?

Hampir semua data yang diketik manusia datang sebagai teks: nama,
tanggal, alamat, satu baris data dari berkas. Sebelum dapat dihitung atau
dirangkum, teks itu harus **dibersihkan** (spasi berlebih), **dipotong**
(mengambil tahun dari tanggal), atau **dipecah** (memisahkan nama dan
nilai). Capstone W16 membaca baris seperti `2025-03-14;W10;45` dan harus
memotong, memecah, dan memeriksa setiap bagiannya. Pelajaran ini memberi
semua alat itu.

## 1. Menggabung, mengulang, dan `len()`

| Operasi | Contoh | Hasil |
|---|---|---|
| Penggabungan `+` | `"buku" + "ku"` | `"bukuku"` |
| Pengulangan `*` | `"-" * 5` | `"-----"` |
| Panjang `len()` | `len("buku ku")` | `7` |

`len()` menghitung **semua karakter**, termasuk spasi dan tanda baca.
`len("")` bernilai `0`.

```python
garis = "=" * 10
judul = "Laporan" + " " + "Kelas"
print(garis)
print(judul, len(judul))
```

```text
==========
Laporan Kelas 13
```

## 2. Indeks: mengambil satu karakter

*Deskripsi diagram dg-w10-03:* `KOMPUTER` dengan indeks 0–7 di atas dan
-8 sampai -1 di bawah; indeks 0 = K (pertama), indeks -1 = R (terakhir).

Setiap karakter teks punya nomor posisi yang disebut **indeks**. Python
memulai indeks dari **0**. Karakter diambil dengan kurung siku:

```python
kata = "KOMPUTER"
print(kata[0], kata[1], kata[7])
print(kata[-1], kata[-2])
```

```text
K O R
R E
```

### Jembatan dari W8: `A[1]` menjadi `a[0]`

Di W8 kamu menulis daftar di kertas dengan nomor mulai **1**: `A[1]`
adalah nilai pertama. Python menomori mulai **0**. Isinya sama; hanya
nomornya bergeser satu.

| Yang dimaksud | Notasi W8 (mulai 1) | Python (mulai 0) | Untuk `"KOMPUTER"` |
|---|---|---|---|
| Elemen pertama | `A[1]` | `a[0]` | `"K"` |
| Elemen kedua | `A[2]` | `a[1]` | `"O"` |
| Elemen ke-k | `A[k]` | `a[k - 1]` | ke-3: `a[2]` = `"M"` |
| Elemen terakhir (n elemen) | `A[n]` | `a[n - 1]` atau `a[-1]` | `a[7]` = `a[-1]` = `"R"` |

Cara mengingat: **indeks Python = berapa langkah dari awal**. Karakter
pertama berjarak 0 langkah dari awal.

**Indeks negatif** menghitung dari belakang: `-1` adalah karakter
terakhir, `-2` sebelum terakhir, dan seterusnya. Indeks negatif berguna
ketika panjang teks tidak diketahui.

### Indeks di luar jangkauan: `IndexError`

Teks `"KOMPUTER"` berisi 8 karakter, jadi indeks yang sah adalah 0 sampai 7
(atau -8 sampai -1). `kata[8]` menghentikan program dengan **`IndexError`**:

```python
# SENGAJA-SALAH: indeks 8 tidak ada pada teks 8 karakter
kata = "KOMPUTER"
print(kata[8])
```

```text
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    print(kata[8])
IndexError: string index out of range
```

Untuk teks yang tidak kosong, indeks terbesar adalah `len(teks) - 1`;
teks kosong `""` tidak punya indeks yang sah.

## 3. Slicing: mengambil potongan teks

*Deskripsi diagram dg-w10-04:* garis potong 0–8 di antara huruf
`KOMPUTER`; `[2:5]` mencakup M, P, U; indeks 5 tidak ikut.

**Slicing** `teks[a:b]` mengambil potongan dari indeks `a` **sampai
sebelum** indeks `b`. Karakter di indeks `b` **tidak ikut**. Bila
`0 <= a <= b <= len(teks)`, banyaknya karakter hasil tepat `b - a`.

Cara paling mudah membayangkannya: indeks slicing menunjuk **garis potong
di antara karakter**, bukan karakternya. `[2:5]` memotong di garis 2 dan
garis 5, sehingga yang terambil adalah tiga karakter di antaranya.

| Kode (`kata = "KOMPUTER"`) | Hasil | Penjelasan |
|---|---|---|
| `kata[2:5]` | `"MPU"` | Indeks 2, 3, 4 (5 − 2 = 3 karakter) |
| `kata[0:4]` | `"KOMP"` | Empat karakter pertama |
| `kata[:4]` | `"KOMP"` | `a` dikosongkan = mulai dari awal |
| `kata[4:]` | `"UTER"` | `b` dikosongkan = sampai akhir |
| `kata[-3:]` | `"TER"` | Tiga karakter terakhir |
| `kata[:]` | `"KOMPUTER"` | Salinan utuh |
| `kata[5:20]` | `"TER"` | Slicing tidak pernah IndexError; berhenti di akhir teks (3 karakter, bukan 20 − 5 = 15) |

**Batas rumus `b - a`.** Rumus itu hanya berlaku bila kedua batas berada di
dalam teks dan `a` tidak melewati `b`:

| Kode | Hasil | Mengapa bukan `b - a` |
|---|---|---|
| `"abc"[0:10]` | `"abc"` (3 karakter) | `b` = 10 melewati panjang 3; slicing berhenti di akhir teks |
| `"abc"[2:1]` | `""` (teks kosong) | `a` ≥ `b`: tidak ada karakter di antara kedua garis |
| `"abc"[5:9]` | `""` (teks kosong) | `a` sudah melewati akhir teks |

Indeks negatif diubah dulu menjadi `len(teks) + indeks`: `kata[-3:]` sama
dengan `kata[5:]` karena `len(kata)` = 8.

Contoh nyata: tanggal berformat `YYYY-MM-DD` selalu menaruh tahun di indeks
0–3, tanda `-` di indeks 4 dan 7, bulan di indeks 5–6, dan tanggal di
indeks 8–9.

```python
tgl = "2026-08-17"
print(tgl[:4])
print(tgl[5:7])
print(tgl[8:])
print(tgl[4], tgl[7])
```

```text
2026
08
17
- -
```

Hasil slicing teks adalah **teks** (`"08"`, bukan bilangan 8). Untuk
berhitung, konversi dengan `int()`.

## 4. Metode string

**Metode** adalah perintah yang menempel pada sebuah nilai, ditulis
`nilai.nama_metode()`. W10 memakai empat metode teks:

| Metode | Hasil | Contoh | Hasil contoh |
|---|---|---|---|
| `upper()` | Teks (`str`) baru dengan semua huruf besar | `"Jl. Mawar".upper()` | `"JL. MAWAR"` |
| `strip()` | Teks (`str`) baru tanpa spasi (dan tab/baris baru) di **awal dan akhir** | `"  Mawar  ".strip()` | `"Mawar"` |
| `split(pemisah)` | **List** (`list`, bukan teks) berisi potongan teks yang dipisah oleh `pemisah` | `"a-b-c".split("-")` | `['a', 'b', 'c']` |
| `split()` tanpa argumen | List kata, dipisah oleh spasi (berapa pun banyaknya) | `" a  b ".split()` | `['a', 'b']` |
| `isdigit()` | `True`/`False` (**`bool`**, bukan teks): `True` bila tidak kosong dan semua karakternya dianggap digit oleh Python (untuk karakter ASCII: hanya `0`–`9`; batas lengkapnya di pelajaran 1 §6) | `"2026".isdigit()` | `True` |

Catatan penting tentang `strip()`: hanya membuang spasi di **tepi**. Spasi
di tengah tetap ada: `"  Jl.  Mawar ".strip()` menghasilkan
`"Jl.  Mawar"` (dua spasi di tengah tetap).

### Teks tidak dapat diubah; metode menghasilkan nilai baru

Teks di Python **tidak dapat diubah** (*immutable*): **tidak ada** metode
yang mengubah teks aslinya. Setiap metode menghasilkan **nilai baru**, dan
tipe nilai itu berbeda-beda:

| Metode | Tipe hasil | Teks asli |
|---|---|---|
| `upper()`, `strip()` | teks (`str`) baru | tetap |
| `split()` | list (`list`) berisi teks | tetap |
| `isdigit()` | `bool` (`True`/`False`) | tetap |

Bila hasilnya ingin dipakai, simpan ke variabel.

```python
kota = "  palembang "
kota.strip()
print(len(kota))
kota = kota.strip().upper()
print(kota, len(kota))
```

```text
12
PALEMBANG 9
```

Baris 2 memanggil `strip()` tetapi hasilnya dibuang, sehingga `kota` masih
12 karakter. Baris 4 menyimpan hasilnya kembali ke `kota`.

Baris 4 juga menunjukkan **rangkaian metode**: `kota.strip()` menghasilkan
teks baru, lalu `.upper()` dipanggil pada teks baru itu. Rangkaian dibaca
dari kiri ke kanan. Pola `input().strip()` memakai cara yang sama.

### `split()`: memecah satu baris menjadi beberapa bagian

```python
baris = "Dina; 2009 ;Bekasi"
bagian = baris.split(";")
print(bagian)
print(len(bagian))
print(bagian[1].strip())
```

```text
['Dina', ' 2009 ', 'Bekasi']
3
2009
```

| Yang perlu diingat | Penjelasan |
|---|---|
| Hasil `split` adalah list | Elemennya diambil dengan indeks, `bagian[0]`; list dibahas di pelajaran 4 |
| Pemisah tidak ikut | Tanda `;` hilang dari hasil |
| Spasi di sekitar pemisah tetap ada | `" 2009 "`: strip setiap bagian sebelum dipakai |
| Banyak bagian = banyak pemisah + 1 | 2 tanda `;` → 3 bagian |

## 5. Mencari potongan dengan `in`

`potongan in teks` bernilai `True` bila `potongan` muncul di dalam `teks`.
Pemeriksaan membedakan huruf besar dan kecil.

```python
alamat = "Jl. Melati No. 5, Depok"
print("Depok" in alamat)
print("depok" in alamat)
print("depok" in alamat.upper())
print("DEPOK" in alamat.upper())
```

```text
True
False
False
True
```

Baris ketiga `False` karena `alamat.upper()` berisi `"DEPOK"`, bukan
`"depok"`. Untuk pencarian yang tidak peduli huruf besar/kecil, ubah
**kedua** sisi ke bentuk yang sama.

## 6. Contoh terbimbing

**Soal:** Satu baris masukan berisi kode kelas dan nama wali kelas,
misalnya `  9b;ibu ratna  `. Tampilkan kode kelas dalam huruf besar, huruf
pertama kode (tingkat), dan nama wali dalam huruf besar.

**Penyelesaian:**

1. `strip()` baris dulu agar spasi di tepi hilang.
2. `split(";")` menjadi dua bagian.
3. Kode di bagian 0; tingkat = karakter indeks 0 dari kode.

```python
baris = input().strip()
bagian = baris.split(";")
kode = bagian[0].strip().upper()
wali = bagian[1].strip().upper()
print("kode:", kode)
print("tingkat:", kode[0])
print("wali:", wali)
```

Dengan masukan `  9b;ibu ratna  `:

```text
kode: 9B
tingkat: 9
wali: IBU RATNA
```

## 7. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Karakter pertama adalah `teks[1]`" | Indeks dimulai dari 0: `teks[0]` (W8 `A[1]` = Python `a[0]`) |
| "`teks[2:5]` mengambil indeks 2 sampai 5" | Sampai **sebelum** 5: indeks 2, 3, 4 |
| "`teks[len(teks)]` adalah karakter terakhir" | `IndexError`; terakhir adalah `teks[len(teks) - 1]` atau `teks[-1]` |
| "`kota.strip()` mengubah `kota`" | Menghasilkan teks baru; simpan dengan `kota = kota.strip()` |
| "Semua metode teks menghasilkan teks" | `split()` menghasilkan list; `isdigit()` menghasilkan `bool` |
| "`teks[a:b]` selalu berisi `b - a` karakter" | Hanya bila `0 <= a <= b <= len(teks)`; `"abc"[0:10]` berisi 3 karakter |
| "`strip()` membuang semua spasi" | Hanya di awal dan akhir |
| "`split(";")` membuang spasi di sekitar `;`" | Spasi tetap; strip setiap bagian |
| "Hasil slicing `tgl[5:7]` adalah bilangan" | Hasilnya teks `"08"`; pakai `int()` untuk berhitung |
| "`"abc" in "ABCD"` bernilai True" | `in` membedakan huruf besar dan kecil: `False` |

## 8. Latihan terbimbing (`mod-w10.prac-02`, tidak dinilai)

Gunakan `nama = "INDONESIA"` untuk nomor 1–3.

1. Tentukan: (a) `nama[0]` (b) `nama[4]` (c) `nama[-1]` (d) `len(nama)`
   (e) `nama[9]`
2. Tentukan: (a) `nama[0:4]` (b) `nama[3:6]` (c) `nama[:3]` (d) `nama[5:]`
   (e) `nama[-4:]`
3. Tulis padanan Python untuk notasi W8: `A[1]`, `A[4]`, dan `A[n]` pada
   `nama`.
4. Diketahui `s = "  Teh  Botol "`. Tentukan: (a) `len(s)`
   (b) `s.strip()` (c) `len(s.strip())` (d) `s.split()`
   (e) `s.strip().upper()`
5. Diketahui `data = "Rudi,15,Bogor"`. Tulis kode yang mencetak `15` dari
   data itu, lalu kode yang mencetak `BOG`.
6. Tanggal `"2027-01-05"`: tulis slicing untuk tahun, bulan, dan tanggal.

## 9. Cek pemahaman (tidak dinilai)

- Mengapa `teks[a:b]` menghasilkan tepat `b - a` karakter bila
  `0 <= a <= b <= len(teks)`? Berapa karakter `"abc"[1:10]`?
- Program memanggil `nama.upper()` lalu `print(nama)`, tetapi yang tercetak
  masih huruf kecil. Apa penyebabnya, dan bagaimana memperbaikinya?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `"I"` (b) `"N"` (c) `"A"` (d) `9` (e) `IndexError` (indeks
   terbesar 8).
2. (a) `"INDO"` (b) `"ONE"` (c) `"IND"` (d) `"ESIA"` (e) `"ESIA"`.
3. `A[1]` → `nama[0]` (`"I"`); `A[4]` → `nama[3]` (`"O"`); `A[n]` →
   `nama[len(nama) - 1]` atau `nama[-1]` (`"A"`).
4. (a) `13` (b) `"Teh  Botol"` (c) `10` (d) `['Teh', 'Botol']`
   (e) `"TEH  BOTOL"`.
5. Salah satu jawaban:

   ```python
   data = "Rudi,15,Bogor"
   bagian = data.split(",")
   print(bagian[1])
   print(bagian[2][:3].upper())
   ```

6. `tgl[:4]` → `"2027"`, `tgl[5:7]` → `"01"`, `tgl[8:]` → `"05"`.

Cek pemahaman: (1) slicing memotong di garis `a` dan garis `b`; di antara
dua garis itu ada `b - a` karakter. `"abc"[1:10]` → `"bc"` (2 karakter):
garis 10 tidak ada, sehingga potongan berhenti di akhir teks. (2) `upper()`
menghasilkan teks baru
dan tidak mengubah `nama`. Perbaikan: `nama = nama.upper()` sebelum
`print`.

## Ringkasan

- `+` menggabung, `*` mengulang, `len()` menghitung semua karakter.
- Indeks mulai **0** (W8 `A[1]` = Python `a[0]`); indeks negatif dari
  belakang; di luar jangkauan → `IndexError`.
- Slicing `[a:b]` mengambil indeks `a` sampai sebelum `b`; `[:b]`, `[a:]`,
  `[-n:]`; tidak pernah IndexError. Tepat `b - a` karakter hanya bila
  `0 <= a <= b <= len(teks)`; selebihnya berhenti di akhir teks atau kosong.
- `upper()`/`strip()` → teks baru; `split()` → list; `isdigit()` → `bool`.
  Teks tidak dapat diubah: tidak ada metode yang mengubah teks aslinya.
- `in` memeriksa potongan teks dan membedakan huruf besar/kecil.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Teks (string) | string (`str`) | Urutan karakter di antara tanda kutip |
| Indeks | index | Nomor posisi karakter atau elemen, dimulai dari 0 |
| Pemotongan (slicing) | slicing | Mengambil potongan `[a:b]`, dari indeks `a` sampai sebelum `b` |
| Metode | method | Perintah yang menempel pada nilai, ditulis `nilai.metode()` |
| Tidak dapat diubah | immutable | Sifat teks: isinya tidak dapat diubah; metode menghasilkan nilai baru (teks, list, atau `bool`), bukan mengubah yang lama |
| Panjang | length | Jumlah karakter, dihitung `len()` |
| Daftar (list) | list | Kumpulan nilai berurutan; hasil `split()` (pelajaran 4) |
| Galat (error) | error | Di sini `IndexError`: indeks di luar jangkauan |
