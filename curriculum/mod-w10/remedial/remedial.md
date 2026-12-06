---
module_id: mod-w10
content_version: "1.2"   # TPL-17 minor: 1.1 batas domain digit ASCII (W10-F01); 1.2 aturan bool() lengkap, syarat b − a slicing, tipe hasil metode, domain latihan R-CONVERT 3 (W10-F02–F04, F01 lanjutan)
template: TPL-14
purpose: "Penjelasan ulang dan latihan tambahan per kompetensi untuk persiapan remedial (tidak dinilai)"
---

# Materi Remedial W10

Gunakan bagian yang sesuai dengan kompetensi yang belum dikuasai (umpan
balik ujian menampilkan rincian per kompetensi, FB-A). Latihan di sini tidak
dinilai dan tidak memberi XP. Attempt remedial memakai **varian setara**
yang dipilih menurut VA-1–VA-6: varian dengan pemakaian paling sedikit,
bila seri bukan varian attempt sebelumnya, bila masih seri indeks terkecil
(VA-2; pemakaian ulang VA-3); remedial tidak dibatasi jumlahnya. Contoh di
sini berbeda dari soal bernilai.

Setiap bagian berisi: **ingat kembali**, **kesalahan yang paling sering**,
**latihan tambahan** dengan jawaban, dan **cara memeriksa diri**.

## R-TYPE — Tipe data dan type() (LO1)

**Ingat kembali:**

| Bentuk penulisan | Tipe |
|---|---|
| Angka tanpa titik (`17`, `-2`) | `int` |
| Angka dengan titik (`17.0`, `0.25`) | `float` |
| Di antara tanda kutip (`"17"`, `""`) | `str` |
| `True`, `False` (tanpa kutip, huruf awal besar) | `bool` |

Hasil operasi: `/` selalu `float`; `int` dengan `float` → `float`;
`str + str` menggabung; `str + int` → `TypeError`.

**Kesalahan yang paling sering:** menganggap `"17"` bilangan; menulis
`true` huruf kecil; mengira `9 / 3` bertipe `int`.

**Latihan tambahan:** tentukan tipe: (a) `"3.5"` (b) `3.5` (c) `True`
(d) `12 // 4` (e) `12 / 4` (f) `"a" in "kata"` (g) `str(False)`

*Jawaban:* (a) `str` (b) `float` (c) `bool` (d) `int` (e) `float`
(f) `bool` (g) `str`.

**Cara memeriksa diri:** jalankan `print(type(...))` untuk setiap nilai dan
bandingkan dengan dugaanmu sebelum menjalankan.

## R-CONVERT — Konversi dan pemeriksaan sebelum konversi (LO2)

**Ingat kembali:**

- `int(teks)` untuk teks bilangan bulat yang ditulis dengan digit (boleh
  tanda `-` atau `+` di depan dan spasi di tepi);
  `float(teks)` memakai titik; `str()` selalu berhasil.
- `bool()` bernilai `False` hanya untuk nilai **nol atau kosong**: `False`,
  `0`, `0.0`, teks kosong `""`, list kosong `[]`, dict kosong `{}` (juga
  `keys()`/`values()` dari dict kosong). Semua nilai lain di subset W10
  bernilai `True`, termasuk `bool("False")`, `bool([0])`, dan
  `bool({"a": 0})`: isinya tidak dibaca, hanya kosong atau tidaknya.
- Teks yang bukan bilangan sah → `ValueError` (dibaca, tidak ditangani).
- Urutan aman untuk masukan ASCII (karakter keyboard biasa):
  `strip()` → `isdigit()` → `int()`. Untuk karakter ASCII, digit hanya
  `0`–`9`, sehingga `isdigit()` bernilai `True` menjamin `int()` berhasil.
- Di luar ASCII jaminan itu tidak berlaku: `"²".isdigit()` bernilai `True`,
  tetapi `int("²")` → `ValueError`. Semua masukan kursus dibatasi ASCII.
- W10 hanya **menampilkan** hasil `isdigit()` (pemeriksaan manual); program
  belum dapat memilih langkah sendiri. Validasi otomatis memakai `if` (W11).

