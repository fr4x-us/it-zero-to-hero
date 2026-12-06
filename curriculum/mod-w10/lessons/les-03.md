---
lesson_id: mod-w10.les-03
practice_id: mod-w10.prac-03
module_id: mod-w10
content_version: "1.1"   # TPL-17 minor: domain masukan contoh terbimbing dijamin valid sebelum float()/int() (W10-F01 lanjutan)
title: "f-string dan Penentu Format :.Nf"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w10-fstring-01, comp-w10-type-01]
prerequisites: [mod-w10.les-02]
accessibility:
  diagrams:
    - id: dg-w10-05
      alt: "Bagian-bagian f-string."
      long_description: >
        Satu baris kode f"Total {harga * jumlah:.2f} rupiah". Panah ke
        huruf f di depan berlabel awalan f: isi kurung kurawal dihitung.
        Panah ke harga * jumlah berlabel ekspresi. Panah ke :.2f berlabel
        penentu format: tepat 2 angka di belakang titik. Panah ke teks di
        luar kurung berlabel teks biasa, dicetak apa adanya.
  tables_with_core_data: ["Tabel tiga cara menyusun keluaran", "Tabel penentu format", "Tabel kesalahan f-string", "Tabel miskonsepsi"]
  english_terms: [f-string, formatted string literal, placeholder, expression, format specifier, fixed-point, rounding, precision]
---

# Pelajaran 3 — f-string dan Penentu Format `:.Nf`

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menulis **f-string** yang menyisipkan nilai variabel dan ekspresi ke
   dalam teks.
2. Membandingkan f-string dengan `print` beberapa argumen dan dengan
   penggabungan `+` dan `str()`.
3. Memakai penentu format `:.Nf` untuk menampilkan tepat N angka di
   belakang titik, dan menjelaskan bahwa yang berubah hanya **tampilan**,
   bukan nilai.
4. Mengenali kesalahan umum f-string: lupa awalan `f`, tanda kutip yang
   bertabrakan, dan ekspresi yang salah tipe.

## Mengapa ini penting?

Keluaran program dibaca manusia. Di W9 bilangan desimal kadang tampil
seperti `31.400000000000002` karena `float` adalah pendekatan, dan kita
memilih angka uji yang "sederhana" untuk menghindarinya. f-string dengan
penentu format menyelesaikan masalah itu dengan benar: kamu menentukan
sendiri berapa angka di belakang titik yang **ditampilkan**. f-string juga
membuat baris keluaran yang rumit tetap mudah dibaca, dan dipakai untuk
membentuk baris laporan di capstone W16.

## 1. Bentuk f-string

*Deskripsi diagram dg-w10-05:* `f"Total {harga * jumlah:.2f} rupiah"` —
awalan `f`, ekspresi di dalam kurung kurawal, penentu format `:.2f`, dan
teks biasa di luar kurung.

**f-string** adalah teks yang diawali huruf `f` tepat sebelum tanda kutip.
Di dalamnya, bagian di antara kurung kurawal `{ }` adalah **ekspresi**:
Python menghitungnya, lalu menyisipkan hasilnya ke posisi itu. Teks di
luar kurung kurawal dicetak apa adanya.

```python
nama = "Tono"
umur = 14
print(f"{nama} berumur {umur} tahun")
print(f"Tahun depan {nama} berumur {umur + 1} tahun")
print(f"Nama dalam huruf besar: {nama.upper()}, {len(nama)} huruf")
```

```text
Tono berumur 14 tahun
Tahun depan Tono berumur 15 tahun
Nama dalam huruf besar: TONO, 4 huruf
```

Isi kurung kurawal boleh berupa ekspresi apa pun yang sudah kamu pelajari:
variabel, operasi aritmetika, pemanggilan metode, atau indeks. Hasilnya
otomatis diubah menjadi teks, jadi tidak perlu `str()`.

## 2. Tiga cara menyusun keluaran

| Cara | Kode | Keluaran |
|---|---|---|
| `print` beberapa argumen | `print("Nilai", nilai)` | `Nilai 88` (satu spasi otomatis) |
| Penggabungan `+` dan `str()` | `print("Nilai " + str(nilai))` | `Nilai 88` |
| f-string | `print(f"Nilai {nilai}")` | `Nilai 88` |

Ketiganya memberi keluaran yang sama untuk kasus sederhana. f-string
unggul ketika:

- ada **banyak** nilai yang disisipkan di tengah teks, misalnya
  `f"{a} + {b} = {a + b}"`;
- tidak boleh ada spasi otomatis di antara bagian, misalnya
  `f"Rp{harga}"` menghasilkan `Rp5000` (dengan `print("Rp", harga)` akan
  muncul spasi);
