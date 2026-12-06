---
lesson_id: mod-w09.les-04
practice_id: mod-w09.prac-04
module_id: mod-w09
content_version: "1.0"
title: "Membaca Error: SyntaxError, NameError, ValueError, dan Penelusuran Balik"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w09-error-01, comp-w09-program-01]
prerequisites: [mod-w09.les-03]
accessibility:
  diagrams:
    - id: dg-w09-07
      alt: "Anatomi penelusuran balik dengan tiga bagian berlabel."
      long_description: >
        Pesan error lima baris. Baris pertama "Traceback (most recent call
        last):" diberi label pembuka. Baris kedua berisi nama berkas dan
        "line 3" yang dilingkari dengan label nomor baris. Baris ketiga
        berisi salinan kode yang error dengan label baris kode. Baris
        keempat berisi tanda ^ dengan label penunjuk, ditandai "tidak
        selalu ada". Baris terakhir "NameError: name 'rerta' is not
        defined" dengan bagian NameError dilingkari dan diberi label jenis
        error, dibaca pertama.
    - id: dg-w09-08
      alt: "Siklus awakutu enam langkah."
      long_description: >
        Lingkaran enam langkah: 1 jalankan program; 2 baca jenis error di
        baris terakhir; 3 temukan nomor baris; 4 periksa baris itu dan
        baris sebelumnya, bentuk dugaan penyebab; 5 perbaiki satu hal;
        kembali ke 1. Jalan keluar dari lingkaran: tidak ada error dan
        keluaran sama dengan hasil hitungan manual.
  tables_with_core_data: ["Tabel tiga jenis error", "Tabel penyebab SyntaxError", "Tabel penyebab NameError", "Tabel kapan baris dijalankan", "Tabel miskonsepsi"]
  english_terms: [error, error message, traceback, SyntaxError, NameError, ValueError, line number, debugging, logic error, test case]
---

# Pelajaran 4 — Membaca Error: SyntaxError, NameError, ValueError, dan Penelusuran Balik

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Membaca **pesan error** Python: menemukan **jenis error** dan **nomor
   baris**.
2. Membedakan tiga jenis error utama W9 (**`SyntaxError`**,
   **`NameError`**, **`ValueError`**) berdasarkan penyebab dan **kapan**
   error itu terjadi.
3. Menentukan keluaran yang sudah muncul sebelum program berhenti.
4. Memperbaiki program secara sistematis, satu error setiap kali, dan
   mengenali **kesalahan logika** yang tidak menimbulkan pesan error.

## Mengapa ini penting?

Programmer berpengalaman pun membuat error setiap hari. Bedanya, mereka
**membaca** pesan error dan memakainya sebagai petunjuk, bukan
menghapus kode lalu menulis ulang secara acak. Pesan error memberi tahu
**apa** jenis masalahnya dan **di mana** masalah itu ditemukan. Pada lab
aktivitas 3 kamu akan memperbaiki program yang sengaja dibuat salah, dan
nilai lab dihitung dari hasil test, bukan dari apakah kamu pernah
mendapat error.

## 1. Tiga jenis error utama W9

| Jenis | Arti | Kapan ditemukan | Baris lain yang sudah dijalankan |
|---|---|---|---|
| `SyntaxError` | Penulisan melanggar **aturan tata bahasa** Python | **Sebelum** program dijalankan, saat interpreter memeriksa seluruh kode | **Tidak ada**; tidak ada keluaran apa pun |
| `NameError` | Sebuah **nama** dipakai tetapi tidak dikenal (belum diberi nilai atau salah eja) | **Saat** baris itu dijalankan | Semua baris di atasnya |
| `ValueError` | Sebuah **nilai** jenisnya tepat tetapi **isinya** tidak dapat diproses, misalnya teks yang tidak dapat dikonversi ke bilangan | **Saat** baris itu dijalankan | Semua baris di atasnya |

Kolom terakhir adalah kunci yang sering terlupa. Pada `NameError` dan
`ValueError`, program **sudah berjalan** sampai baris error, sehingga
keluaran dari baris-baris sebelumnya sudah muncul dan input untuk
baris-baris sebelumnya sudah dibaca. Pada `SyntaxError`, program **tidak
pernah mulai**.

## 2. Anatomi penelusuran balik

*Deskripsi diagram dg-w09-07:* penelusuran balik dengan label pembuka,
nomor baris, baris kode, penunjuk `^` (tidak selalu ada), dan jenis error
di baris terakhir.

Ketika program berhenti karena error saat dijalankan, Python menampilkan
**penelusuran balik** (*traceback*):

