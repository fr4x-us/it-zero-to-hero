---
module_id: mod-w11
content_version: "1.1"   # TPL-17 minor: R-VALIDATE memuat batas panjang dengan len() sebelum int() (W11-F05)
template: TPL-14
purpose: "Penjelasan ulang dan latihan tambahan per kompetensi untuk persiapan remedial (tidak dinilai)"
---

# Materi Remedial W11

Gunakan bagian yang sesuai dengan kompetensi yang belum dikuasai (umpan
balik ujian menampilkan rincian per kompetensi, FB-A). Latihan di sini tidak
dinilai dan tidak memberi XP. Attempt remedial memakai **varian setara**
yang dipilih menurut VA-1–VA-6: varian dengan pemakaian paling sedikit,
bila seri bukan varian attempt sebelumnya, bila masih seri indeks terkecil
(VA-2; pemakaian ulang VA-3); remedial tidak dibatasi jumlahnya. Contoh di
sini berbeda dari soal bernilai.

Setiap bagian berisi: **ingat kembali**, **kesalahan yang paling sering**,
**latihan tambahan** dengan jawaban, dan **cara memeriksa diri**. Semua
masukan di latihan berupa karakter ASCII.

## R-COMPARE — Perbandingan (LO1)

**Ingat kembali:**

- `==` `!=` `<` `<=` `>` `>=` menghasilkan `True` atau `False`. `<=` dan
  `>=` mencakup nilai yang sama; `<` dan `>` tidak.
- `=` menyimpan nilai; `==` membandingkan.
- `int` dan `float` dibandingkan menurut nilai (`6 == 6.0` bernilai
  `True`); hindari `==` pada hasil hitung `float`.
- Teks: `==` persis (huruf besar/kecil, spasi). Urutan teks per karakter
  menurut kode (ASCII: spasi < digit < huruf besar < huruf kecil). Teks
  angka tidak dibandingkan sebagai bilangan.
- Bilangan `==` teks → `False`; urutan bilangan dengan teks (`<` dan
  lainnya) → `TypeError`.

**Kesalahan yang paling sering:** `>` di tempat `>=` pada batas;
membandingkan `input()` dengan bilangan; mengira `"Apel" > "apel"`.

**Latihan tambahan:** tentukan hasilnya atau jenis errornya:
(a) `30 >= 30` (b) `30 > 30` (c) `"30" == 30` (d) `"30" < 4`
(e) `"Durian" < "duku"` (f) `"8" > "12"` (g) `1.0 != 1`

*Jawaban:* (a) `True` (b) `False` (c) `False` (d) `TypeError` (e) `True`
(`"D"` 68 < `"d"` 100) (f) `True` (`"8"` 56 > `"1"` 49) (g) `False`.

**Cara memeriksa diri:** untuk setiap batas, tulis tiga nilai uji: satu di
bawah, tepat di batas, satu di atas. Tentukan hasilnya dengan tangan, lalu
jalankan `print(...)`.

## R-LOGIC — `and`, `or`, `not` (LO2)

**Ingat kembali:**

- Tabel W6: `and` True hanya bila keduanya True; `or` True bila sedikitnya
  satu True; `not` membalik.
- Prioritas pengelompokan: kurung → perbandingan dan `in` → `not` → `and`
  → `or`. `not a == b` = `not (a == b)`.
- Hubung-singkat: `and` tidak menghitung operand kanan bila kiri `False`;
  `or` tidak menghitung operand kanan bila kiri `True`.
- De Morgan: `not (p or q)` = `not p and not q`; `not (p and q)` =
  `not p or not q`.
- Tulis perbandingan lengkap di kedua sisi: `x == 1 or x == 2`, bukan
  `x == 1 or 2`.

**Kesalahan yang paling sering:** menghitung `p or q and r` dari kiri;
meletakkan pemeriksaan yang bisa error di kiri `and`; menegasikan `and`
tanpa mengubahnya menjadi `or`.

**Latihan tambahan:**

