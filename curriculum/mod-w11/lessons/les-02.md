---
lesson_id: mod-w11.les-02
practice_id: mod-w11.prac-02
module_id: mod-w11
content_version: "1.1"   # TPL-17 minor: pengaman sebelum int() juga membatasi panjang teks (W11-F05)
title: "Logika and, or, not: dari Tabel Kebenaran W6 ke Python"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w11-logic-01]
prerequisites: [mod-w10]
bridges: [KA-07]            # KA-07.2: operator W6 AND/OR/NOT dan tabel kebenaran → and/or/not; prioritas not > and > or
accessibility:
  diagrams:
    - id: dg-w11-03
      alt: "Tabel kebenaran W6 di kiri dan tabel kebenaran Python di kanan."
      long_description: >
        Dua tabel berdampingan. Tabel kiri berjudul W6, memakai 1 dan 0 dengan
        kolom X, Y, X AND Y, X OR Y. Tabel kanan berjudul Python, memakai True
        dan False dengan kolom p, q, p and q, p or q. Isi kedua tabel sama
        baris demi baris; panah di antara keduanya bertuliskan 1 menjadi True,
        0 menjadi False, AND menjadi and, OR menjadi or, NOT menjadi not.
    - id: dg-w11-04
      alt: "Tangga prioritas operator dari yang paling kuat mengikat."
      long_description: >
        Lima anak tangga dari atas ke bawah. Paling atas: kurung. Kedua:
        perbandingan dan in. Ketiga: not. Keempat: and. Paling bawah: or.
        Tulisan di samping: anak tangga yang lebih tinggi dikelompokkan lebih
        dulu, sama seperti NOT, AND, OR di W6.
  tables_with_core_data: ["Tabel jembatan W6 ke Python", "Tabel kebenaran and/or", "Tabel kebenaran not", "Tabel prioritas operator", "Tabel hubung-singkat", "Tabel De Morgan", "Tabel miskonsepsi"]
  english_terms: [logical operator, truth table, precedence, short-circuit evaluation, chained comparison, De Morgan's laws, operand]
---

# Pelajaran 2 — Logika `and`, `or`, `not`: dari Tabel Kebenaran W6 ke Python

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Memetakan operator W6 `AND`, `OR`, `NOT` dan tabel kebenarannya ke
   `and`, `or`, `not` di Python.
2. Menggabungkan beberapa perbandingan menjadi satu kondisi.
3. Menentukan pengelompokan ekspresi menurut prioritas: perbandingan →
   `not` → `and` → `or`.
4. Menjelaskan **evaluasi hubung-singkat** dan memakainya sebagai
   pengaman.
5. Menegasikan kondisi gabungan dengan benar (hukum De Morgan) dan memakai
   perbandingan berantai.

## Mengapa ini penting?

Aturan di dunia nyata jarang hanya satu syarat: "boleh ikut bila umurnya 13
sampai 17 **dan** sudah mendaftar", "gratis ongkir bila belanja di atas
100.000 **atau** pelanggan tetap". Di W6 kamu sudah menghitung aturan
seperti itu dengan tabel kebenaran. Sekarang aturan yang sama ditulis dalam
Python, dan Python menghitungnya setiap kali program dijalankan.

## 1. Dari W6 ke Python

*Deskripsi diagram dg-w11-03:* tabel kebenaran W6 (1/0) dan Python
(`True`/`False`) berdampingan dengan isi yang sama.

| W6 | Python | Catatan |
|---|---|---|
| 1, BENAR | `True` | Huruf T besar |
| 0, SALAH | `False` | Huruf F besar |
| `X AND Y` | `x and y` | Huruf kecil semua |
| `X OR Y` | `x or y` | Huruf kecil semua |
| `NOT X` | `not x` | Satu operand |

Tabel kebenarannya sama dengan W6:

| `p` | `q` | `p and q` | `p or q` |
|---|---|---|---|
| `False` | `False` | `False` | `False` |
| `False` | `True` | `False` | `True` |
| `True` | `False` | `False` | `True` |
| `True` | `True` | `True` | `True` |

| `p` | `not p` |
|---|---|
| `False` | `True` |
| `True` | `False` |

- `and`: `True` hanya bila **kedua** operand `True`.
- `or`: `True` bila **sedikitnya satu** operand `True` (termasuk bila
  keduanya `True`).
- `not`: membalik nilai.

*Definisi tepat:* bila kedua operand bertipe `bool`, hasil `and` dan `or`
juga `bool` seperti tabel di atas. Python sebenarnya mengembalikan **salah
satu operand** (bagian 5 memperlihatkan akibatnya), jadi di kursus ini
`and`/`or` selalu dipakai pada nilai `bool`, misalnya hasil perbandingan.
`not` selalu menghasilkan `bool`.

## 2. Menggabungkan perbandingan

```python
umur = 15
terdaftar = True
print(umur >= 13 and umur <= 17)
print(umur >= 13 and umur <= 17 and terdaftar)
hari = "Minggu"
print(hari == "Sabtu" or hari == "Minggu")
print(not terdaftar)
```

```text
True
True
True
False
```

Setiap sisi `and`/`or` adalah perbandingan **lengkap**. Kesalahan yang
sering terjadi adalah menulis `hari == "Sabtu" or "Minggu"`. Ekspresi itu
**tidak** berarti "hari Sabtu atau Minggu":

```python
hari = "Senin"
print(hari == "Sabtu" or "Minggu")
```

```text
Minggu
```

`hari == "Sabtu"` bernilai `False`, lalu `or` mengembalikan operand
kanannya, yaitu teks `"Minggu"`. Teks tidak kosong dianggap benar oleh `if`
(aturan `bool()`, W10), sehingga kondisi seperti ini **selalu** lolos.
Tulis perbandingan lengkap di kedua sisi.

## 3. Prioritas operator

*Deskripsi diagram dg-w11-04:* tangga prioritas: kurung → perbandingan
dan `in` → `not` → `and` → `or`.

| Tingkat (paling kuat di atas) | Operator |
|---|---|
| 1 | Kurung `( )` |
| 2 | Perbandingan `==` `!=` `<` `<=` `>` `>=`, serta `in`, `not in` |
| 3 | `not` |
| 4 | `and` |
| 5 | `or` |

Urutan `not` → `and` → `or` **sama dengan W6**. Yang baru: perbandingan
berada di atas `not`. Jadi `not a == b` dibaca `not (a == b)`, bukan
`(not a) == b`.

Prioritas menentukan **pengelompokan**, yaitu di mana kurung yang tidak
ditulis "berada":

| Ditulis | Dibaca Python |
|---|---|
| `p or q and r` | `p or (q and r)` |
| `not p and q` | `(not p) and q` |
| `not n < 4 or m == 0` | `(not (n < 4)) or (m == 0)` |
| `a < 3 or b > 7 and not c` | `(a < 3) or ((b > 7) and (not c))` |

```python
p = True
q = False
r = False
print(p or q and r)
print((p or q) and r)
```

```text
True
False
```

Kurung mengubah hasil. Bila maksudmu `(p or q) and r`, **tulis kurungnya**.
Menulis kurung yang tidak wajib pun boleh, dan sering membuat maksudmu
lebih jelas bagi pembaca.

## 4. Perbandingan berantai

Python membolehkan `0 <= n <= 100`. Artinya sama dengan
`0 <= n and n <= 100`: `n` berada di antara 0 dan 100, termasuk kedua
batas.

```python
n = 105
print(0 <= n <= 100)
print(0 <= n and n <= 100)
```

```text
False
False
```

Bentuk berantai dan bentuk `and` sama-sama benar; pilih yang paling mudah
kamu baca. Hati-hati: `0 <= n >= 100` juga sah, tetapi artinya
`0 <= n and n >= 100` (bukan rentang).

## 5. Evaluasi hubung-singkat

Python menghitung operand `and` dan `or` **dari kiri**, dan berhenti begitu
hasilnya sudah pasti:

| Ekspresi | Bila operand kiri… | Operand kanan |
|---|---|---|
| `kiri and kanan` | `False` | **Tidak dihitung**; hasilnya `False` |
| `kiri and kanan` | `True` | Dihitung; hasilnya ditentukan operand kanan |
| `kiri or kanan` | `True` | **Tidak dihitung**; hasilnya `True` |
| `kiri or kanan` | `False` | Dihitung; hasilnya ditentukan operand kanan |

Ini disebut **evaluasi hubung-singkat** (*short-circuit evaluation*).
Gunanya besar: operand kiri dapat menjadi **pengaman** bagi operand kanan
yang bisa error.

```python
jumlah = "tiga"
print(jumlah.isdigit() and int(jumlah) <= 50)
pesan = ""
print(pesan != "" and pesan[0] == "#")
```

```text
False
False
```

`jumlah.isdigit()` bernilai `False`, jadi `int("tiga")` tidak pernah
dijalankan. `pesan != ""` bernilai `False`, jadi `pesan[0]` (yang akan
menimbulkan `IndexError` untuk teks kosong) tidak pernah dibaca. Untuk
masukan dari pengguna, pengaman sebelum `int()` juga membatasi panjang
teks dengan `len()`, karena teks berisi ribuan digit tetap membuat
`int()` gagal (pelajaran 4). Bila urutannya ditukar, pengamannya hilang:

```python
# SENGAJA-SALAH
jumlah = "tiga"
print(int(jumlah) <= 50 and jumlah.isdigit())
```

Program ini berhenti dengan `ValueError` di **baris 3**, karena
`int("tiga")` berada di kiri dan dihitung lebih dulu.

*Prioritas dan urutan perhitungan adalah dua hal yang berbeda.* Prioritas
menentukan pengelompokan (bagian 3). Urutan perhitungannya tetap dari kiri,
dan operand kanan `and`/`or` mungkin tidak dihitung sama sekali.

## 6. Menegasikan kondisi gabungan: hukum De Morgan

Kadang kamu perlu kebalikan sebuah aturan. Aturan "boleh masuk bila tidak
hujan **dan** tidak macet" adalah kebalikan dari "hujan **atau** macet".

| Kondisi | Negasinya (setara) |
|---|---|
| `not (p or q)` | `not p and not q` |
| `not (p and q)` | `not p or not q` |
| `not (n >= 10 and n <= 20)` | `n < 10 or n > 20` |
| `not (x in d)` | `x not in d` |

Negasi `or` menjadi `and`, dan negasi `and` menjadi `or`. Negasi `>=`
adalah `<`, dan negasi `<=` adalah `>`. Kesetaraan ini dapat dibuktikan
dengan tabel kebenaran, sama seperti di W6:

| `p` | `q` | `not (p or q)` | `not p and not q` |
|---|---|---|---|
| `False` | `False` | `True` | `True` |
| `False` | `True` | `False` | `False` |
| `True` | `False` | `False` | `False` |
| `True` | `True` | `False` | `False` |

Untuk keanggotaan, tulis `x not in d`. Bentuk `not x in d` juga dibaca
`not (x in d)` karena `in` dikelompokkan sebelum `not`, tetapi `not in`
lebih mudah dibaca.

## 7. Contoh terbimbing

**Soal:** Peserta lomba harus berumur 13 sampai 17 tahun, **dan** sudah
mendaftar **atau** membawa surat sekolah. Program membaca umur (bilangan
bulat), status daftar (`ya`/`tidak`), dan status surat (`ya`/`tidak`), lalu
mencetak `boleh ikut: True` atau `boleh ikut: False`.

**Penyelesaian:**

1. Ubah status menjadi `bool` dengan perbandingan: `daftar == "ya"`.
2. Syarat umur: `13 <= umur <= 17`.
3. "Mendaftar atau membawa surat" harus dikelompokkan dulu, karena `and`
   lebih kuat daripada `or`. **Kurung wajib di sini.**

```python
umur = int(input())
daftar = input().strip() == "ya"
surat = input().strip() == "ya"
boleh = 13 <= umur <= 17 and (daftar or surat)
print("boleh ikut:", boleh)
```

Dengan masukan `18`, `ya`, `ya`:

```text
boleh ikut: False
```

Tanpa kurung, `13 <= umur <= 17 and daftar or surat` dibaca
`(13 <= umur <= 17 and daftar) or surat`. Peserta berumur 18 yang membawa
surat akan diloloskan, padahal syarat umurnya tidak terpenuhi.

## 8. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`AND`/`OR`/`NOT` ditulis huruf besar seperti di W6" | Di Python: `and`, `or`, `not` (huruf kecil) |
| "`x == 1 or 2` berarti x bernilai 1 atau 2" | Tulis `x == 1 or x == 2`; operand kanan `2` selalu dianggap benar |
| "Python menghitung dari kiri ke kanan tanpa prioritas" | Pengelompokan mengikuti perbandingan → `not` → `and` → `or` |
| "`not a == b` berarti `(not a) == b`" | Perbandingan dikelompokkan lebih dulu: `not (a == b)` |
| "Kedua sisi `and` selalu dihitung" | Bila sisi kiri `False`, sisi kanan tidak dihitung |
| "Urutan operand `and` tidak penting" | Penting bila operand kanan bisa error: pengaman ditulis di kiri |
| "Negasi `p and q` adalah `not p and not q`" | `not p or not q` (De Morgan) |

## 9. Latihan terbimbing (`mod-w11.prac-02`, tidak dinilai)

1. Tentukan hasilnya: (a) `True and not False` (b) `False or not True`
   (c) `not (True and False)` (d) `not True or True`
2. Tulis kurung yang ditambahkan Python: (a) `a or b and c`
   (b) `not x < 3 and y` (c) `p and q or not r`
3. Dengan `n = 0`, tentukan hasilnya atau jenis errornya:
   (a) `n != 0 and 10 / n > 2` (b) `10 / n > 2 and n != 0`
   (c) `n == 0 or 10 / n > 2`
4. Tulis negasi dari `nilai >= 60 and nilai <= 100` tanpa `not`.
5. Ubah `75 <= n and n < 85` menjadi perbandingan berantai.

## 10. Cek pemahaman (tidak dinilai)

- Mengapa `teks != "" and teks[0] == "A"` aman untuk teks kosong, tetapi
  `teks[0] == "A" and teks != ""` tidak?
- Di contoh terbimbing, apa yang terjadi bila kurung di `(daftar or surat)`
  dihapus? Berikan satu masukan yang hasilnya berubah.

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `True` (b) `False` (c) `True` (d) `True` (`(not True) or True`).
2. (a) `a or (b and c)` (b) `(not (x < 3)) and y` (c) `(p and q) or (not r)`.
3. (a) `False` (sisi kanan tidak dihitung) (b) `ZeroDivisionError`
   (c) `True` (sisi kanan tidak dihitung).
4. `nilai < 60 or nilai > 100`.
5. `75 <= n < 85`.

Cek pemahaman: (1) `and` menghitung dari kiri; untuk teks kosong,
`teks != ""` sudah `False`, sehingga `teks[0]` tidak dibaca. Bila
urutannya ditukar, `teks[0]` dibaca lebih dulu dan teks kosong menimbulkan
`IndexError`. (2) Masukan `18`, `tidak`, `ya` menghasilkan `True` tanpa
kurung (`(13 <= 18 <= 17 and False) or True`), padahal umur 18 tidak
memenuhi syarat.

## Ringkasan

- W6 1/0, `AND`/`OR`/`NOT` → Python `True`/`False`, `and`/`or`/`not`;
  tabel kebenarannya sama. Pakai `and`/`or` pada nilai `bool`.
- Prioritas: kurung → perbandingan dan `in` → `not` → `and` → `or`.
  Tulis kurung bila ragu.
- `a <= n <= b` sama dengan `a <= n and n <= b`.
- Hubung-singkat: `and` berhenti bila kiri `False`; `or` berhenti bila kiri
  `True`. Tulis pengaman di sisi kiri.
- De Morgan: `not (p or q)` = `not p and not q`; `not (p and q)` =
  `not p or not q`; `not (x in d)` = `x not in d`.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Operator logika | logical operator | `and`, `or`, `not` |
| Nilai Boolean | Boolean value (`bool`) | `True` atau `False` |
| Tabel kebenaran | truth table | Daftar hasil untuk setiap kombinasi nilai Boolean (W6) |
| Prioritas | precedence | Urutan pengelompokan operator bila tanpa kurung |
| Evaluasi hubung-singkat | short-circuit evaluation | `and`/`or` berhenti menghitung begitu hasilnya pasti |
| Perbandingan berantai | chained comparison | `a <= n <= b`, sama dengan `a <= n and n <= b` |
| Hukum De Morgan | De Morgan's laws | `not (p or q)` = `not p and not q`; `not (p and q)` = `not p or not q` |
| Kondisi | condition | Ekspresi yang bernilai benar atau salah, dipakai untuk memilih langkah |
| Operand | operand | Nilai di sisi operator |
