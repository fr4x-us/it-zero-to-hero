---
lesson_id: mod-w12.les-02
practice_id: mod-w12.prac-02
module_id: mod-w12
content_version: "1.2"   # TPL-17 minor: 1.1 banyak bilangan range (W12-F05), prasyarat list tidak kosong (W12-F02); 1.2 for dapat diakhiri lebih awal oleh return/error (N03)
title: "Perulangan for atas List, Teks, dan range"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w12-for-01, comp-w12-accum-01]
prerequisites: [mod-w11]
accessibility:
  diagrams:
    - id: dg-w12-03
      alt: "Diagram for: kotak-kotak elemen list berderet dengan panah ke variabel perulangan."
      long_description: >
        Tiga kotak berderet dari kiri ke kanan berisi 70, 75, dan 60, berlabel
        elemen 1, 2, 3. Di atasnya variabel n. Panah bernomor 1, 2, 3 menunjukkan
        n diberi nilai 70 pada putaran pertama, 75 pada putaran kedua, dan 60
        pada putaran ketiga. Setelah kotak terakhir, panah keluar menuju "baris
        setelah perulangan". Tulisan: for berhenti sendiri setelah elemen
        terakhir.
    - id: dg-w12-04
      alt: "Garis bilangan range(1, 12, 3): titik 1, 4, 7, 10 ditandai; 12 ditandai sebagai batas yang tidak ikut."
      long_description: >
        Garis bilangan 0 sampai 13. Titik 1, 4, 7, dan 10 diberi lingkaran penuh
        dan panah lompatan bertuliskan +3. Titik 12 diberi lingkaran kosong
        dengan tulisan "batas akhir, tidak ikut". Tulisan di bawah: range(awal, akhir,
        langkah) mulai dari awal, bertambah sebesar langkah, dan berhenti sebelum
        akhir.
  tables_with_core_data: ["Tabel bentuk range", "Tabel while dan for", "Tabel pola akumulasi", "Tabel nilai awal pencarian", "Tabel miskonsepsi"]
  english_terms: [for loop, loop variable, range, iterate, element, index, accumulator, nested loop, off-by-one error]
---

# Pelajaran 2 — Perulangan `for` atas List, Teks, dan `range`

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menulis `for` yang mengambil setiap **elemen** list atau setiap karakter
   teks, dari kiri ke kanan.
2. Memakai `range(akhir)`, `range(awal, akhir)`, dan
   `range(awal, akhir, langkah)`, dengan batas akhir yang **tidak ikut**.
3. Memakai `range(len(x))` untuk mengunjungi setiap **indeks**.
4. Menulis pola akumulasi: menjumlah, menghitung dengan syarat, dan mencari
   nilai terbesar atau terkecil **tanpa** `max`/`min`.
5. Menelusuri perulangan bersarang.

## Mengapa ini penting?

Banyak tugas berarti "lakukan hal yang sama untuk setiap data": setiap
nilai siswa, setiap huruf, setiap hari dalam jadwal. Dengan `while` kamu
harus mengurus penghitung sendiri. `for` mengambil nilai berikutnya secara
otomatis dan berhenti sendiri setelah nilai terakhir, sehingga lebih
sedikit kesempatan membuat bug. Capstone W16 memakai `for` untuk memproses
setiap baris data sesi belajar.

## 1. `for` atas list dan teks

```python
nilai = [70, 75, 60]
for n in nilai:
    print("nilai:", n)
print("selesai")
```

```text
nilai: 70
nilai: 75
nilai: 60
selesai
```

*Deskripsi diagram dg-w12-03:* `n` diberi 70, lalu 75, lalu 60; setelah
elemen terakhir perulangan berhenti.

`n` adalah **variabel perulangan**. Kamu tidak menulis `n += 1` atau
kondisi berhenti; `for` mengambil elemen berikutnya dan berhenti sendiri
setelah elemen terakhir (kecuali diakhiri lebih awal oleh `return` di
dalam fungsi, pelajaran 3, atau oleh error).

Teks juga dapat diulang, satu karakter per putaran:

```python
kata = "data"
banyak_a = 0
for huruf in kata:
    if huruf == "a":
        banyak_a += 1
print(banyak_a)
```

```text
2
```

## 2. `range`: deret bilangan

*Deskripsi diagram dg-w12-04:* `range(1, 12, 3)` menghasilkan 1, 4, 7,
10; 12 tidak ikut.

| Bentuk | Menghasilkan | Catatan |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | mulai dari 0; 5 tidak ikut |
| `range(4, 9)` | 4, 5, 6, 7, 8 | 9 tidak ikut |
| `range(1, 12, 3)` | 1, 4, 7, 10 | langkah 3; 12 tidak ikut |
| `range(8, 3)` | (tidak ada) | awal sudah ≥ akhir; badan `for` tidak dijalankan |
| `range(1, n + 1)` | 1 sampai n (tidak ada bila n = 0) | pola untuk "hari 1 sampai hari n" |