```text
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    print(rerta)
          ^^^^^
NameError: name 'rerta' is not defined
```

Baca dengan urutan ini:

1. **Baris terakhir dulu.** Sebelum titik dua: **jenis error**
   (`NameError`). Sesudahnya: keterangan (`name 'rerta' is not defined`,
   artinya nama `rerta` tidak dikenal).
2. **Nomor baris**: `line 3`. Masalahnya ditemukan di baris 3 berkasmu.
   Hitung baris dari 1, **termasuk** baris komentar dan baris kosong.
3. **Baris kode** di bawahnya adalah salinan baris 3, membantumu
   menemukannya tanpa menghitung.
4. Tanda `^` (bila ada) menunjuk bagian baris yang bermasalah.

Baris `in <module>` berarti error terjadi di bagian utama program; di W9
selalu begitu. Kata-kata pembuka "most recent call last" baru bermakna
setelah kamu belajar fungsi buatan sendiri.

> Tampilan pesan error berbeda sedikit antarversi Python. Versi yang
> lebih baru menambahkan tanda `^` dan kadang kalimat saran tambahan,
> misalnya menyarankan nama lain yang mirip. Saran itu berguna, tetapi
> **yang dinilai di W9 hanya jenis error dan nomor baris**, karena hanya
> keduanya yang sama di semua versi.

### Bentuk pesan `SyntaxError`

`SyntaxError` ditemukan sebelum program berjalan, jadi bentuk pesannya
**tanpa** baris pembuka "Traceback":

```text
  File "program.py", line 2
    print("pagi)
          ^
SyntaxError: unterminated string literal (detected at line 2)
```

Cara membacanya sama: jenis error di baris terakhir, nomor baris di baris
`File ...`. Keterangan ini berarti "string tidak ditutup".

## 3. `SyntaxError`: penulisan tidak sah

| Penyebab | Contoh kode | Perbaikan |
|---|---|---|
| Tanda kurung tidak ditutup | `print("siap"` | `print("siap")` |
| Tanda kurung tutup berlebih | `print("siap"))` | `print("siap")` |
| Tanda kutip tidak ditutup | `print("pagi)` | `print("pagi")` |
| Operator tanpa operand | `y = x +` | `y = x + 2` |
| Dua argumen tanpa koma | `print("nilai" x)` | `print("nilai", x)` |
| Bilangan di ruas kiri | `10 = x` | `x = 10` |
| Spasi di awal baris | baris diawali spasi, misalnya `  y = 4` | Hapus spasi di awal baris |

Spasi di awal baris menimbulkan `IndentationError`, yaitu **jenis khusus
`SyntaxError`**. Di W9 setiap baris program harus dimulai di kolom paling
kiri. (Spasi di awal baris akan punya arti khusus di minggu-minggu
berikutnya.)

### Nomor baris `SyntaxError` dan baris sebelumnya

Interpreter melaporkan baris tempat ia **menyadari** penulisan tidak sah.
Untuk tanda kurung yang tidak ditutup, Python 3.10 ke atas biasanya
melaporkan baris tempat kurung **dibuka**. Namun untuk sebagian kesalahan,
Python baru menyadarinya **di baris berikutnya**, karena baris yang salah
"kelihatan belum selesai" dan Python menunggu lanjutannya. Kebiasaan
yang aman:

> Bila baris yang dilaporkan `SyntaxError` tampak benar, periksa **baris
> sebelumnya**, terutama tanda kurung dan tanda kutip.

## 4. `NameError`: nama tidak dikenal

| Penyebab | Contoh | Penjelasan |
|---|---|---|
| Salah eja | `diskon = 9000` lalu `print(dikson)` | `dikson` dan `diskon` nama berbeda |
| Huruf besar/kecil berbeda | `nilai = 5` lalu `print(Nilai)` | Python membedakan `N` dan `n` |
| Dipakai sebelum diberi nilai | `print(poin)` di atas `poin = 10` | Baris dijalankan berurutan |
| Lupa tanda kutip pada teks | `print(halo)` | Tanpa kutip, `halo` dianggap nama variabel |
| Nama fungsi salah tulis | `Print("x")` atau `prnt("x")` | Fungsi juga dikenali lewat namanya |

Penyebab keempat menarik: `print(halo)` **bukan** `SyntaxError`, karena
penulisannya sah (memanggil `print` dengan argumen berupa nama). Masalahnya
baru ketahuan saat baris itu dijalankan dan Python mencari variabel
bernama `halo`.

