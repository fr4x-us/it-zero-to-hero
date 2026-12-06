---
module_id: mod-w09
content_version: "1.1"   # TPL-17 minor: definisi floor division (review W09-F01)
template: TPL-14
purpose: "Penjelasan ulang dan latihan tambahan per kompetensi untuk persiapan remedial (tidak dinilai)"
---

# Materi Remedial W9

Gunakan bagian yang sesuai dengan kompetensi yang belum dikuasai (umpan
balik ujian menampilkan rincian per kompetensi, FB-A). Latihan di sini tidak
dinilai dan tidak memberi XP. Attempt remedial memakai **varian setara**
yang dipilih menurut VA-1–VA-6: varian dengan pemakaian paling sedikit,
bila seri bukan varian attempt sebelumnya, bila masih seri indeks terkecil
(VA-2; pemakaian ulang VA-3); remedial tidak dibatasi jumlahnya. Contoh di
sini berbeda dari soal bernilai.

Setiap bagian berisi: **ingat kembali** (inti konsep), **kesalahan yang
paling sering**, **latihan tambahan** dengan jawaban, dan **cara memeriksa
diri**. Kerjakan latihan di kertas dulu, lalu jalankan programnya bila
lingkungan latihan Python tersedia.

## R-PROG — Program dan urutan eksekusi (LO1)

**Ingat kembali:**

- Program = algoritma dalam bahasa pemrograman; interpreter memeriksa
  penulisan seluruh kode, lalu menjalankan baris **berurutan dari atas**.
- Error saat dijalankan menghentikan program di baris itu: baris di
  atasnya **sudah** dijalankan, baris di bawahnya **tidak**.
- `SyntaxError` menghentikan program **sebelum** baris mana pun
  dijalankan.

**Kesalahan yang paling sering:** mengira tidak ada keluaran sama sekali
bila program berhenti di tengah, atau sebaliknya mengira baris yang benar
sudah dijalankan padahal ada `SyntaxError`.

**Latihan tambahan:**

1. Tuliskan keluaran sebelum program berhenti:

   ```python
   # SENGAJA-SALAH
   print("satu")
   print("dua")
   print(tiga)
   print("empat")
   ```

2. Program yang sama, tetapi baris 3 diganti `print("dua"`. Apa yang
   tercetak?
3. Urutkan baris berikut agar program mencetak `luas segitiga: 12.0`:
   `print("luas segitiga:", luas_segitiga)` · `tinggi = 4` · `alas = 6` ·
   `luas_segitiga = alas * tinggi / 2`.

*Jawaban:* (1) `satu` dan `dua`, lalu `NameError` di baris 4. (2) Tidak
ada keluaran; hanya `SyntaxError`. (3) `alas = 6`, `tinggi = 4` (dua
baris ini boleh tertukar), `luas_segitiga = alas * tinggi / 2`, lalu
`print`. Hasilnya `12.0` karena `/` selalu menghasilkan `float`.

**Cara memeriksa diri:** beri nomor setiap baris (komentar juga dihitung)
dan centang baris yang sudah dijalankan.

## R-PRINT — Keluaran, string literal, dan komentar (LO2)

**Ingat kembali:**

| Kode | Keluaran |
|---|---|
| `print("5 * 2")` | `5 * 2` (string literal, apa adanya) |
| `print(5 * 2)` | `10` (ekspresi, dihitung) |
| `print("Skor:", 5 * 2)` | `Skor: 10` (dua argumen, satu spasi) |
| `print()` | baris kosong |
| `# print("x")` | tidak ada (komentar) |

**Kesalahan yang paling sering:** menambahkan spasi sendiri sehingga ada
dua spasi (`print("Skor: ", 10)` → `Skor:  10`), atau menaruh ekspresi di
dalam tanda kutip.

**Latihan tambahan:** tulis satu baris `print` untuk setiap keluaran
berikut; baris kedua harus memakai ekspresi, bukan bilangan yang sudah
dihitung.

```text
Kelas 9A
Jumlah kursi: 32
```

