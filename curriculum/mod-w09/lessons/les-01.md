---
lesson_id: mod-w09.les-01
practice_id: mod-w09.prac-01
module_id: mod-w09
content_version: "1.0"
title: "Program Pertama: Interpreter, print, String, dan Komentar"
language: id
duration_minutes: 40        # materi 28 + latihan terbimbing 12
competencies: [comp-w09-program-01, comp-w09-print-01]
prerequisites: [mod-w08]
accessibility:
  diagrams:
    - id: dg-w09-01
      alt: "Alur dari kode sumber ke keluaran melalui interpreter."
      long_description: >
        Kotak kiri berlabel kode sumber berisi tiga baris program bernomor
        1, 2, 3. Panah ke kotak tengah berlabel penerjemah (interpreter)
        dengan tulisan "baca dan jalankan satu baris, lalu baris
        berikutnya". Panah ke kotak kanan berlabel keluaran yang berisi
        teks hasil print, muncul berurutan sesuai nomor baris.
    - id: dg-w09-02
      alt: "Program berhenti di baris yang error."
      long_description: >
        Empat baris program bernomor 1 sampai 4. Baris 1 dan 2 bertanda
        centang (sudah dijalankan, keluarannya muncul). Baris 3 bertanda
        silang (error, program berhenti di sini). Baris 4 berwarna abu-abu
        dengan tulisan "tidak pernah dijalankan".
  tables_with_core_data: ["Tabel algoritma W8 ke program W9", "Tabel string literal vs ekspresi", "Tabel aturan print", "Tabel miskonsepsi"]
  english_terms: [program, source code, interpreter, statement, function call, argument, string, expression, comment, output, built-in function]
---

# Pelajaran 1 — Program Pertama: Interpreter, print, String, dan Komentar

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Menjelaskan apa itu **program**, **kode sumber**, dan **penerjemah
   (interpreter)**, serta bagaimana interpreter menjalankan program
   **baris demi baris dari atas ke bawah**.
2. Memperkirakan keluaran program dan menentukan baris mana yang sudah
   dijalankan ketika program berhenti karena error.
3. Menulis keluaran dengan `print`, termasuk `print` dengan beberapa
   argumen dan `print()` kosong.
4. Membedakan **string literal** (teks di antara tanda kutip) dari
   **ekspresi** (sesuatu yang dihitung).
5. Memakai **komentar** `#` untuk menjelaskan kode tanpa mengubah
   perilakunya.

## Mengapa ini penting?

Di W7 kamu menulis langkah yang jelas. Di W8 kamu menuliskannya dengan
notasi langkah (`←`) dan flowchart. Langkah-langkah itu masih dibaca
**manusia**. Mulai minggu ini langkah yang sama ditulis dalam bahasa yang
dapat dijalankan **komputer**, yaitu Python.

Komputer tidak menebak maksud. Ia mengerjakan **persis** apa yang tertulis,
dalam urutan yang tertulis. Kemampuan membaca program "seperti komputer"
(baris per baris, tanpa menebak) adalah dasar semua materi pemrograman
berikutnya, termasuk membaca error di pelajaran 4.

## 1. Dari algoritma ke program

**Algoritma** (W8) adalah urutan langkah yang jelas dan berhenti.
**Program** adalah algoritma yang ditulis dalam **bahasa pemrograman**
sehingga dapat dijalankan komputer.

| Aspek | Algoritma W8 | Program Python W9 |
|---|---|---|
| Pembaca | Manusia | Komputer (melalui interpreter) |
| Penulisan | Notasi langkah, flowchart | Kode sumber dengan aturan tata bahasa ketat |
| Pemberian nilai | `x ← 5` | `x = 5` (pelajaran 3) |
| Menampilkan hasil | "Output: x" | `print(x)` |
| Bila ada salah tulis | Pembaca biasanya masih paham | Program **berhenti** dengan pesan error |