```python
for i in range(1, 6):
    print("hari", i)
```

```text
hari 1
hari 2
hari 3
hari 4
hari 5
```

Banyak bilangan dari `range(awal, akhir)` (langkah bawaan 1):

| Keadaan | Banyak bilangan | Contoh |
|---|---|---|
| `awal < akhir` | `akhir - awal` | `range(4, 9)`: 9 − 4 = 5 bilangan |
| `awal >= akhir` | 0 (tidak ada bilangan) | `range(5, 5)` dan `range(8, 3)` |

Begitu juga `range(n)`: `n` bilangan bila `n > 0`, dan tidak ada bilangan
bila `n` ≤ 0. Untuk langkah lain, tulis deretnya satu per satu sampai
sebelum `akhir` (`range(1, 12, 3)`: 1, 4, 7, 10). Kesalahan "kurang satu"
atau "lebih satu" (*off-by-one*) adalah bug perulangan yang paling sering,
jadi selalu periksa nilai pertama dan terakhir.

## 3. `range(len(x))`: mengunjungi indeks

```python
kota = ["Medan", "Solo", "Bima"]
for i in range(len(kota)):
    print(i, kota[i])
```

```text
0 Medan
1 Solo
2 Bima
```

`range(len(kota))` menghasilkan 0, 1, 2, yaitu **tepat** semua indeks yang
sah (W10: indeks terbesar = `len - 1`). Pakai bentuk ini bila kamu perlu
nomor posisinya; bila hanya butuh isinya, `for k in kota` lebih sederhana.

## 4. `while` atau `for`?

| Situasi | Pilihan | Alasan |
|---|---|---|
| Ulangi untuk setiap elemen list/teks | `for` | Berhenti sendiri setelah elemen terakhir |
| Ulangi tepat n kali | `for ... in range(n)` | Banyak putaran diketahui |
| Ulangi sampai keadaan tertentu (target tercapai, data selesai) | `while` | Banyak putaran belum diketahui |

## 5. Pola akumulasi

**Akumulator** adalah variabel yang mengumpulkan hasil dari setiap putaran.
Nilai awalnya diberikan **sekali, sebelum** perulangan.

| Pola | Nilai awal | Di dalam perulangan |
|---|---|---|
| Menjumlah | `total = 0` | `total += n` |
| Menghitung yang memenuhi syarat | `banyak = 0` | `if syarat: banyak += 1` |
| Menyusun teks | `hasil = ""` | `hasil += huruf` |
| Mengumpulkan ke list baru | `hasil = []` | `hasil.append(n)` (W10) |

```python
nilai = [80, 74, 75, 90]
total = 0
lulus = 0
for n in nilai:
    total += n
    if n >= 75:
        lulus += 1
print(total, lulus)
```

```text
319 3
```

Bila `total = 0` dipindah **ke dalam** perulangan, `total` dikosongkan di
awal setiap putaran, sehingga yang tersisa hanya elemen terakhir.

## 6. Mencari nilai terbesar tanpa `max`

`max` dan `min` tidak termasuk subset kursus, dan menulis sendiri polanya
melatih logika perulangan. Bandingkan setiap elemen dengan "juara
sementara". Program berikut memakai elemen pertama sebagai nilai awal,
jadi **mensyaratkan list tidak kosong** (`selisih` di sini berisi tiga
nilai):

```python
selisih = [-4, -1, -7]
terbesar = selisih[0]
for x in selisih:
    if x > terbesar:
        terbesar = x
print(terbesar)
```

```text
-1
```

| Nilai awal | Aman bila … | Contoh gagal |
|---|---|---|
| Elemen pertama `data[0]` | list **tidak kosong** | `data[0]` pada list kosong → `IndexError` |
| Angka tetap, mis. `0` | semua data yang mungkin ≥ angka itu (mis. nilai ujian 0–100) | selisih skor yang semuanya negatif: `terbesar` tetap 0 |

Pilih nilai awal berdasarkan **domain** data, dan tulis aturannya bila
datanya bisa kosong.

## 7. Perulangan bersarang

`for` di dalam `for`: perulangan dalam dijalankan **penuh** untuk setiap
putaran perulangan luar.

```python
for i in range(1, 3):
    for j in range(1, 4):
        print(i, j)
```

```text
1 1
1 2
1 3
2 1
2 2
2 3
```

Untuk `i` = 1, perulangan dalam menjalankan `j` = 1, 2, 3 sampai habis;
baru setelah itu `i` menjadi 2 dan perulangan dalam dimulai lagi dari
`j` = 1. Banyak baris output = 2 × 3 = 6.

## 8. Contoh terbimbing: rekap waktu lari