## 5. `ValueError`: isi nilai tidak dapat diproses

Di W9 `ValueError` hampir selalu berasal dari **konversi tipe** yang gagal
(pelajaran 3):

```text
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    umur = int(input())
ValueError: invalid literal for int() with base 10: '17 tahun'
```

Keterangannya berarti: teks `'17 tahun'` bukan penulisan bilangan bulat
yang sah ("base 10" artinya bilangan desimal biasa, basis 10, seperti di
W6). Ada dua kemungkinan penyebab, dan kamu harus menentukan yang mana:

| Penyebab | Contoh | Yang diperbaiki |
|---|---|---|
| Fungsi konversi tidak cocok dengan domain input | Domain berat boleh `2.5`, tetapi kode memakai `int()` | **Kode**: ganti dengan `float()` |
| Input di luar domain yang ditentukan | Soal meminta umur berupa bilangan bulat, pengguna mengetik `17 tahun` | **Input**; kodenya sudah benar |

Di lab, data test selalu berada di dalam domain yang ditulis di
spesifikasi. Jadi bila lab menampilkan `ValueError`, periksa dulu fungsi
konversi di kodemu.

### Error lain yang mungkin kamu temui

Dua jenis berikut tidak menjadi fokus penilaian W9, tetapi mungkin muncul
saat kamu berlatih:

| Jenis | Contoh penyebab di W9 | Arti singkat |
|---|---|---|
| `ZeroDivisionError` | `total / 0` | Pembagian dengan nol (pelajaran 2) |
| `TypeError` | `"Total: " + 5` | Operasi tidak dapat dilakukan untuk jenis nilai itu; di sini teks disambung dengan bilangan. Gunakan `print("Total:", 5)` |

## 6. Kesalahan logika: program berjalan, hasil salah

**Kesalahan logika** (*logic error*) tidak menimbulkan pesan error sama
sekali. Program berjalan sampai selesai, tetapi keluarannya tidak sesuai
yang diminta. Contoh dari pelajaran sebelumnya:

| Kode | Masalah | Gejala |
|---|---|---|
| `print(a + b)` dengan `a`, `b` hasil `input()` | Lupa konversi | `12` dan `5` menghasilkan `125` |
| `rata = a + b / 2` | Kurang tanda kurung | Hasil terlalu besar |
| `rak = buku / 25` padahal yang diminta rak penuh | Salah operator | Hasil `float` dan tidak bulat |

Satu-satunya cara menemukan kesalahan logika adalah **membandingkan
keluaran dengan hasil yang kamu hitung sendiri** untuk beberapa
**kasus uji** (*test case*), yaitu pasangan input dan keluaran yang
diharapkan. Pilih kasus uji yang beragam: bilangan biasa, nol, bilangan
desimal bila domainnya mengizinkan, dan kasus "kecil" seperti pembagi
yang lebih besar daripada yang dibagi.

Program yang lolos **satu** kasus uji belum tentu benar. Program yang
memakai `int()` untuk data berat lolos untuk input `3`, tetapi gagal untuk
input `2.5`. Itulah sebabnya lab memakai beberapa test, sebagian
tersembunyi.

## 7. Awakutu (debugging) secara sistematis

*Deskripsi diagram dg-w09-08:* siklus jalankan → baca jenis error → temukan
nomor baris → periksa baris itu dan baris sebelumnya → perbaiki satu hal
→ jalankan lagi; keluar bila tidak ada error dan keluaran sama dengan
hitungan manual.

**Awakutu (debugging)** adalah proses menemukan dan memperbaiki kesalahan.
Python hanya melaporkan **error pertama** yang ditemukannya. Setelah
error itu diperbaiki, error berikutnya (bila ada) baru akan terlihat.
Karena itu:

1. Jalankan program.
2. Baca **jenis error** di baris terakhir pesan.
3. Temukan **nomor baris**.
4. Periksa baris itu (dan baris sebelumnya untuk `SyntaxError`). Bentuk
   **dugaan** penyebab berdasarkan jenis error: `SyntaxError` → periksa
   kurung, kutip, koma, operator; `NameError` → periksa ejaan dan urutan
   baris; `ValueError` → periksa fungsi konversi dan domain input.
5. Perbaiki **satu** hal saja.
6. Jalankan lagi. Ulangi sampai tidak ada error, lalu periksa
   **keluaran** dengan kasus uji yang kamu hitung sendiri.

Memperbaiki satu hal setiap kali membuatmu tahu **perbaikan mana** yang
berhasil. Mengubah banyak hal sekaligus sering menambah error baru.