*Jawaban:* `print("Kelas 9A")` dan `print("Jumlah kursi:", 4 * 8)` (ekspresi
lain yang bernilai 32 juga benar).

**Cara memeriksa diri:** bandingkan keluaran dengan keluaran yang diminta
**karakter demi karakter**, termasuk huruf besar, titik dua, dan spasi.

## R-ARITH — Operator, prioritas, dan konversi satuan (LO3)

**Ingat kembali:**

- `/` selalu `float`; `//` hasil bagi dibulatkan ke bawah (*floor*:
  `13 // 4` = `3` karena 13 / 4 = 3.25; bukan pembulatan ke terdekat);
  `%` sisa;
  `a == (a // b) * b + a % b`.
- Prioritas: kurung → `**` → minus di depan → `* / // %` → `+ -`;
  setingkat dikerjakan kiri ke kanan (kecuali `**`).
- **Konversi satuan dua arah.** Dari satuan **besar ke kecil**:
  **dikali** faktor. Dari satuan **kecil ke besar**: **dibagi** faktor
  yang sama. Balikkan operasinya, bukan faktornya.

| Arah | Contoh | Operasi |
|---|---|---|
| jam → detik | 2 jam | `2 * 3600` = `7200` |
| detik → jam | 7200 detik | `7200 / 3600` = `2.0` |
| kilogram → gram | 1,25 kg | `1.25 * 1000` = `1250.0` |
| gram → kilogram | 1250 gram | `1250 / 1000` = `1.25` |
| detik → jam penuh dan sisa detik | 7300 detik | `7300 // 3600` = `2`, `7300 % 3600` = `100` |

**Kesalahan yang paling sering:** membalik arah konversi (membagi padahal
seharusnya mengali), memakai `/` saat yang diminta jumlah utuh, dan
`a + b / 2` untuk rata-rata.

**Latihan tambahan:**

1. Hitung langkah demi langkah: (a) `5 + 12 // 5 * 3`
   (b) `(5 + 12) // 5 * 3` (c) `2 ** 2 ** 3` (d) `50 % 7 + 1`
2. 1 meter = 1000 milimeter. Tulis ekspresi Python untuk mengubah 3,5 m ke
   milimeter, lalu ekspresi untuk mengubah 3500 mm kembali ke meter.
   Tuliskan hasil yang dicetak Python untuk keduanya.
3. Sebuah tangki berisi 1000 liter dan setiap ember menampung 15 liter.
   Berapa ember penuh dan berapa liter tersisa?

*Jawaban:* (1a) `12 // 5` = `2`, `2 * 3` = `6`, `5 + 6` = `11`.
(1b) `17 // 5` = `3`, `3 * 3` = `9`. (1c) kanan dulu: `2 ** 8` = `256`.
(1d) `50 % 7` = `1`, lalu `2`. (2) `3.5 * 1000` → `3500.0`;
`3500 / 1000` → `3.5`. (3) `1000 // 15` = `66` ember, `1000 % 15` = `10`
liter; periksa `66 * 15 + 10 = 1000`.

**Cara memeriksa diri:** konversi bolak-balik harus kembali ke nilai
semula; untuk `//` dan `%`, periksa dengan `hasil * pembagi + sisa`.

## R-VAR — Variabel dan pemberian nilai (LO4)

**Ingat kembali:**

- `nama = ekspresi`: ruas kanan dihitung dulu dengan nilai **saat ini**,
  lalu disimpan; nilai lama diganti.
- W8 `k ← k + 1` = Python `k = k + 1`; `=` **bukan** perbandingan.
- Variabel menyimpan **hasil**, bukan rumus.

**Kesalahan yang paling sering:** membaca `=` sebagai persamaan,
mengira variabel lain ikut berubah, dan memakai variabel sebelum diberi
nilai.

**Latihan tambahan:** buat tabel penelusuran.

```python
m = 10
n = m - 4
m = m + n
n = m // n
print(m, n)
```

*Jawaban:*

| Baris | `m` | `n` |
|---|---|---|
| 1 | 10 | belum ada |
| 2 | 10 | 6 |
| 3 | 16 | 6 |
| 4 | 16 | 2 |