Teks program yang kamu tulis disebut **kode sumber** (*source code*).
Kode sumber Python biasanya disimpan dalam berkas berakhiran `.py`.

## 2. Interpreter: menjalankan baris demi baris

*Deskripsi diagram dg-w09-01:* kode sumber → penerjemah (interpreter) →
keluaran yang muncul berurutan.

Python dijalankan oleh program lain bernama **penerjemah (interpreter)**.
Interpreter:

1. membaca seluruh kode sumber dan memeriksa apakah penulisannya sah
   menurut aturan bahasa Python;
2. bila sah, menjalankan **pernyataan** (*statement*) pertama, lalu yang
   kedua, dan seterusnya **dari atas ke bawah**;
3. **selesai** setelah pernyataan terakhir dijalankan, atau **berhenti
   lebih awal** bila menemukan error saat menjalankan sebuah baris.

Dalam W9 setiap pernyataan ditulis di satu baris, jadi "pernyataan
berikutnya" sama dengan "baris berikutnya". Baris kosong dan baris yang
hanya berisi komentar dilewati.

```python
print("Selamat pagi")
print("Hari ini belajar Python")
print("Sampai jumpa")
```

Keluaran:

```text
Selamat pagi
Hari ini belajar Python
Sampai jumpa
```

Urutan keluaran **selalu** mengikuti urutan baris yang dijalankan. Bila
baris 1 dan baris 3 ditukar, keluarannya juga tertukar. Komputer tidak
"menyusun ulang supaya masuk akal".

### Program yang berhenti di tengah jalan

*Deskripsi diagram dg-w09-02:* baris 1–2 sudah dijalankan, baris 3 error,
baris 4 tidak pernah dijalankan.

Bila sebuah baris menimbulkan error **saat dijalankan**, interpreter
berhenti di baris itu. Baris-baris **sebelumnya sudah dijalankan**
(keluarannya sudah muncul). Baris-baris **sesudahnya tidak pernah
dijalankan**.

```python
# SENGAJA-SALAH: baris 3 memakai nama yang tidak pernah dibuat
print("Langkah satu")
print("Langkah dua")
print(jumlah_siswa)
print("Langkah empat")
```

Perhatikan bahwa baris komentar `# SENGAJA-SALAH ...` adalah baris 1,
sehingga `print(jumlah_siswa)` berada di **baris 4** berkas. Keluarannya:

```text
Langkah satu
Langkah dua
Traceback (most recent call last):
  File "program.py", line 4, in <module>
    print(jumlah_siswa)
NameError: name 'jumlah_siswa' is not defined
```

- "Langkah satu" dan "Langkah dua" **muncul** karena baris 2 dan 3 sudah
  dijalankan sebelum error.
- "Langkah empat" **tidak muncul** karena baris 5 tidak pernah dijalankan.
- Pesan error menyebut **nomor baris** (`line 4`) dan **jenis error**
  (`NameError`). Cara membacanya dibahas lengkap di pelajaran 4.

> Catatan: tampilan pesan error dapat sedikit berbeda antarversi Python
> (misalnya ada tanda `^` di bawah kode atau kalimat saran tambahan).
> Yang selalu sama dan yang dinilai di modul ini hanya **jenis error** dan
> **nomor baris**.

Ada satu pengecualian penting: bila penulisan program **tidak sah**
(misalnya tanda kurung tidak ditutup), interpreter sudah menolaknya di
langkah 1, sebelum satu baris pun dijalankan. Akibatnya **tidak ada
keluaran sama sekali** selain pesan `SyntaxError`. Perbedaan ini dibahas
di pelajaran 4.

## 3. Fungsi `print`

`print` adalah **fungsi bawaan** (*built-in function*): perintah yang sudah
disediakan Python. Cara memakainya disebut **pemanggilan fungsi**: nama
fungsi, tanda kurung buka, nilai yang diberikan, tanda kurung tutup.

```text
print( nilai )
  │      │
  │      └─ argumen: nilai yang akan ditampilkan
  └──────── nama fungsi
```