## 8. Contoh terbimbing

**Soal:** Program berikut seharusnya membaca saldo awal, setoran per
minggu, dan jumlah minggu (semuanya bilangan bulat), lalu menampilkan
`saldo akhir: ...`. Untuk input `50000`, `10000`, `4`, keluaran yang
diharapkan `saldo akhir: 90000` (50.000 + 10.000 × 4 = 90.000).

```python
# SENGAJA-SALAH: dua kesalahan untuk contoh awakutu
saldo_awal = int(input())
setoran = int(input())
minggu = int(input())
saldo_akhir = saldo_awal + setoran * Minggu
print("saldo akhir:, saldo_akhir)
```

**Putaran 1.** Program dijalankan dan langsung muncul:

```text
  File "program.py", line 6
    print("saldo akhir:, saldo_akhir)
          ^
SyntaxError: unterminated string literal (detected at line 6)
```

- Jenis: `SyntaxError`, baris 6. Tidak ada input yang dibaca dan tidak ada
  keluaran, karena program belum mulai berjalan.
- Dugaan: string `"saldo akhir:` tidak ditutup; kutip penutup hilang
  sehingga sisa baris ikut dianggap teks.
- Perbaikan satu hal: `print("saldo akhir:", saldo_akhir)`.

**Putaran 2.** Program dijalankan lagi dengan input `50000`, `10000`, `4`:

```text
Traceback (most recent call last):
  File "program.py", line 5, in <module>
    saldo_akhir = saldo_awal + setoran * Minggu
                                         ^^^^^^
NameError: name 'Minggu' is not defined
```

- Jenis: `NameError`, baris 5. Kali ini baris 2–4 **sudah dijalankan**:
  ketiga input sudah dibaca. Python versi baru mungkin menambahkan
  saran nama yang mirip; kita tetap memakai jenis dan nomor baris.
- Dugaan: variabel dibuat dengan nama `minggu` (huruf kecil) di baris 4,
  tetapi dipakai sebagai `Minggu`.
- Perbaikan: ganti `Minggu` menjadi `minggu`.

**Putaran 3.** Program berjalan tanpa error:

```text
saldo akhir: 90000
```

Bandingkan dengan hitungan manual: 90.000. Sama. Uji juga kasus lain,
misalnya `0`, `2500`, `10` → harus `saldo akhir: 25000`.

**Putaran tambahan: `ValueError` dari input.** Seorang pengguna mengetik
saldo awal `50.000` (cara menulis W5). Programnya berhenti:

```text
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    saldo_awal = int(input())
ValueError: invalid literal for int() with base 10: '50.000'
```

Kodenya sudah benar untuk domain "bilangan bulat tanpa pemisah ribuan".
Yang harus diperbaiki adalah **input**: ketik `50000`.

Program yang sudah diperbaiki:

```python
# Saldo tabungan setelah beberapa minggu
saldo_awal = int(input())
setoran = int(input())
minggu = int(input())
saldo_akhir = saldo_awal + setoran * minggu
print("saldo akhir:", saldo_akhir)
```

## 9. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Pesan error berarti programku gagal total dan harus ditulis ulang" | Pesan error adalah petunjuk: jenis dan nomor baris |
| "Baca pesan error dari atas" | Mulai dari **baris terakhir** (jenis error), lalu nomor baris |
| "Nomor baris selalu tepat di baris yang salah" | Untuk `SyntaxError`, kesalahan kadang ada di **baris sebelumnya** |
| "Bila ada `NameError` di baris 5, tidak ada yang dijalankan" | Baris 1–4 sudah dijalankan; keluaran dan input-nya sudah terjadi |
| "Bila ada `SyntaxError` di baris 5, baris 1–4 sudah dijalankan" | Tidak ada baris yang dijalankan sama sekali |
| "Python melaporkan semua error sekaligus" | Hanya error **pertama**; perbaiki satu, jalankan lagi |
| "Tidak ada error berarti program benar" | Kesalahan logika tidak menimbulkan pesan error; bandingkan dengan kasus uji |
| "`print(halo)` adalah `SyntaxError`" | Penulisannya sah; ini `NameError` karena `halo` dianggap nama variabel |

## 10. Latihan terbimbing (`mod-w09.prac-04`, tidak dinilai)

1. Untuk setiap baris kode berikut, tentukan jenis error (`SyntaxError`,
   `NameError`, `ValueError`) bila baris itu berada di program yang
   sebelumnya sudah berisi `jarak = 12`:
   (a) `print(Jarak)` (b) `print("jarak" jarak)` (c) `waktu = float("1,5")`
   (d) `print(jarak * 2` (e) `print(jaral)` (f) `n = int("dua belas")`