**Kesalahan yang paling sering:** memanggil `isdigit()` sebelum `strip()`;
mengira `isdigit()` mengubah teks menjadi bilangan; `int("12.0")`;
mengira mencetak hasil `isdigit()` mencegah `ValueError` pada baris `int()`
berikutnya.

**Latihan tambahan:**

1. Tentukan hasilnya atau `ValueError`: (a) `int(" 30 ")` (b) `int("30.5")`
   (c) `float("30")` (d) `bool(" ")` (e) `bool(0 * 2.5)` (f) `int(float("6.9"))`
2. Tentukan: (a) `" 30".isdigit()` (b) `" 30".strip().isdigit()`
   (c) `"3O".isdigit()` (huruf O) (d) `"-30".isdigit()`
3. Masukan berisi jumlah siswa. **Domain:** masukan dijamin bilangan bulat
   tidak negatif yang ditulis dengan digit ASCII `0`–`9`, mungkin dengan
   spasi di awal/akhir. Tulis tiga baris kode yang mencetak hasil
   pemeriksaan angka, lalu jumlah siswa + 1.

*Jawaban:* (1) (a) `30` (b) `ValueError` (c) `30.0` (d) `True` (satu spasi
adalah teks tidak kosong) (e) `False` (`0 * 2.5` = `0.0`) (f) `6`. (2) (a) `False` (b) `True`
(c) `False` (d) `False`. (3) Salah satu jawaban:

```python
jumlah = input().strip()
print("angka:", jumlah.isdigit())
print("tambah satu:", int(jumlah) + 1)
```

Baris 2 hanya **menampilkan** hasil `isdigit()` (pemeriksaan manual); baris
itu bukan validasi otomatis dan tidak mencegah apa pun. `int()` di baris 3
aman karena **domain soal** menjamin masukan bilangan bulat dengan digit
0–9, bukan karena hasil pemeriksaan dicetak. Bila masukan di luar domain
(mis. `tiga`), baris 2 mencetak `angka: False` lalu baris 3 tetap
menghasilkan `ValueError`. Memilih langkah berdasarkan hasil pemeriksaan
memakai `if` (W11).

**Cara memeriksa diri:** untuk setiap teks, tulis dulu karakter-karakternya
satu per satu; `isdigit()` bernilai `True` hanya bila setiap karakter digit
(untuk karakter keyboard biasa: `0`–`9`).

## R-STRING — Teks: len, indeks, slicing, metode (LO3)

**Ingat kembali:**

- Indeks mulai **0**; W8 `A[1]` = Python `a[0]`; `a[-1]` terakhir;
  di luar jangkauan → `IndexError`.
- `teks[a:b]` mengambil indeks `a` sampai **sebelum** `b`; `[:b]`, `[a:]`,
  `[-n:]`. Banyaknya karakter tepat `b - a` **hanya bila**
  `0 <= a <= b <= len(teks)`. Bila `b` melewati panjang teks, slicing
  berhenti di akhir teks (`"abc"[0:10]` → `"abc"`, 3 karakter, bukan 10);
  bila `a >= b`, hasilnya teks kosong (`"abc"[2:1]` → `""`). Slicing tidak
  pernah `IndexError`.
- Tipe hasil metode: `upper()` dan `strip()` (tepi saja) → teks (`str`)
  **baru**; `split(pemisah)` → **list** teks; `isdigit()` → **`bool`**.
- Teks tidak dapat diubah (*immutable*): tidak ada metode yang mengubah teks
  aslinya. Hasil metode harus disimpan bila ingin dipakai.

**Kesalahan yang paling sering:** menghitung karakter pertama sebagai
indeks 1; mengambil batas akhir slicing; lupa menyimpan hasil `strip()`;
memakai `b - a` saat `b` melewati panjang teks; mengira `split()` atau
`isdigit()` menghasilkan teks.

**Latihan tambahan:** `kode = "  TKJ-2026-B "`

1. Tentukan `len(kode)` dan `len(kode.strip())`.
2. Setelah `k = kode.strip()`, tentukan `k[0]`, `k[4:8]`, `k[-1]`,
   `k.split("-")`.
3. Tulis padanan Python untuk W8 `A[2]` pada `k`.
4. Tentukan hasil dan tipenya: (a) `k[4:20]` (b) `len(k[4:20])`
   (c) `k.isdigit()` (d) `k[0:3].upper()`