1. Dengan `a = True`, `b = False`, `c = True`, tentukan:
   (a) `a and b or c` (b) `a and (b or c)` (c) `not a or b`
   (d) `not (a or b)`
2. Tulis kurung yang ditambahkan Python pada `not h > 5 and k == 0 or m`.
3. Tulis negasi `suhu >= 20 and suhu <= 30` tanpa `not`.
4. `kata = ""`. Mana yang tanpa error: (a) `kata != "" and kata[0] == "x"`
   (b) `kata[0] == "x" and kata != ""`?

*Jawaban:* (1) (a) `True` (b) `True` (c) `False` (d) `False`.
(2) `((not (h > 5)) and (k == 0)) or m`. (3) `suhu < 20 or suhu > 30`.
(4) Hanya (a); (b) `IndexError`.

**Cara memeriksa diri:** tambahkan kurung lengkap sebelum menghitung, lalu
buat tabel kebenaran kecil seperti di W6 untuk membuktikan kesetaraan.

## R-IF — `if` dan `if`–`else` (LO3)

**Ingat kembali:**

- `if kondisi:` diakhiri titik dua; blok = semua baris yang menjorok sama
  (4 spasi) di bawahnya; blok dijalankan seluruhnya atau dilewati
  seluruhnya.
- Baris yang kembali sejajar dengan `if` berada di luar blok dan selalu
  dijalankan.
- `if`–`else` menjalankan tepat satu cabang; `else:` sejajar dengan `if`.
- `=` di kondisi atau titik dua hilang → `SyntaxError`; indentasi salah →
  `IndentationError` (jenis `SyntaxError`). Keduanya terjadi sebelum ada
  baris yang dijalankan.

**Kesalahan yang paling sering:** mengira hanya baris pertama yang
termasuk blok; menulis `if x = 3:`; lupa titik dua.

**Latihan tambahan:** program berikut dijalankan dengan masukan `9`.

```python
botol = int(input())
if botol >= 10:
    print("kardus penuh")
    print("kirim ke gudang")
else:
    print("tambah botol")
print("hitung selesai")
```

Tulis outputnya, lalu tulis outputnya untuk masukan `10`.

*Jawaban:* masukan `9`: `tambah botol` lalu `hitung selesai`. Masukan
`10`: `kardus penuh`, `kirim ke gudang`, `hitung selesai`.

**Cara memeriksa diri:** tandai setiap baris dengan nomor blok (luar atau
dalam `if`/`else`), lalu coret blok yang tidak dijalankan.

## R-ELIF — `if`–`elif`–`else` (LO4)

**Ingat kembali:**

- Kondisi diperiksa dari atas; **cabang pertama** yang True dijalankan,
  sisanya tidak diperiksa; `else` hanya bila semua False.
- Untuk rentang dengan `>=`, mulai dari ambang **terbesar**; dengan `<=`,
  mulai dari ambang **terkecil**.
- `elif` berbeda dari beberapa `if` terpisah: `if` terpisah selalu
  diperiksa semuanya.

**Kesalahan yang paling sering:** urutan ambang terbalik; mengira Python
memilih kondisi yang "paling cocok"; `>` di tempat `>=`.

**Latihan tambahan:** aturan diskon belanja: total 300000 atau lebih →
diskon 20%; 150000 sampai 299999 → 10%; di bawah 150000 → 0%.

1. Tulis rantai `if`–`elif`–`else` yang mencetak persen diskon.
2. Sebutkan nilai uji di setiap batas.
3. Apa yang salah bila urutan dua cabang pertama ditukar, yaitu
   `if total >= 150000:` (diskon 10%) ditulis sebelum
   `elif total >= 300000:` (diskon 20%)?

*Jawaban:* (1) Salah satu jawaban:

```python
total = int(input())
if total >= 300000:
    print("diskon 20%")
elif total >= 150000:
    print("diskon 10%")
else:
    print("diskon 0%")
```

(2) 149999, 150000, 299999, 300000. (3) Total 350000 sudah memenuhi
`total >= 150000` (kondisi pertama), jadi mendapat 10%, dan cabang 20%
tidak pernah tercapai untuk total berapa pun.