2. Program berikut dijalankan dengan input `8`. Tuliskan seluruh
   keluaran yang muncul **sebelum** pesan error, lalu jenis error dan
   nomor barisnya.

   ```python
   # SENGAJA-SALAH: latihan membaca urutan
   n = int(input())
   print("n:", n)
   print("kuadrat:", n ** 2)
   print("kubik:", n ** 3, satuan)
   print("tamat")
   ```

3. Program yang sama dengan nomor 2, tetapi baris 5 diganti menjadi
   `print("kubik:", n ** 3`. Apa keluarannya sekarang? Jelaskan
   perbedaannya dengan nomor 2.
4. Program berikut **tidak** menampilkan error, tetapi untuk input `7`
   dan `8` keluarannya `11.0`, padahal rata-rata 7 dan 8 adalah 7,5.
   Jenis kesalahan apa ini? Perbaiki.

   ```python
   a = int(input())
   b = int(input())
   print("rata-rata:", a + b / 2)
   ```

## 11. Cek pemahaman (tidak dinilai)

- Mengapa `SyntaxError` di baris terakhir program membuat baris pertama
  pun tidak dijalankan, sedangkan `NameError` di baris terakhir tidak?
- Temanmu memperbaiki tiga hal sekaligus lalu programnya menampilkan
  error baru. Saran apa yang kamu berikan?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `NameError` (huruf `J` besar) (b) `SyntaxError` (tidak ada koma di
   antara dua argumen) (c) `ValueError` (koma desimal) (d) `SyntaxError`
   (kurung tidak ditutup) (e) `NameError` (salah eja) (f) `ValueError`.
2. Keluaran sebelum error:

   ```text
   n: 8
   kuadrat: 64
   ```

   Lalu `NameError` di baris 5 (`satuan` belum pernah diberi nilai).
   Baris 6 tidak dijalankan.
3. Tidak ada keluaran sama sekali dan input tidak dibaca; yang muncul
   hanya `SyntaxError`. Karena penulisannya tidak sah, interpreter
   menolak seluruh program sebelum baris 2 dijalankan. Nomor baris yang
   dilaporkan Python 3.10 ke atas adalah baris 5 (tempat kurung dibuka).
4. Kesalahan logika: `/` dihitung lebih dulu daripada `+`, jadi yang
   dihitung `7 + 8 / 2 = 7 + 4.0 = 11.0`. Perbaikan:
   `print("rata-rata:", (a + b) / 2)`, keluaran `rata-rata: 7.5`.

Cek pemahaman: (1) `SyntaxError` ditemukan saat interpreter memeriksa
seluruh kode **sebelum** menjalankan; `NameError` baru ditemukan saat
baris itu dijalankan, jadi baris sebelumnya sudah berjalan. (2) Kembalikan
ke versi sebelumnya, lalu perbaiki **satu** hal dan jalankan lagi, agar
tahu perubahan mana yang menimbulkan error baru.

## Ringkasan

- Baca pesan error dari **baris terakhir** (jenis), lalu **nomor baris**.
- `SyntaxError`: penulisan tidak sah; ditemukan sebelum program berjalan;
  tidak ada keluaran. Periksa juga baris sebelumnya.
- `NameError`: nama tidak dikenal saat baris dijalankan (salah eja, huruf
  besar/kecil, belum diberi nilai, lupa kutip).
- `ValueError`: konversi teks gagal; periksa fungsi konversi dan domain
  input.
- Kesalahan logika tidak menimbulkan pesan; temukan dengan kasus uji.
- Awakutu: satu perbaikan, jalankan lagi, ulangi.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Galat (error) | error | Kesalahan yang membuat program ditolak atau berhenti |
| Pesan error | error message | Teks dari Python yang menyebut jenis error dan lokasinya |
| Penelusuran balik | traceback | Pesan error lengkap yang menunjukkan berkas, nomor baris, dan jenis error |
| Nomor baris | line number | Urutan baris dalam berkas, dihitung dari 1 termasuk komentar dan baris kosong |
| Kesalahan logika | logic error | Program berjalan tanpa pesan error tetapi hasilnya salah |
| Kasus uji | test case | Pasangan input dan keluaran yang diharapkan untuk memeriksa program |
| Awakutu (debugging) | debugging | Proses menemukan dan memperbaiki kesalahan program |
| Program | program | Algoritma yang ditulis dalam bahasa pemrograman agar dapat dijalankan komputer |