*Jawaban:* (1) `13` dan `10`. (2) `"T"`, `"2026"`, `"B"`,
`['TKJ', '2026', 'B']` (list). (3) `k[1]` (`"K"`). (4) (a) `"2026-B"`
(`str`; berhenti di akhir teks) (b) `6`, bukan 20 − 4 = 16 (`int`)
(c) `False` (`bool`) (d) `"TKJ"` (`str` baru; `k` tetap).

**Cara memeriksa diri:** gambar kotak karakter dan tulis indeks 0, 1, 2, …
di atasnya; untuk slicing, tandai garis potong `a` dan `b`.

## R-FSTRING — f-string dan :.Nf (LO4)

**Ingat kembali:**

- Awalan `f`; isi `{ }` adalah ekspresi yang dihitung lalu disisipkan.
- `{x:.Nf}` menampilkan tepat N angka di belakang titik; nilai `x` tidak
  berubah.
- Pakai tanda kutip berbeda di dalam kurung kurawal:
  `f"{'ya' in teks}"`.

**Kesalahan yang paling sering:** lupa awalan `f`; mengira format mengubah
nilai; menghitung dari hasil yang sudah diformat.

**Latihan tambahan:** `p = 22` dan `l = 7`.

1. Tulis keluaran: (a) `f"{p / l:.3f}"` (b) `f"{p / l:.0f}"`
   (c) `f"{p}x{l}"` (d) `"{p}x{l}"` (tanpa `f`)
2. Tulis satu f-string yang mencetak `luas: 154.00` dari `p` dan `l`.

*Jawaban:* (1) (a) `3.143` (b) `3` (c) `22x7` (d) `{p}x{l}`.
(2) `print(f"luas: {p * l:.2f}")`.

**Cara memeriksa diri:** hitung nilai penuh dulu, lalu bulatkan **hanya**
untuk tampilan; bandingkan dengan keluaran program.

## R-LIST — List dan append (LO5)

**Ingat kembali:**

- List `[a, b, c]`; indeks mulai 0; slicing menghasilkan list baru.
- `append(x)` menambah **satu** elemen di **akhir** dan mengubah list itu
  sendiri.
- `len()` menghitung elemen; `x in daftar` memeriksa elemen utuh.
- `split()` menghasilkan list **teks**.

**Kesalahan yang paling sering:** `daftar = daftar.append(x)`; mengira
`len` menghitung huruf; lupa bahwa elemen hasil `split` adalah teks.

**Latihan tambahan:**

```python
menu = "nasi,soto,sate".split(",")
menu.append("bakso")
print(menu[1:3])
print(len(menu), menu[-1])
print("sot" in menu, "soto" in menu)
```

*Jawaban:* `['soto', 'sate']`, lalu `4 bakso`, lalu `False True`.

**Cara memeriksa diri:** tulis isi list setelah setiap baris, termasuk
indeks setiap elemen.

## R-DICT — Dict, kunci, urutan sisipan (LO6)

**Ingat kembali:**

- `d[k]` membaca nilai; kunci yang tidak ada → `KeyError`.
- `d[k] = v`: kunci ada → nilai diganti, posisi tetap; kunci baru →
  ditambah di akhir.
- `in` pada dict memeriksa **kunci**; `keys()` dan `values()` mengikuti
  urutan sisipan.

**Kesalahan yang paling sering:** mengira kunci yang diubah pindah ke
akhir; `in` dipakai untuk mencari nilai; mengira pemberian nilai ke kunci
baru menimbulkan `KeyError`.

**Latihan tambahan:**

```python
kursi = {"A": 30, "B": 28}
kursi["C"] = 32
kursi["A"] = 25
print(kursi)
print("B" in kursi, 28 in kursi)
print(kursi.values())
```

*Jawaban:* `{'A': 25, 'B': 28, 'C': 32}`, lalu `True False`, lalu
`dict_values([25, 28, 32])`.

**Cara memeriksa diri:** buat tabel dua kolom (kunci | nilai). Kunci baru
menambah baris di bawah; kunci lama hanya mengganti isi kolom nilai.
