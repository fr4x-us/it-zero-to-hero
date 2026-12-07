---
lesson_id: mod-w12.les-03
practice_id: mod-w12.prac-03
module_id: mod-w12
content_version: "1.1"   # TPL-17 minor: return juga menghentikan perulangan di dalam fungsi (W12-F01)
title: "Fungsi: def, Parameter, dan return"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w12-func-01, comp-w12-collection-01]
prerequisites: [mod-w11]
accessibility:
  diagrams:
    - id: dg-w12-05
      alt: "Diagram pemanggilan fungsi: argumen masuk ke parameter, nilai kembali keluar ke pemanggil."
      long_description: >
        Kiri: baris pemanggil "luas_kebun = keliling(3 + 1, 5) * 2". Panah
        berlabel 1 dari argumen "3 + 1" dan "5" menuju kotak fungsi di kanan;
        di dalam kotak tertulis "p = 4, l = 5". Panah berlabel 2 di dalam kotak
        menuju "return 2 * (p + l) → 18". Panah berlabel 3 kembali ke baris
        pemanggil dan menggantikan "keliling(3 + 1, 5)" dengan 18, lalu 18 × 2
        = 36 disimpan. Tulisan: argumen dihitung, dipasangkan menurut urutan,
        badan dijalankan sampai return, nilai kembali menggantikan pemanggilan.
  tables_with_core_data: ["Tabel bagian fungsi", "Tabel print dan return", "Tabel kontrak test fungsi", "Tabel miskonsepsi"]
  english_terms: [function, define, parameter, argument, positional argument, return value, call, local variable, None, function signature]
---

# Pelajaran 3 — Fungsi: `def`, Parameter, dan `return`

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Mendefinisikan fungsi dengan `def` di tingkat modul dan memanggilnya.
2. Menjelaskan bagaimana **argumen** dipasangkan ke **parameter** menurut
   urutan (posisi).
3. Membedakan `return` (mengirim **nilai kembali**) dari `print`
   (menampilkan teks), dan menjelaskan mengapa fungsi tanpa `return`
   menghasilkan `None`.
4. Menelusuri `return` yang menghentikan fungsi, termasuk di dalam
   perulangan.
5. Menulis fungsi yang memproses list dengan `for` dan mengembalikan
   hasil, termasuk dict per kunci dengan `if k in d`.
6. Menjelaskan kontrak test fungsi: tanda tangan tetap, nilai kembali, dan
   tipenya.

## Mengapa ini penting?

Di W11, pemeriksaan baris data ditulis dua kali, sekali per baris. Bila
aturan berubah, kamu harus mengubah dua tempat dan mudah lupa satu.
**Fungsi** memberi nama pada sekelompok langkah, menerima data lewat
parameter, dan mengembalikan hasil. Satu fungsi dapat dipanggil berkali-kali
dan **diuji sendiri** dengan kasus uji. Capstone W16 meminta empat fungsi
bertanda tangan tetap (`parse_line`, `validasi`, `total_per_modul`,
`buat_laporan`), dan semuanya dinilai lewat nilai kembalinya.

## 1. Mendefinisikan dan memanggil fungsi

```python
def keliling(p, l):
    return 2 * (p + l)

hasil = keliling(4, 5)
print(hasil)
print(keliling(10, 1) + 3)
```

```text
18
25
```

| Bagian | Arti |
|---|---|
| `def keliling(p, l):` | Mendefinisikan fungsi bernama `keliling` dengan **parameter** `p` dan `l` |
| Badan yang menjorok | Langkah-langkah fungsi; baru dijalankan saat fungsi **dipanggil** |
| `return 2 * (p + l)` | Mengirim **nilai kembali** dan menghentikan fungsi |
| `keliling(4, 5)` | **Pemanggilan** dengan **argumen** 4 dan 5 |