**Cara memeriksa diri:** untuk setiap nilai uji, tulis kondisi mana yang
diperiksa dan berhenti di mana.

## R-NESTED — Kondisi bersarang dan `if k in d` (LO5)

**Ingat kembali:**

- Kondisi dalam hanya diperiksa bila kondisi luar True.
- `else` berpasangan dengan `if` yang **indentasinya sama**.
- Bersarang tanpa `else` setara dengan `and`.
- `if k in d:` lalu `d[k] = d[k] + x`, selain itu `d[k] = x`: tambah nilai
  lama atau beri nilai awal tanpa `KeyError`.

**Kesalahan yang paling sering:** memasangkan `else` dengan `if` terdekat;
menulis `d[k] = d[k] + x` untuk kunci baru.

**Latihan tambahan:**

```python
suara = {"Ani": 4, "Budi": 2}
calon = input().strip()
if calon in suara:
    suara[calon] = suara[calon] + 1
else:
    suara[calon] = 1
print(suara)
```

Tulis outputnya untuk masukan (a) `Budi` (b) `Citra` (c) ` Ani `.

*Jawaban:* (a) `{'Ani': 4, 'Budi': 3}` (b) `{'Ani': 4, 'Budi': 2, 'Citra': 1}`
(c) `{'Ani': 5, 'Budi': 2}`.

**Cara memeriksa diri:** tulis isi dict sebelum dan sesudah. Kunci lama
tetap di posisinya; kunci baru ditambah di akhir.

## R-VALIDATE — Validasi otomatis sebelum konversi (LO6)

**Ingat kembali:**

- W10 hanya menampilkan hasil `isdigit()` (pemeriksaan manual). W11
  memakai `if`, sehingga program sendiri yang menolak data dan `int()`
  tidak dijalankan untuk teks yang bukan angka.
- Pola untuk masukan **ASCII**: `strip()` → `if teks.isdigit():` → batas
  panjang dengan `len()` → `int()` → periksa rentang. `isdigit()` True
  belum menjamin `int()` berhasil: di luar ASCII (`"²".isdigit()` True,
  `int("²")` ValueError) dan untuk teks digit yang sangat panjang (CPython
  menolak lebih dari 4300 digit, nol di depan ikut dihitung). Batas
  panjang diambil dari data, misalnya jam belajar sehari paling banyak 2
  digit.
- `isdigit()` menolak tanda `-`, titik desimal, spasi, dan teks kosong.
- Gabungan dengan `and`: pengaman di **kiri** (`len(b) == 2` sebelum
  `b[1]`; `isdigit()` dan batas panjang sebelum `int()`).

**Kesalahan yang paling sering:** `int()` dipanggil sebelum pemeriksaan;
urutan operand `and` ditukar; memakai `or` (operand kanan tetap dihitung
bila kiri `False`); lupa `strip()`; lupa batas panjang sehingga teks
berisi ribuan digit membuat `int()` berhenti dengan `ValueError`.

**Latihan tambahan:**

```python
baris = input()
b = baris.split(";")
if len(b) == 2 and b[1].strip().isdigit() and len(b[1].strip()) <= 2 and int(b[1]) <= 24:
    print("jam belajar:", int(b[1]))
else:
    print("ditolak")
```

Tulis outputnya untuk: (a) `Senin;3` (b) `Senin` (c) `Senin;-2`
(d) `Senin;30` (e) `Senin; 5 ` (f) `Senin;003`.

*Jawaban:* (a) `jam belajar: 3` (b) `ditolak` (tanpa `IndexError`)
(c) `ditolak` (d) `ditolak` (e) `jam belajar: 5` (f) `ditolak` (3
karakter; `int()` tidak dijalankan). Teks berisi ribuan digit juga
`ditolak` tanpa error.

**Cara memeriksa diri:** untuk setiap masukan, tulis pemeriksaan mana yang
pertama `False`; pemeriksaan di kanannya tidak dihitung.