Nilai di dalam tanda kurung disebut **argumen**. `print` menampilkan
argumennya, lalu **pindah ke baris baru**. Jadi setiap pemanggilan `print`
menghasilkan satu baris keluaran.

### Aturan `print` yang dipakai di W9

| Bentuk | Yang ditampilkan | Contoh | Keluaran |
|---|---|---|---|
| Satu argumen | Nilai argumen | `print("Apel")` | `Apel` |
| Beberapa argumen dipisah koma | Semua nilai, **dipisah satu spasi** | `print("Harga", 4000)` | `Harga 4000` |
| Tanpa argumen | Baris kosong | `print()` | (baris kosong) |
| Argumen berupa ekspresi | **Hasil** hitungan | `print(6 * 7)` | `42` |

Spasi pemisah pada `print` dengan beberapa argumen ditambahkan **oleh
Python**, bukan oleh kamu. Perhatikan contoh ini:

```python
print("Total:", 15)
print("Total: ", 15)
print("Total:" , 15)
```

Keluaran:

```text
Total: 15
Total:  15
Total: 15
```

- Baris 1: teks `Total:` lalu satu spasi dari Python lalu `15`.
- Baris 2: string sudah berakhir dengan spasi, **ditambah** satu spasi dari
  Python, sehingga ada **dua** spasi.
- Baris 3: spasi sebelum koma di **kode** tidak berpengaruh pada
  keluaran; yang menentukan hanyalah isi string di antara tanda kutip.

Detail kecil seperti ini penting di lab: pemeriksa otomatis membandingkan
keluaranmu baris per baris dengan keluaran yang diharapkan.

## 4. String literal dan ekspresi

**Teks (string)** adalah urutan karakter, ditulis di antara tanda kutip
dua `"..."` atau tanda kutip satu `'...'`. Teks yang ditulis langsung di
kode seperti ini disebut **string literal**. Tanda kutip **tidak ikut
ditampilkan**; ia hanya memberi tahu Python di mana teks dimulai dan
berakhir.

**Ekspresi** adalah bagian kode yang **dihitung** menjadi sebuah nilai,
misalnya `8 + 4` atau `3 * 5`. Ketika ekspresi menjadi argumen `print`,
Python **menghitung dulu**, lalu menampilkan **hasilnya**.

| Kode | Jenis argumen | Keluaran | Alasan |
|---|---|---|---|
| `print("8 + 4")` | String literal | `8 + 4` | Di dalam tanda kutip: teks apa adanya |
| `print(8 + 4)` | Ekspresi | `12` | Tanpa tanda kutip: dihitung |
| `print("8" + "4")` | Ekspresi dengan dua string | `84` | `+` pada dua teks **menyambung** teks |
| `print("Hasil", 8 + 4)` | String dan ekspresi | `Hasil 12` | Teks apa adanya, ekspresi dihitung, dipisah spasi |

Baris ketiga tabel menunjukkan hal yang akan sering muncul lagi di
pelajaran 3: `+` pada dua **teks** tidak menjumlah, melainkan
**menyambung** (*concatenation*). `"8" + "4"` menghasilkan teks `84`, bukan
bilangan 12.

### Kapan memakai kutip satu atau kutip dua?

Keduanya sama. Pilih yang memudahkan:

```python
print("Ini hari Jum'at")
print('Ia berkata "siap"')
```

Keluaran:

```text
Ini hari Jum'at
Ia berkata "siap"
```

Kutip pembuka dan penutup **harus sama** jenisnya dan **harus ada
pasangannya**. String yang tidak ditutup menghasilkan `SyntaxError`.

## 5. Komentar

**Komentar** dimulai dengan tanda `#` dan berlangsung sampai akhir baris.
Interpreter **mengabaikan** komentar sepenuhnya: komentar tidak dijalankan
dan tidak menghasilkan keluaran. Komentar ditulis untuk **manusia** yang
membaca kode, termasuk dirimu sendiri seminggu kemudian.