Fungsi didefinisikan di **tingkat modul** (tidak menjorok), dan definisinya
harus sudah dijalankan sebelum fungsi dipanggil. Karena itu `def` ditulis
di atas, pemanggilan di bawah.

## 2. Argumen dan parameter: dipasangkan menurut urutan

*Deskripsi diagram dg-w12-05:* argumen dihitung → dipasangkan ke parameter
menurut urutan → badan dijalankan sampai `return` → nilai kembali
menggantikan pemanggilan.

```python
def bagi_rata(jumlah, orang):
    return jumlah // orang

print(bagi_rata(20, 4))
print(bagi_rata(4, 20))
```

```text
5
0
```

Argumen pertama selalu masuk ke parameter pertama, argumen kedua ke
parameter kedua. Nama variabel di luar fungsi tidak berpengaruh. Menukar
urutan argumen mengubah hasil. Argumen dihitung **sebelum** fungsi
dijalankan: pada `keliling(3 + 1, 5)`, nilai `p` adalah 4.

## 3. `return` berbeda dari `print`

| | `print(x)` | `return x` |
|---|---|---|
| Fungsinya | Menampilkan teks ke layar | Mengirim nilai ke pemanggil |
| Hasilnya dapat disimpan di variabel atau dipakai di ekspresi? | Tidak | Ya |
| Menghentikan fungsi? | Tidak | Ya |

```python
def salam(nama):
    print("Hai", nama)

x = salam("Ani")
print(x)
```

```text
Hai Ani
None
```