- bilangan desimal perlu **diformat** (bagian 3). Dua cara lain tidak
  dapat melakukannya di subset W10.

## 3. Penentu format `:.Nf`

Di dalam kurung kurawal, setelah ekspresi, tanda titik dua `:` memulai
**penentu format**. W10 memakai satu bentuk: `:.Nf`, yang berarti
"tampilkan sebagai bilangan desimal dengan **tepat N** angka di belakang
titik".

| Kode (`x = 2.0 / 3`) | Keluaran | Penjelasan |
|---|---|---|
| `f"{x}"` | `0.6666666666666666` | Tanpa format: semua digit yang disimpan |
| `f"{x:.2f}"` | `0.67` | 2 angka di belakang titik (dibulatkan) |
| `f"{x:.1f}"` | `0.7` | 1 angka |
| `f"{x:.0f}"` | `1` | Tanpa angka di belakang titik dan tanpa titik |
| `f"{5:.2f}"` | `5.00` | Bilangan bulat pun ditampilkan dengan 2 angka desimal |
| `f"{0.1 + 0.2:.2f}"` | `0.30` | Galat pendekatan `float` tersembunyi dari tampilan |

Huruf `f` di akhir penentu (*fixed-point*) berarti "bilangan dengan titik
desimal tetap". Jangan tertukar dengan huruf `f` di **depan** f-string.

### Format hanya mengubah tampilan

Penentu format **tidak mengubah nilai variabel**. Ia hanya menentukan
bagaimana nilai itu ditulis di teks keluaran.

```python
rata = 85 / 6
print(f"rata-rata: {rata:.1f}")
print(rata)
print(f"dua kali rata-rata: {rata * 2:.1f}")
```

```text
rata-rata: 14.2
14.166666666666666
dua kali rata-rata: 28.3
```

Baris kedua menunjukkan `rata` tetap bernilai penuh. Baris ketiga
menghitung dari nilai penuh (`28.333...`), **bukan** dari tampilan
`14.2` (yang akan memberi `28.4`). Karena itu, hitunglah dengan nilai asli
dan format **hanya pada saat mencetak**.

### Catatan tentang pembulatan tampilan

Penentu format membulatkan ke angka terdekat. Untuk angka yang tepat di
tengah, misalnya `2.675` dengan `:.2f`, hasilnya bisa `2.67`, bukan
`2.68`: `2.675` tidak dapat disimpan persis dalam biner, dan nilai yang
tersimpan sedikit di bawah `2.675`. Ini bukan kesalahan Python. Semua test
W10 memakai angka yang tidak tepat berada di tengah, jadi kamu tidak perlu
menghafal aturan untuk kasus seperti ini. Cukup ingat bahwa tampilan
mengikuti nilai biner yang tersimpan.

## 4. Kesalahan umum f-string

| Kesalahan | Contoh | Akibat |
|---|---|---|
| Lupa awalan `f` | `print("Halo {nama}")` | Tercetak `Halo {nama}` apa adanya; tidak ada error |
| Tanda kutip di dalam kurung sama dengan kutip luar | `f"{"a" in kata}"` | `SyntaxError` di Python 3.10–3.11 (baru diizinkan sejak 3.12) |
| Spasi di dalam penentu | `f"{x: .2f}"` | Arti berbeda (menambah spasi tanda); jangan dipakai di W10 |
| Format pada teks | `f"{nama:.2f}"` untuk `nama` bertipe `str` | `ValueError`; `:.Nf` hanya untuk bilangan |

Untuk kesalahan kedua, aturan yang aman di semua versi Python: **pakai
jenis tanda kutip yang berbeda** di dalam kurung kurawal. Tulis
`f"{'a' in kata}"` (kutip satu di dalam, kutip dua di luar). Versi Python
aplikasi belum ditetapkan (O-04), jadi semua contoh dan test W10 mengikuti
aturan ini.

```python
kata = "pelajaran"
print(f"ada 'jar': {'jar' in kata}")
print(f"{len(kata)} huruf, awal {kata[0].upper()}")
```

```text
ada 'jar': True
9 huruf, awal P
```

## 5. Contoh terbimbing

**Soal:** Program membaca nama barang (baris 1), harga satuan (baris 2,
boleh desimal), dan jumlah (baris 3, bilangan bulat). Cetak satu baris
`<NAMA> x<jumlah> = Rp<total dengan 2 desimal>`, misalnya
`BOLPOIN x3 = Rp7500.00`.

**Penyelesaian:**

1. Baca dan bersihkan nama; ubah ke huruf besar.
2. Konversi harga dengan `float()`, jumlah dengan `int()`. Konversi ini
   aman karena **domain soal menjamin** bentuk masukan (harga bilangan
   dengan titik desimal, jumlah bilangan bulat dengan digit 0–9). Program
   W10 tidak memeriksanya secara otomatis: masukan di luar domain tetap
   menghasilkan `ValueError`.