```python
# Program menampilkan jadwal piket
print("Senin: Dewi")    # komentar boleh di akhir baris
# print("Selasa: Bayu")
print("Rabu: Sari")
```

Keluaran:

```text
Senin: Dewi
Rabu: Sari
```

Baris 3 diawali `#`, jadi seluruh baris itu komentar dan `print` di
dalamnya **tidak dijalankan**. Mengubah baris kode menjadi komentar
seperti ini disebut "mengomentari" baris, cara yang sering dipakai untuk
menonaktifkan sementara sebuah baris saat mencari kesalahan.

Satu pengecualian: `#` **di dalam string** bukan komentar. `print("No #5")`
menampilkan `No #5`.

Komentar yang baik menjelaskan **mengapa** atau **apa tujuan** bagian kode,
bukan mengulang apa yang sudah jelas.

| Komentar kurang membantu | Komentar membantu |
|---|---|
| `# print teks` | `# Judul laporan, harus baris pertama keluaran` |

## 6. Contoh terbimbing

**Soal:** Tulis program yang menampilkan kartu nama tiga baris:

```text
Nama: Raka
Kelas: 9B
Hobi: catur
```

lalu tambahkan baris keempat yang menampilkan hasil hitungan "jumlah hari
dalam 3 minggu" dengan teks `Hari:` di depannya.

**Penyelesaian langkah demi langkah:**

1. Setiap baris keluaran = satu pemanggilan `print`. Kita perlu empat
   `print`.
2. Tiga baris pertama berupa teks tetap → string literal.
3. Baris keempat berisi teks **dan** hasil hitungan → dua argumen: string
   literal `"Hari:"` dan ekspresi `3 * 7`. Python menambahkan satu spasi
   di antaranya.

```python
# Kartu nama sederhana
print("Nama: Raka")
print("Kelas: 9B")
print("Hobi: catur")
print("Hari:", 3 * 7)
```

Keluaran:

```text
Nama: Raka
Kelas: 9B
Hobi: catur
Hari: 21
```

**Periksa diri:** bila baris terakhir ditulis `print("Hari: 3 * 7")`,
keluarannya `Hari: 3 * 7`, karena seluruh argumen berada di dalam tanda
kutip sehingga tidak dihitung.

## 7. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Komputer menjalankan baris yang paling penting dulu" | Interpreter menjalankan baris **berurutan dari atas** |
| "Bila baris 5 error, tidak ada keluaran sama sekali" | Baris 1–4 sudah dijalankan; keluarannya sudah muncul (kecuali `SyntaxError`, yang menghentikan program sebelum baris mana pun dijalankan) |
| "Tanda kutip ikut tercetak" | Tanda kutip hanya menandai awal dan akhir string |
| "`print("6 + 1")` menampilkan 7" | Di dalam kutip berarti teks apa adanya: `6 + 1` |
| "Koma di `print("A", "B")` ikut tercetak" | Koma memisah argumen; keluarannya `A B` |
| "Komentar dijalankan tetapi tidak ditampilkan" | Komentar **diabaikan** seluruhnya oleh interpreter |
| "`Print` sama dengan `print`" | Python membedakan huruf besar dan kecil; `Print` menimbulkan `NameError` |

## 8. Latihan terbimbing (`mod-w09.prac-01`, tidak dinilai)

1. Tuliskan keluaran program berikut **tanpa menjalankannya**:

   ```python
   print("Pagi")
   # print("Siang")
   print("Sore", "hari")
   print()
   print("Malam")
   ```

2. Apa perbedaan keluaran `print(10 - 4)` dan `print("10 - 4")`? Jelaskan
   dengan istilah *string literal* dan *ekspresi*.
3. Program berikut berhenti dengan `NameError` di baris 3. Tuliskan
   seluruh keluaran yang **sudah muncul** sebelum pesan error.

   ```python
   # SENGAJA-SALAH: nama menu belum pernah dibuat
   print("Pesanan diterima")
   print(menu)
   print("Terima kasih")
   ```

