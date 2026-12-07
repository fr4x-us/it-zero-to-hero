---
module_id: mod-w12
content_version: "1.2"   # TPL-17 minor: 1.1 syarat berhenti while (W12-F01), prasyarat list tidak kosong (W12-F02); 1.2 keadaan berhenti while/for (N03)
template: TPL-14
purpose: "Penjelasan ulang dan latihan tambahan per kompetensi untuk persiapan remedial (tidak dinilai)"
---

# Materi Remedial W12

Setiap bagian berisi ringkasan, kesalahan yang paling sering, latihan
tambahan beserta jawabannya, dan cara memeriksa diri. Kerjakan bagian yang
sesuai dengan kompetensi yang belum tercapai di laporan hasilmu.

## R-WHILE — Perulangan `while` (LO1)

**Ingat kembali:**

- Kondisi `while` diperiksa **sebelum** setiap putaran. Bila sudah `False`
  sejak awal, badan tidak dijalankan sama sekali.
- Kondisi baru diperiksa lagi setelah seluruh badan selesai, sehingga
  nilai akhir dapat melewati batas.
- Bila kondisi `True` di awal, perulangan berhenti lewat kondisinya hanya
  bila badan mengubah variabel kondisi ke arah yang membuat kondisi
  `False`. Tanpa perubahan itu (dan tanpa `return` di dalam fungsi atau
  error), perulangan tidak pernah berhenti (di aplikasi: `FAIL_TIMEOUT`).
  Bila kondisi `False` sejak awal, badan tidak dijalankan sama sekali.

**Kesalahan yang paling sering:** mengira badan dijalankan minimal sekali;
mengira perulangan berhenti "sebelum melewati batas"; lupa mengubah
variabel kondisi; mengubahnya ke arah yang salah (`+=` padahal kondisinya
`> 0`).

**Latihan tambahan:**

```python
tinggi = 120
tahun = 0
while tinggi < 150:
    tinggi += 8
    tahun += 1
print(tahun, tinggi)
```

(a) Tulis tabel penelusuran dan output. (b) Apa output bila baris
pertama diganti `tinggi = 155`? (c) Ganti `tinggi += 8` menjadi
`tinggi -= 8`. Apa yang terjadi?

*Jawaban:* (a) `tinggi` diperiksa dengan nilai 120, 128, 136, 144 (True),
lalu 152 (False); output `4 152`. (b) `0 155`, karena badan tidak
dijalankan. (c) Perulangan tidak pernah berhenti, karena `tinggi` menjauhi
150 sehingga kondisi selalu `True`.

**Cara memeriksa diri:** buat tabel dengan satu baris untuk **setiap
pemeriksaan kondisi**, termasuk pemeriksaan terakhir yang menghasilkan
`False`.

## R-FOR — Perulangan `for` dan `range` (LO2)

**Ingat kembali:**

- `for x in koleksi:` mengambil setiap elemen list atau setiap karakter
  teks dari kiri ke kanan, lalu berhenti sendiri setelah elemen terakhir
  (kecuali diakhiri lebih awal oleh `return` di dalam fungsi atau error).
- `range(awal, akhir, langkah)` dimulai dari `awal`, dan `akhir` **tidak**
  ikut. `range(n)` = 0 sampai n − 1. `range(len(x))` = semua indeks sah.
- Bila `awal` ≥ `akhir` (langkah positif), `range` kosong dan badan tidak
  dijalankan.

**Kesalahan yang paling sering:** `range(1, n)` padahal maksudnya 1 sampai
n; `range(n)` dikira mulai dari 1; menulis `i += 1` di badan `for` untuk
"memajukan" perulangan.

**Latihan tambahan:** tulis hasilnya.
(a) `range(3, 9, 2)` (b) `range(4)` (c) `range(10, 10)`
(d) banyak putaran `for h in "kursi":`
(e) output program berikut:

```python
jumlah = 0
for k in range(1, 6):
    jumlah += k
print(jumlah)
```

*Jawaban:* (a) 3, 5, 7 (b) 0, 1, 2, 3 (c) tidak ada (badan tidak
dijalankan) (d) 5 (e) `15` (1 + 2 + 3 + 4 + 5).

**Cara memeriksa diri:** tulis nilai **pertama** dan **terakhir** dari
setiap `range` sebelum menjalankan program; di situlah bug kurang/lebih
satu bersembunyi.

## R-AKUM — Akumulasi, `+=`, dan `-=` (LO3)

**Ingat kembali:**

- `x += a` sama dengan `x = x + a`; `x -= a` sama dengan `x = x - a`.
  `x =+ a` berarti `x = +a` (nilai lama hilang).
- Akumulator diberi nilai awal **sekali, sebelum** perulangan, lalu
  diperbarui di setiap putaran.
- Mencari terbesar/terkecil tanpa `max`/`min`: nilai awal = elemen pertama
  (list tidak kosong), atau angka tetap yang aman untuk seluruh domain.

**Kesalahan yang paling sering:** nilai awal di dalam perulangan; nilai
awal 0 untuk data yang bisa negatif; menulis `>=` padahal aturannya
"lebih dari".

**Latihan tambahan:**

```python
jarak = [4, 12, 7, 15]
total = 0
jauh = 0
for j in jarak:
    if j >= 10:
        total += j
        jauh += 1
print(total, jauh)
```

(a) Tulis outputnya. (b) Bila `total = 0` dipindah ke dalam perulangan
(baris pertama badan), apa outputnya? (c) Tulis kode yang mencari nilai
**terpendek** di `jarak` tanpa `min` (`jarak` tidak kosong).

*Jawaban:* (a) `27 2` (12 + 15). (b) `15 2`: `total` dikosongkan setiap
putaran dan hanya putaran terakhir yang tersisa; `jauh` tidak berubah.
(c) `terpendek = jarak[0]`, lalu `for j in jarak:` dengan
`if j < terpendek: terpendek = j`; hasilnya 4.