Keluaran `16 2`. Di baris 4, `16 // 6` = `2`.

**Cara memeriksa diri:** isi tabel **setelah** setiap baris; di setiap
baris, tandai variabel ruas kanan dengan nilainya **sebelum** baris itu.

## R-INPUT — Input dan konversi tipe (LO5)

**Ingat kembali:**

- `input()` membaca satu baris sebagai **teks**; di lab tanpa teks
  petunjuk.
- `"4" + "6"` = `"46"` (sambung teks). Konversi dulu: `int()` untuk
  bilangan bulat, `float()` bila domain mengizinkan desimal.
- Teks yang tidak sah → `ValueError`: `int("2.0")`, `int("dua")`,
  `float("2,0")`. Desimal Python memakai titik; jangan memakai pemisah
  ribuan.

**Kesalahan yang paling sering:** lupa konversi, memakai `int()` untuk
data yang boleh desimal, dan mengetik koma desimal.

**Latihan tambahan:**

1. Tentukan hasilnya atau `ValueError`: (a) `float("8")`
   (b) `int(" 8 ")` (c) `int("8.5")` (d) `float("0.05")`
   (e) `float("5.000")` (f) `int("5.000")`
2. Domain: "tinggi badan dalam meter, misalnya 1.62". `int()` atau
   `float()`?
3. Program `a = input()`, `b = input()`, `print(a * 2)` dengan input
   `7` dan `3`. Apa keluarannya, dan mengapa?

*Jawaban:* (1) (a) `8.0` (b) `8` (c) `ValueError` (d) `0.05` (e) `5.0`,
karena titik dibaca sebagai desimal, bukan pemisah ribuan (f) `ValueError`.
(2) `float()`. (3) `77`: `a` adalah teks `"7"`, dan teks dikali 2 berarti
teks itu diulang dua kali. `b` tidak dipakai.

**Cara memeriksa diri:** untuk setiap `input()`, tulis jenis nilai yang
dihasilkannya (`str`) dan jenis setelah konversi (`int`/`float`) di
sampingnya.

## R-ERROR — Membaca error dan awakutu (LO6)

**Ingat kembali:**

| Jenis | Penyebab khas | Kapan |
|---|---|---|
| `SyntaxError` | Kurung/kutip tidak lengkap, operator tanpa operand, koma hilang, spasi di awal baris | Sebelum program berjalan |
| `NameError` | Salah eja, huruf besar/kecil, dipakai sebelum diberi nilai, lupa kutip pada teks | Saat baris dijalankan |
| `ValueError` | Teks tidak dapat dikonversi dengan `int()`/`float()` | Saat baris dijalankan |

Baca **baris terakhir** pesan (jenis), lalu **nomor baris**. Untuk
`SyntaxError`, periksa juga baris sebelumnya. Perbaiki **satu** hal,
jalankan lagi.

**Kesalahan yang paling sering:** membaca pesan dari atas, mengubah banyak
hal sekaligus, dan berhenti setelah error hilang tanpa memeriksa keluaran
dengan kasus uji.

**Latihan tambahan:** program berikut dijalankan dengan input `3`.
Tentukan error yang muncul **pertama**, perbaiki, lalu tentukan error
**berikutnya** sampai program benar. Keluaran yang benar untuk input `3`
adalah `keliling: 12`.

```python
# SENGAJA-SALAH: latihan awakutu bertahap
sisi = int(input())
kel = 4 * Sisi
print("keliling:" kel)
```

*Jawaban:* (1) `SyntaxError` di baris 4 (koma hilang di antara dua
argumen); tidak ada baris yang dijalankan. Perbaiki menjadi
`print("keliling:", kel)`. (2) Jalankan lagi: `NameError` di baris 3
(`Sisi` dengan huruf besar). Perbaiki menjadi `sisi`. (3) Jalankan lagi:
`keliling: 12`. Periksa juga dengan kasus lain, misalnya `0` →
`keliling: 0`.

**Cara memeriksa diri:** catat untuk setiap putaran: jenis error, nomor
baris, dugaan, dan satu perbaikan yang kamu lakukan.