4. Tulis program yang menampilkan persis dua baris berikut (perhatikan
   spasinya):

   ```text
   Panjang 12 meter
   Luas: 48
   ```

   Baris kedua harus memakai ekspresi `12 * 4`, bukan menulis `48`
   langsung.
5. Mana yang komentar, mana yang bukan? (a) `# halo` (b) `print("# halo")`
   (c) `print(5)  # lima`

## 9. Cek pemahaman (tidak dinilai)

- Mengapa urutan baris dalam program penting, padahal dalam daftar belanja
  urutan sering tidak penting?
- Kalau sebuah program tidak menampilkan apa pun dan hanya menampilkan
  `SyntaxError`, apa artinya tentang baris-baris yang benar di atasnya?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. Keluaran:

   ```text
   Pagi
   Sore hari

   Malam
   ```

   Baris 2 komentar (tidak dijalankan); `print("Sore", "hari")` memisah dua
   argumen dengan satu spasi; `print()` menghasilkan baris kosong.
2. `print(10 - 4)` menampilkan `6` karena `10 - 4` ekspresi yang dihitung.
   `print("10 - 4")` menampilkan `10 - 4` karena argumennya string literal.
3. Hanya `Pesanan diterima`. Baris 1 komentar, baris 2 menampilkan
   `Pesanan diterima`, baris 3 error, baris 4 tidak pernah dijalankan.
4. Salah satu jawaban benar:

   ```python
   print("Panjang", 12, "meter")
   print("Luas:", 12 * 4)
   ```

   `print("Panjang 12 meter")` untuk baris pertama juga benar.
5. (a) komentar; (b) bukan, `#` berada di dalam string sehingga tercetak
   `# halo`; (c) `print(5)` dijalankan, bagian `# lima` komentar.

Cek pemahaman: (1) interpreter menjalankan baris berurutan, dan baris
sesudahnya sering memakai hasil baris sebelumnya; mengubah urutan mengubah
keluaran atau membuat program error. (2) Penulisan program ditolak sebelum
dijalankan, jadi baris yang benar pun **belum dijalankan**.

## Ringkasan

- **Program** = algoritma dalam bahasa pemrograman; teksnya disebut kode
  sumber.
- **Interpreter** memeriksa penulisan, lalu menjalankan baris **berurutan
  dari atas** sampai baris terakhir atau sampai error.
- Error saat menjalankan: baris sebelumnya sudah dijalankan, baris
  sesudahnya tidak. `SyntaxError`: tidak ada baris yang dijalankan.
- `print(a, b, ...)` menampilkan semua argumen dipisah **satu spasi**, lalu
  pindah baris. `print()` menampilkan baris kosong.
- String literal ditampilkan apa adanya; ekspresi dihitung dulu.
- Komentar `#` diabaikan interpreter.

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Program | program | Algoritma yang ditulis dalam bahasa pemrograman agar dapat dijalankan komputer |
| Kode sumber | source code | Teks program yang ditulis programmer |
| Penerjemah (interpreter) | interpreter | Program yang membaca dan menjalankan kode Python baris demi baris |
| Pernyataan | statement | Satu perintah lengkap dalam program; di W9 satu baris |
| Fungsi bawaan | built-in function | Fungsi yang sudah disediakan Python, misalnya `print` |
| Argumen | argument | Nilai yang diberikan di dalam tanda kurung saat memanggil fungsi |
| Teks (string) | string (`str`) | Urutan karakter di antara tanda kutip |
| Ekspresi | expression | Bagian kode yang dihitung menjadi sebuah nilai |
| Komentar | comment | Teks setelah `#` yang diabaikan interpreter |
| Galat (error) | error | Kesalahan yang membuat program ditolak atau berhenti |
| Keluaran | output | Teks yang ditampilkan program |