**Cara memeriksa diri:** tandai baris nilai awal akumulator. Baris itu
harus berada **di atas** `for`, dengan indentasi yang sama dengan `for`.

## R-FUNGSI — `def`, parameter, dan `return` (LO4)

**Ingat kembali:**

- Argumen dihitung, lalu dipasangkan ke parameter menurut **urutan**.
- `return` mengirim nilai kembali dan langsung menghentikan fungsi. Baris
  sesudahnya di badan yang sama tidak dijalankan.
- Fungsi tanpa `return` mengembalikan `None`. `print` tidak sama dengan
  `return`.
- Variabel di dalam fungsi bersifat lokal.

**Kesalahan yang paling sering:** mencetak hasil alih-alih
mengembalikannya; menukar urutan argumen; memakai variabel lokal di luar
fungsi.

**Latihan tambahan:**

```python
def harga_akhir(harga, potongan):
    return harga - potongan

print(harga_akhir(50000, 5000) * 2)
print(harga_akhir(5000, 50000))
```

(a) Tulis outputnya. (b) Bila `return` diganti `print(harga - potongan)`,
apa output baris pertama program?

*Jawaban:* (a) `90000` lalu `-45000` (urutan argumen menentukan
pasangannya). (b) Fungsi mencetak `45000`, lalu `None * 2` menghasilkan
`TypeError`, karena fungsi tanpa `return` mengembalikan `None`.

**Cara memeriksa diri:** untuk setiap pemanggilan, tulis pasangan
parameter = argumen, lalu nilai yang dikembalikan.

## R-KOLEKSI — Fungsi atas list dan dict per kunci (LO5)

**Ingat kembali:**

- Pola utama: akumulator sebelum `for`, perbarui di dalam `for`, `return`
  **sejajar** `for`.
- Menghitung per kunci: `if k in d: d[k] += 1` / `else: d[k] = 1`.
  Tanpa `if k in d`, kunci baru menimbulkan `KeyError` (KA-10.5).
- Urutan kunci dict = urutan kemunculan pertama.
- Teks yang akan diubah dengan `int()` diperiksa dulu: `strip()`,
  `isdigit()`, dan panjang dengan `len()` (W11).
- Test fungsi (KA-03) menilai nilai kembali **dan tipenya**: `"5"` ≠ `5`,
  dan dict dibandingkan beserta urutan kunci.

**Kesalahan yang paling sering:** `return` di dalam perulangan; lupa
`if k in d`; mengembalikan teks padahal diminta bilangan.

**Latihan tambahan:**

```python
def hitung_jenis(data):
    hasil = {}
    for jenis in data:
        if jenis in hasil:
            hasil[jenis] += 1
        else:
            hasil[jenis] = 1
    return hasil

print(hitung_jenis(["motor", "mobil", "motor", "sepeda", "motor"]))
print(hitung_jenis([]))
```

(a) Tulis outputnya. (b) Apa yang terjadi bila `return hasil` ditulis di
dalam `for` (sejajar `if`)?

*Jawaban:* (a) `{'motor': 3, 'mobil': 1, 'sepeda': 1}` lalu `{}`.
(b) Panggilan pertama mengembalikan `{'motor': 1}` (fungsi berhenti di
putaran pertama), dan panggilan kedua mengembalikan `None` (badan `for`
tidak dijalankan, jadi `return` tidak pernah dicapai).

**Cara memeriksa diri:** jalankan fungsimu dengan list kosong dan list
satu elemen. Keduanya sering menunjukkan letak `return` yang salah.

## R-DEBUG — Penelusuran balik, `print`, dan kasus uji (LO6)

**Ingat kembali:**

- Penelusuran balik dibaca dari bawah: jenis error, lalu `line N` terakhir
  (tempat error terjadi, bisa di dalam fungsi).
- Kesalahan logika tidak memberi error; hanya kasus uji dengan hasil yang
  diketahui yang dapat menunjukkannya.
- Kasus uji yang baik: biasa, data kosong, elemen pertama/terakhir, dan
  nilai tepat di batas aturan.
- Setelah memperbaiki, jalankan ulang **semua** kasus uji (test regresi).

**Kesalahan yang paling sering:** menganggap baris `for`/`while` sebagai
tempat error; berhenti setelah satu kasus uji lulus; "memperbaiki" dengan
cara yang menghilangkan error tetapi membuat hasil salah.

**Latihan tambahan:** fungsi berikut seharusnya mengembalikan banyak huruf
vokal (a, i, u, e, o) di `teks`.

```python
def hitung_vokal(teks):
    jumlah = 0
    for i in range(1, len(teks)):
        if teks[i] in "aiueo":
            jumlah += 1
    return jumlah

print(hitung_vokal("ular"))
print(hitung_vokal("kopi"))
```

(a) Tulis outputnya dan hasil yang seharusnya. (b) Kasus uji mana yang
menunjukkan bug? (c) Perbaiki fungsinya.

*Jawaban:* (a) `1` (seharusnya 2) dan `2` (benar). (b) `"ular"`, karena
huruf pertamanya vokal dan dilewati; `"kopi"` tidak menunjukkan bug.
(c) Ganti `range(1, len(teks))` menjadi `range(len(teks))`, atau pakai
`for h in teks:` dengan `if h in "aiueo":`. Jalankan ulang kedua kasus uji
dan tambahkan `hitung_vokal("")` → 0.

**Cara memeriksa diri:** sebelum menjalankan, tulis hasil yang diharapkan
untuk setiap kasus uji. Bandingkan dengan hasil program, bukan dengan
perkiraanmu setelah melihat hasilnya.