`salam` **mencetak** teks, tetapi tidak memakai `return`. Fungsi tanpa
`return` tetap mengembalikan sesuatu: nilai khusus `None` ("tidak ada
nilai"). Karena itu `print(x)` mencetak `None`. Bila hasil sebuah fungsi
ingin dipakai lagi, fungsi itu harus `return`. Kursus ini tidak menulis
`None` di kode; cukup kenali artinya saat tercetak.

## 4. `return` menghentikan fungsi

```python
def ada_negatif(data):
    for x in data:
        if x < 0:
            return True
    return False

print(ada_negatif([4, -1, 7]))
print(ada_negatif([4, 1, 7]))
print(ada_negatif([]))
```

```text
True
False
False
```

Begitu `return True` dijalankan, fungsi langsung selesai. Elemen
sesudahnya tidak diperiksa lagi. `return False` ditulis **sejajar** `for`,
sehingga baru dijalankan setelah semua elemen diperiksa tanpa menemukan
bilangan negatif. Bila `return False` ditulis di dalam perulangan (sejajar
`if`), fungsi berhenti di elemen pertama, sehingga `ada_negatif([4, -1, 7])`
menjadi `False`.

Baris yang ditulis tepat setelah `return` di badan yang sama tidak pernah
dijalankan.

Karena itu `return` juga merupakan cara lain menghentikan perulangan
(pelajaran 1, bagian 5): perulangan `for` atau `while` di dalam fungsi
berakhir saat `return` dijalankan, meskipun elemennya belum habis atau
kondisinya belum `False`.

## 5. Variabel lokal

Variabel yang dibuat di dalam fungsi, termasuk parameternya, hanya ada
**selama fungsi berjalan**. Variabel ini disebut **variabel lokal**.

```python
def kuadrat(n):
    hasil = n * n
    return hasil

print(kuadrat(6))
```

```text
36
```

```python
# SENGAJA-SALAH: hasil adalah variabel lokal
def kuadrat(n):
    hasil = n * n
    return hasil

kuadrat(6)
print(hasil)
```

Program kedua berhenti dengan `NameError` di **baris 7**: di luar fungsi
tidak ada variabel bernama `hasil`. Ambil hasil fungsi lewat nilai kembali,
misalnya `k = kuadrat(6)`.

## 6. Fungsi yang memproses list

Gabungkan `for`, akumulator, dan `return`:

```python
def genap_saja(data):
    hasil = []
    for x in data:
        if x % 2 == 0:
            hasil.append(x)
    return hasil

angka = [3, 8, 6, 1]
print(genap_saja(angka))
print(angka)
print(genap_saja([]))
```

```text
[8, 6]
[3, 8, 6, 1]
[]
```

Fungsi membuat list **baru** dan tidak mengubah `angka`. List kosong
menghasilkan list kosong, karena badan `for` tidak dijalankan dan
`return hasil` mengembalikan nilai awalnya.

**Menghitung per kunci (KA-10.5).** Pola `if k in d` dari W11, kini di
dalam perulangan dan fungsi:

```python
def kelompok_umur(daftar_umur):
    hitung = {}
    for u in daftar_umur:
        if u < 13:
            kelompok = "anak"
        elif u < 18:
            kelompok = "remaja"
        else:
            kelompok = "dewasa"
        if kelompok in hitung:
            hitung[kelompok] += 1
        else:
            hitung[kelompok] = 1
    return hitung

print(kelompok_umur([15, 30, 9, 16]))
```

```text
{'remaja': 2, 'dewasa': 1, 'anak': 1}
```

Urutan kunci mengikuti **kemunculan pertama** (urutan sisipan, W10):
"remaja" muncul lebih dulu dari 15.

**Validasi di dalam fungsi.** Fungsi juga cocok untuk aturan validasi,
sehingga pemeriksaannya ditulis sekali dan dipakai di mana saja:

```python
def kode_pos_sah(teks):
    t = teks.strip()
    return len(t) == 5 and t.isdigit()

print(kode_pos_sah(" 40115 "), kode_pos_sah("4011"), kode_pos_sah("4O115"))
```

```text
True False False
```

Kode pos tidak perlu diubah dengan `int()`, sehingga cukup diperiksa
bentuk dan panjangnya. Bila sebuah teks akan diubah dengan `int()`,
periksa `isdigit()` **dan** panjangnya lebih dulu (W11).

## 7. Kontrak test fungsi (KA-03)

Di lab aktivitas 3 dan di mini-project, programmu dinilai dengan
**memanggil fungsimu**, bukan dengan membaca stdin.

| Aturan | Akibatnya bagimu |
|---|---|
| **Tanda tangan tetap**: nama fungsi dan banyak parameter sesuai soal | `rekap(data)` ≠ `rekap_data(data)`; nama yang salah berarti fungsi tidak ditemukan (`FAIL_ERROR`) |
| Kode hanya berisi definisi fungsi | Jangan memanggil `input()` atau `print()` di luar fungsi |
| Yang dinilai **nilai kembali** dan **tipenya** | `10` ≠ `10.0` ≠ `"10"`; `True` ≠ `1`; dict dibandingkan beserta urutan kunci |
| `print` di dalam fungsi diabaikan | Mencetak hasil tanpa `return` → nilai kembali `None` → gagal |

Contoh pemeriksaan: `genap_saja([3, 8, 6, 1])` harus mengembalikan list
`[8, 6]`. Mengembalikan teks `"[8, 6]"` atau hanya mencetaknya dianggap
salah.

## 8. Contoh terbimbing

**Soal:** Tulis fungsi `total_lebih(data, batas)` yang mengembalikan
jumlah semua bilangan di `data` yang **lebih dari** `batas`. `data` berisi
0–50 bilangan bulat; `batas` bilangan bulat.

**Penyelesaian:**

1. Tanda tangan: `def total_lebih(data, batas):`.
2. Akumulator `total = 0` sebelum perulangan.
3. `for` atas `data`; tambahkan bila `x > batas`.
4. `return total` sejajar `for`.
5. Uji sendiri dengan kasus yang hasilnya kamu hitung tangan, termasuk list
   kosong dan nilai yang tepat sama dengan `batas`.

```python
def total_lebih(data, batas):
    total = 0
    for x in data:
        if x > batas:
            total += x
    return total

print(total_lebih([5, 12, 9, 12], 9))
print(total_lebih([], 9))
print(total_lebih([9, 9], 9))
```

```text
24
0
0
```

## 9. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`print` di dalam fungsi sama dengan `return`" | `print` hanya menampilkan; tanpa `return` nilai kembalinya `None` |
| "Argumen dipasangkan menurut nama variabel" | Dipasangkan menurut urutan (posisi) |
| "Baris setelah `return` tetap dijalankan" | `return` langsung menghentikan fungsi |
| "Variabel di dalam fungsi dapat dipakai di luar" | Variabel lokal hanya ada selama fungsi berjalan; pakai nilai kembali |
| "`return` di dalam perulangan menunggu perulangan selesai" | Fungsi berhenti saat `return` pertama dijalankan |

## 10. Latihan terbimbing (`mod-w12.prac-03`, tidak dinilai)

1. Tulis output `print(keliling(2, 3) * 2)` dan `print(keliling(3, 2))`.
2. Apa output program berikut?

   ```python
   def tiga_kali(n):
       print(n * 3)

   y = tiga_kali(4)
   print(y)
   ```

3. Untuk `ada_negatif` di bagian 4, pindahkan `return False` ke dalam
   perulangan (sejajar `if`). Apa hasil `ada_negatif([2, -5])`?
4. Tulis fungsi `jumlah_karakter(teks, c)` yang mengembalikan berapa kali
   karakter `c` muncul di `teks`. Uji dengan `("banyak", "a")` dan
   `("", "a")`.

## 11. Cek pemahaman (tidak dinilai)

- Mengapa fungsi di lab aktivitas 3 tidak boleh memanggil `input()`?
- Apa bedanya fungsi yang mencetak hasil dengan fungsi yang mengembalikan
  hasil, bila hasil itu ingin dijumlahkan dengan bilangan lain?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. `20` dan `10`.
2. `12` lalu `None`.
3. `False`: elemen pertama (2) tidak negatif, jadi `return False` langsung
   dijalankan sebelum -5 diperiksa.
4. Contoh:

   ```python
   def jumlah_karakter(teks, c):
       jumlah = 0
       for huruf in teks:
           if huruf == c:
               jumlah += 1
       return jumlah
   ```

   `jumlah_karakter("banyak", "a")` mengembalikan 2;
   `jumlah_karakter("", "a")` mengembalikan 0.

Cek pemahaman: (1) Pemeriksa memanggil fungsi dengan argumen literal dan
tidak memberi stdin; tanda tangan dan nilai kembali yang dinilai. (2) Hasil
yang hanya dicetak tidak dapat dijumlahkan (nilai kembalinya `None`); hasil
yang di-`return` dapat dipakai di ekspresi.

## Ringkasan

- `def nama(param1, param2):` di tingkat modul; badannya dijalankan saat
  dipanggil.
- Argumen dihitung lalu dipasangkan ke parameter menurut urutan.
- `return` mengirim nilai kembali dan menghentikan fungsi; tanpa `return`,
  nilai kembalinya `None`.
- Variabel di dalam fungsi bersifat lokal.
- Fungsi + `for` + akumulator + `return` sejajar `for` adalah pola utama
  W12 dan capstone; test fungsi menilai nilai kembali dan tipenya.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Fungsi | function | Kelompok langkah bernama yang dapat dipanggil berkali-kali |
| Parameter | parameter | Nama di dalam tanda kurung `def` yang menerima nilai saat fungsi dipanggil |
| Argumen | argument | Nilai yang diberikan saat memanggil fungsi |
| Nilai kembali | return value | Nilai yang dikirim fungsi dengan `return` ke pemanggil |
| Variabel lokal | local variable | Variabel yang hanya ada selama fungsi berjalan |
| Tanda tangan fungsi | function signature | Nama fungsi beserta daftar parameternya |
| Kunci | key | Label untuk mengakses nilai di dict |
| Perulangan | loop | Bagian program yang dijalankan berulang kali |