3. Hitung total dengan nilai asli; format **hanya** saat mencetak.
4. Tidak boleh ada spasi antara `Rp` dan angka, dan tidak ada spasi
   antara `x` dan jumlah: f-string paling tepat.

```python
nama = input().strip().upper()
harga = float(input())
jumlah = int(input())
total = harga * jumlah
print(f"{nama} x{jumlah} = Rp{total:.2f}")
```

| Masukan | Keluaran |
|---|---|
| `bolpoin`, `2500`, `3` | `BOLPOIN x3 = Rp7500.00` |
| ` map `, `1250.5`, `2` | `MAP x2 = Rp2501.00` |
| `spidol`, `9999.99`, `1` | `SPIDOL x1 = Rp9999.99` |

## 6. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "`{x:.2f}` mengubah `x` menjadi 2 angka desimal" | Hanya tampilan; nilai `x` tetap |
| "`:.2f` artinya 2 angka penting" | 2 angka **di belakang titik** |
| "Tanpa `f`, kurung kurawal tetap diisi" | Tanpa awalan `f`, teks dicetak apa adanya |
| "f-string perlu `str()` untuk bilangan" | Isi kurung kurawal otomatis diubah menjadi teks |
| "`f"{5:.2f}"` menghasilkan `5`" | `5.00`: penentu selalu menampilkan tepat N angka |
| "Hitung dari hasil yang sudah diformat" | Hitung dengan nilai asli; format hanya saat mencetak |

## 7. Latihan terbimbing (`mod-w10.prac-03`, tidak dinilai)

1. Diketahui `a = 7` dan `b = 4`. Tulis keluaran:
   (a) `f"{a} / {b} = {a / b}"` (b) `f"{a / b:.1f}"` (c) `f"{a // b:.2f}"`
   (d) `f"{a}{b}"`
2. Ubah `print("Skor:", skor, "dari", maks)` menjadi satu f-string yang
   menghasilkan keluaran yang sama.
3. Program mencetak `Halo {nama}` alih-alih nama. Apa penyebabnya?
4. Diketahui `jarak = 10` dan `waktu = 3`. Tulis f-string yang mencetak
   `kecepatan: 3.33 km/jam`.
5. Tulis f-string yang mencetak apakah `"ok"` ada di dalam variabel
   `status`, dengan bentuk `ok? True` atau `ok? False`, yang sah di
   Python 3.10.

## 8. Cek pemahaman (tidak dinilai)

- Mengapa total belanja sebaiknya dihitung dari harga asli, bukan dari
  harga yang sudah ditampilkan dengan `:.2f`?
- Kapan `print` beberapa argumen **tidak** dapat menggantikan f-string?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `7 / 4 = 1.75` (b) `1.8` (c) `1.00` (d) `74`.
2. `print(f"Skor: {skor} dari {maks}")`.
3. Lupa awalan `f` sebelum tanda kutip.
4. `print(f"kecepatan: {jarak / waktu:.2f} km/jam")`.
5. `print(f"ok? {'ok' in status}")`: kutip satu di dalam kurung, kutip dua
   di luar.

Cek pemahaman: (1) tampilan sudah dibulatkan; menghitung dari hasil
bulatan dapat menggeser hasil akhir. Format hanya saat mencetak.
(2) Ketika bagian-bagian tidak boleh dipisah spasi (mis. `Rp5000`), atau
ketika bilangan desimal perlu jumlah angka di belakang titik yang tetap.

## Ringkasan

- f-string: awalan `f`; `{ekspresi}` dihitung lalu disisipkan.
- `:.Nf` menampilkan tepat N angka di belakang titik (dibulatkan); nilai
  variabel tidak berubah.
- Hitung dengan nilai asli; format hanya saat mencetak.
- Pakai tanda kutip berbeda di dalam kurung kurawal agar sah di semua
  versi Python yang didukung.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| f-string | f-string (formatted string literal) | Teks berawalan `f` yang menyisipkan hasil ekspresi di dalam `{ }` |
| Penentu format | format specifier | Bagian setelah `:` di kurung kurawal, mis. `.2f` |
| Ekspresi | expression | Bagian kode yang dihitung menjadi sebuah nilai |
| Pembulatan tampilan | display rounding | Pembulatan yang hanya terjadi pada teks keluaran |
| Bilangan desimal | floating-point number (`float`) | Bilangan dengan titik desimal; disimpan sebagai pendekatan biner |
| Teks (string) | string (`str`) | Urutan karakter di antara tanda kutip |