**Soal:** `waktu` berisi catatan lari dalam detik, bilangan bulat 1–999
(list tidak kosong). Cetak banyak catatan, rata-rata dengan satu angka di
belakang titik, dan waktu tercepat (terkecil).

**Penyelesaian:**

1. Tiga akumulator: `total`, `banyak`, dan `tercepat` (nilai awal elemen
   pertama, karena list tidak kosong).
2. Satu `for` memperbarui ketiganya.
3. Rata-rata dihitung **setelah** perulangan; format `:.1f` (W10).

```python
waktu = [82, 67, 90, 75]
total = 0
banyak = 0
tercepat = waktu[0]
for w in waktu:
    total += w
    banyak += 1
    if w < tercepat:
        tercepat = w
print("banyak:", banyak)
print(f"rata-rata: {total / banyak:.1f} detik")
print("tercepat:", tercepat)
```

```text
banyak: 4
rata-rata: 78.5 detik
tercepat: 67
```

## 9. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`range(1, 10)` menghasilkan 1 sampai 10" | 1 sampai 9; batas akhir tidak ikut |
| "`range(5)` dimulai dari 1" | dimulai dari 0 |
| "Agar `for` berhenti, tulis `i += 1`" | `for` mengambil nilai berikutnya sendiri; mengubah `i` di badan tidak mengubah putaran berikutnya |
| "Nilai awal akumulator boleh di dalam perulangan" | Ditulis sekali sebelum perulangan; di dalam perulangan ia dikosongkan setiap putaran |
| "Nilai awal 0 selalu aman untuk mencari terbesar" | Hanya bila semua data ≥ 0; untuk data yang bisa negatif pakai elemen pertama, **asalkan list tidak kosong** |

## 10. Latihan terbimbing (`mod-w12.prac-02`, tidak dinilai)

1. Tulis hasil `range` berikut: (a) `range(6)` (b) `range(3, 7)`
   (c) `range(0, 11, 5)` (d) `range(9, 2)`.
2. Untuk `kata = "lalala"`, berapa kali `huruf == "l"` bernilai `True`
   dalam `for huruf in kata`?
3. Tulis output program bersarang di bagian 7 bila `range(1, 4)` diganti
   `range(2, 4)`.
4. `berat = [3, 9, 6]`. Tulis program yang menjumlahkan berat **lebih
   dari** 6 saja. Berapa hasilnya?
5. Program di bagian 8 dijalankan dengan `waktu = [60, 60]`. Tulis ketiga
   baris outputnya.

## 11. Cek pemahaman (tidak dinilai)

- Mengapa `range(len(x))` tidak pernah menghasilkan indeks yang terlalu
  besar?
- Kapan `terbesar = 0` aman, dan kapan tidak?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) 0, 1, 2, 3, 4, 5 (b) 3, 4, 5, 6 (c) 0, 5, 10 (d) tidak
   menghasilkan bilangan.
2. Tiga kali (l-a-l-a-l-a).
3. `1 2`, `1 3`, `2 2`, `2 3` (empat baris: 2 × 2).
4. `total = 0`, lalu `for b in berat:` dengan `if b > 6: total += b`;
   hasilnya 9 (6 tidak ikut karena `>`).
5. `banyak: 2`, `rata-rata: 60.0 detik`, `tercepat: 60`.

Cek pemahaman: (1) `range` berhenti sebelum `len(x)`, dan indeks terbesar
adalah `len(x) - 1`. (2) Aman bila semua data yang mungkin ≥ 0 (mis. nilai
0–100); tidak aman untuk data yang bisa negatif.

## Ringkasan

- `for x in koleksi:` mengambil setiap elemen dari kiri ke kanan dan
  berhenti sendiri.
- `range(awal, akhir, langkah)`: mulai dari `awal`, batas `akhir` tidak
  ikut; `range(len(x))` = semua indeks sah.
- Akumulator: nilai awal sebelum perulangan, diperbarui di setiap putaran.
- Nilai awal pencarian terbesar/terkecil dipilih menurut domain data;
  elemen pertama hanya dapat dipakai bila list tidak kosong.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Perulangan | loop | Bagian program yang dijalankan berulang kali |
| Variabel perulangan | loop variable | Variabel yang diberi elemen berikutnya di setiap putaran `for` |
| Elemen | element | Satu nilai di dalam list atau satu karakter teks |
| Indeks | index | Nomor posisi elemen, dimulai dari 0 |
| Akumulator | accumulator | Variabel yang mengumpulkan hasil dari setiap putaran |
| Perulangan bersarang | nested loop | Perulangan di dalam badan perulangan lain |
| Kesalahan kurang/lebih satu | off-by-one error | Bug karena perulangan berjalan satu kali terlalu sedikit atau terlalu banyak |
| Daftar (list) | list | Kumpulan nilai berurutan (W10) |
