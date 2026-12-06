---
activity_id: mod-w11.lab.act-03
component: mod-w11.lab
content_version: "1.0"
variants: [mod-w11.lab.act-03.vA, mod-w11.lab.act-03.vB]
competencies: [comp-w11-validate-01, comp-w11-nested-01, comp-w11-logic-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W11 · Aktivitas 3 — Rekap Dua Baris Data dengan Validasi dan if k in d

## Tujuan

Menulis program yang membaca dua baris data berformat `nama;angka`, menolak baris yang rusak **tanpa error** (validasi otomatis sebelum konversi), lalu menjumlahkan angka per nama di dict dengan pola `if k in d`.

## Prasyarat

Pelajaran 2 (hubung-singkat), Pelajaran 4 (validasi otomatis, pengaman `len`/`isdigit`, `if k in d`); W10 (`split`, `strip`, dict).

## Asumsi (model modul)

Program ditulis dalam Python subset W9–W11: semua yang sah di W10, ditambah `if`, `if`–`else`, `if`–`elif`–`else`, `if` bersarang, perbandingan `==` `!=` `<` `<=` `>` `>=` (termasuk perbandingan berantai), `and`, `or`, `not`, dan `not in`. Tanpa `import`, perulangan, fungsi buatan sendiri, ekspresi `a if c else b`, `try`/`except`, atau `round()`. Di dalam f-string, pakai tanda kutip yang berbeda dari kutip luar (mis. `f"{'a' in kata}"`) agar sah di Python 3.10–3.11.

Kontrak masukan dan keluaran (KA-02) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Masukan lewat stdin, satu nilai per baris | Setiap `input()` membaca satu baris, berurutan sesuai tabel masukan |
| `input()` **tanpa** teks petunjuk | Teks petunjuk ikut tercetak dan membuat test gagal |
| Keluaran dibandingkan persis setelah normalisasi | Spasi/tab di **akhir** baris dan baris kosong di **akhir** keluaran diabaikan; spasi di awal/tengah baris, huruf besar/kecil, titik dua, dan tanda baca lain **harus sama** |
| Setiap test menjalankan programmu dari awal | Test tidak saling bergantung |
| Batas waktu per test 600 ms; keluaran ≤ 64 KB | Program W11 yang benar selesai jauh di bawah batas ini |

Domain masukan ditulis di setiap varian. Semua test, termasuk yang tersembunyi, memakai masukan **di dalam domain**. Programmu harus benar untuk **seluruh** domain, bukan hanya untuk contoh terlihat. Nilai yang domainnya dijamin bilangan bulat boleh langsung diubah dengan `int()`; nilai yang domainnya **tidak** dijamin harus diperiksa dulu dengan `if` (validasi otomatis, pelajaran 4).

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa (ASCII): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam domain ini, teks yang sudah di-`strip()` dan bernilai `True` untuk `isdigit()` selalu dapat diubah dengan `int()`. Di luar domain ini jaminan itu tidak berlaku: `"²".isdigit()` bernilai `True`, tetapi `int("²")` menghasilkan `ValueError` (W10, pelajaran 4).

**Runtime.** Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Kunci dan seluruh test diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13 (I54:K-4), bukan di runtime Android.

**Contoh format (0 poin, soal lain):** program yang membaca satu bilangan bulat lalu mencetak `genap` atau `ganjil` dengan format `jenis: ...`.

```python
n = int(input())
if n % 2 == 0:
    print("jenis: genap")
else:
    print("jenis: ganjil")
```

Masukan (stdin):

```text
7
```

Keluaran yang diharapkan:

```text
jenis: ganjil
```

Perhatikan: tidak ada teks petunjuk di `input()`, dan label `jenis:` diikuti tepat satu spasi.

**Ingat:** tanpa perulangan, pemeriksaan ditulis dua kali (sekali per baris); W12 akan menyederhanakannya. Urutan pengaman di `and` penting: `len(...) == 2` sebelum membaca bagian kedua, dan `isdigit()` sebelum `int()` (pelajaran 2 dan 4). `d[k] = d[k] + x` untuk kunci yang belum ada menimbulkan `KeyError`; periksa `k in d` dulu. Programmu tidak boleh berhenti dengan error untuk masukan apa pun di dalam domain.

## Soal per varian

### Varian A — Rekap menit belajar per modul

Program dimulai dengan `rekap = {"W09": 60}` (tulis baris ini di programmu). Setiap baris masukan berformat `modul;menit`. Baris **sah** bila tepat dua bagian (dipisah `;`), dan bagian menit (setelah spasi tepi dibuang) seluruhnya digit dengan nilai lebih dari 0. Baris sah menambahkan menitnya ke modul itu: modul yang sudah ada ditambah nilainya, modul baru diberi nilai awal. Baris yang tidak sah dihitung.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | catatan pertama | teks ASCII; mungkin tanpa `;`, mungkin menit memuat huruf atau bernilai 0; boleh ada spasi di sekitar bagian |
| 2 | catatan kedua | idem |

Keluaran: tepat dua baris, berurutan:

```text
rekap: <isi dict rekap seperti dicetak Python>
baris tidak valid: <banyak baris yang tidak sah, 0–2>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.) Nama modul di dict ditulis tanpa spasi tepi.

**Test varian A** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
W10;45
W09;30
```

Keluaran yang diharapkan:

```text
rekap: {'W09': 90, 'W10': 45}
baris tidak valid: 0
```

### Varian B — Rekap belanja per kategori

Program dimulai dengan `rekap = {"buah": 25000}` (tulis baris ini di programmu). Setiap baris masukan berformat `kategori;harga`. Baris **sah** bila tepat dua bagian (dipisah `;`), dan bagian harga (setelah spasi tepi dibuang) seluruhnya digit dengan nilai lebih dari 0. Baris sah menambahkan harganya ke kategori itu: kategori yang sudah ada ditambah nilainya, kategori baru diberi nilai awal. Baris yang tidak sah dihitung.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | catatan pertama | teks ASCII; mungkin tanpa `;`, mungkin harga memuat huruf atau bernilai 0; boleh ada spasi di sekitar bagian |
| 2 | catatan kedua | idem |

Keluaran: tepat dua baris, berurutan:

```text
rekap: <isi dict rekap seperti dicetak Python>
baris tidak valid: <banyak baris yang tidak sah, 0–2>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.) Nama kategori di dict ditulis tanpa spasi tepi.

**Test varian B** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
sayur;12000
buah;8000
```

Keluaran yang diharapkan:

```text
rekap: {'buah': 33000, 'sayur': 12000}
baris tidak valid: 0
```

## Yang diserahkan

Satu program Python (satu berkas) untuk varian yang diberikan.

## Penilaian

| Pemeriksaan | Aturan | Poin |
|---|---|---|
| Test 1 (terlihat) | Keluaran sama persis setelah normalisasi → `PASS` | 10 |
| Test 2–3 (tersembunyi, 2 test) | Idem, setiap test dinilai terpisah | 2 × 10 = 20 |
| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **30** |

Test tersembunyi memeriksa kasus lain di dalam domain yang sama (misalnya nilai batas). Masukan dan keluaran yang diharapkan untuk test tersembunyi tidak ditampilkan, sebelum maupun sesudah evaluasi.

## Kasus gagal

| Kode hasil | Kapan | Poin test itu |
|---|---|---|
| `FAIL_OUTPUT` | Program selesai, tetapi keluarannya berbeda (termasuk teks petunjuk di `input()`, spasi tersisa, huruf besar/kecil, cabang yang salah) | 0 |
| `FAIL_ERROR` | Program berhenti karena error (`SyntaxError`, `NameError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, ...) atau program kosong | 0 |
| `FAIL_TIMEOUT` | Melewati 600 ms | 0 |
| `FAIL_OUTPUT_LIMIT` | Keluaran lebih dari 64 KB | 0 |
| `NOT_RUN_LEARNER` | Tidak dijalankan karena anggaran waktu habis oleh kode pelajar (mode TB-A) | 0 |
| `EVALUATION_ERROR` | Gangguan sistem, bukan kesalahan pelajar | Tidak dinilai; evaluasi diulang dari kiriman yang sama tanpa attempt baru dan tanpa skor 0 (D-24 IE-2) |

Test lain tetap dinilai walaupun satu test gagal.

## Umpan balik (setelah evaluasi)

- **Test terlihat:** kode hasil, masukan, keluaran yang diharapkan, dan keluaran programmu.
- **Test tersembunyi:** hanya kode hasil dan deskripsi singkat kasusnya (misalnya "nilai batas"), tanpa masukan atau keluaran (D-36 HF-A).

## Remedial

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-VALIDATE (validasi otomatis, pengaman), R-NESTED (`if k in d`, kondisi bersarang).
