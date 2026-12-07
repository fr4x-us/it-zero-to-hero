---
activity_id: mod-w12.lab.act-02
component: mod-w12.lab
content_version: "1.0"
variants: [mod-w12.lab.act-02.vA, mod-w12.lab.act-02.vB]
competencies: [comp-w12-for-01, comp-w12-accum-01]
max_points: 40
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W12 · Aktivitas 2 — Perulangan for atas range dengan akumulasi

## Tujuan

Menulis program yang mengulang sebanyak hari yang diminta dengan `for` atas `range`, mencetak satu baris per hari, dan mengakumulasi total dengan `+=` (serta mengurangi stok dengan `-=` di varian B).

## Prasyarat

Pelajaran 2 (`for`, `range(a, b)` dengan batas akhir tidak ikut, akumulasi), Pelajaran 1 (`+=`, `-=`).

## Asumsi (model modul)

Program ditulis dalam Python subset W9–W12: semua yang sah di W11, ditambah `while`, `for` (atas list, teks, dan `range`), `range()`, pemberian nilai gabungan `+=` dan `-=`, serta fungsi `def` di tingkat modul dengan parameter posisi dan `return`. Tanpa `import`, `break`, `continue`, `pass`, `try`/`except`, ekspresi `a if c else b`, comprehension, `lambda`, fungsi di dalam fungsi, parameter bawaan atau kata kunci (mis. `print(..., end="")`), tuple, dan builtin lain seperti `sum`, `max`, `min`, `sorted`, `round`, `enumerate`, atau `zip`. Di dalam f-string, pakai tanda kutip yang berbeda dari kutip luar agar sah di Python 3.10–3.11.

Kontrak masukan dan keluaran (KA-02) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Masukan lewat stdin, satu nilai per baris | Setiap `input()` membaca satu baris, berurutan sesuai tabel masukan |
| `input()` **tanpa** teks petunjuk | Teks petunjuk ikut tercetak dan membuat test gagal |
| Keluaran dibandingkan persis setelah normalisasi | Spasi/tab di **akhir** baris dan baris kosong di **akhir** keluaran diabaikan; spasi di awal/tengah baris, huruf besar/kecil, titik dua, dan tanda baca lain **harus sama** |
| Setiap test menjalankan programmu dari awal | Test tidak saling bergantung |
| Batas waktu per test 600 ms; keluaran ≤ 64 KB | Program yang benar selesai jauh di bawah batas ini; perulangan yang tidak pernah berhenti berakhir `FAIL_TIMEOUT` |

Domain masukan ditulis di setiap varian. Semua test, termasuk yang tersembunyi, memakai masukan **di dalam domain**. Programmu harus benar untuk **seluruh** domain, bukan hanya untuk contoh terlihat. Nilai yang domainnya dijamin bilangan bulat boleh langsung diubah dengan `int()`.

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa (ASCII): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam domain ini `isdigit()` bernilai `True` hanya untuk teks yang seluruhnya digit `0`–`9`. Itu belum menjamin `int()` berhasil: CPython yang dipakai untuk verifikasi (3.10–3.13) menolak teks digit yang lebih dari 4300 digit (nol di depan ikut dihitung) dengan `ValueError`. Karena itu setiap domain di bawah menyebut **jumlah digit paling banyak**, dan nilai yang tidak dijamin diperiksa isinya dengan `isdigit()` **dan** panjangnya dengan `len()` sebelum `int()` (W11, pelajaran 4).

**Runtime.** Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Kunci dan seluruh test diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13 (I54:K-4), bukan di runtime Android.

**Ingat:** `range(1, hari + 1)` menghasilkan 1 sampai `hari`; batas akhir tidak ikut. Nilai awal akumulator ditulis **sebelum** perulangan. Urutan baris di badan perulangan penting: cetak dulu, baru ubah nilainya untuk hari berikutnya (pelajaran 2).

## Soal per varian

### Varian A — Jadwal latihan bertahap

Latihan dimulai dengan `menit` menit pada hari 1, lalu bertambah `tambah` menit setiap hari berikutnya. Cetak jadwal hari 1 sampai hari `hari`, lalu total menit seluruh latihan.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | banyak hari | bilangan bulat 0–30, ditulis 1–2 digit ASCII, dijamin sah |
| 2 | menit hari pertama | bilangan bulat 1–300, ditulis 1–3 digit ASCII, dijamin sah |
| 3 | tambahan menit per hari | bilangan bulat 0–60, ditulis 1–2 digit ASCII, dijamin sah |

Keluaran: satu baris untuk setiap hari (tidak ada bila banyak hari 0), lalu satu baris total:

```text
hari <nomor hari>: <menit hari itu> menit
total: <jumlah menit semua hari> menit
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian A** (5 test × 8 poin; masukan dan hasil hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 8 |
| 2 | tersembunyi | 8 |
| 3 | tersembunyi | 8 |
| 4 | tersembunyi | 8 |
| 5 | tersembunyi | 8 |

Test 1 (terlihat). Masukan (stdin):

```text
3
20
5
```

Keluaran yang diharapkan:

```text
hari 1: 20 menit
hari 2: 25 menit
hari 3: 30 menit
total: 75 menit
```

### Varian B — Stok harian

Sebuah warung mulai dengan `stok` barang dan memakai `pakai` barang setiap hari. Cetak stok di awal hari 1 sampai hari `hari`, lalu sisa stok dan banyak barang yang terpakai. Stok boleh menjadi negatif (kekurangan).

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | banyak hari | bilangan bulat 0–30, ditulis 1–2 digit ASCII, dijamin sah |
| 2 | stok awal | bilangan bulat 0–999, ditulis 1–3 digit ASCII, dijamin sah |
| 3 | pemakaian per hari | bilangan bulat 0–99, ditulis 1–2 digit ASCII, dijamin sah |

Keluaran: satu baris untuk setiap hari (tidak ada bila banyak hari 0), lalu satu baris ringkasan:

```text
hari <nomor hari>: stok <stok di awal hari itu>
sisa: <stok setelah hari terakhir>, terpakai: <jumlah pemakaian>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian B** (5 test × 8 poin; masukan dan hasil hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 8 |
| 2 | tersembunyi | 8 |
| 3 | tersembunyi | 8 |
| 4 | tersembunyi | 8 |
| 5 | tersembunyi | 8 |

Test 1 (terlihat). Masukan (stdin):

```text
3
50
10
```

Keluaran yang diharapkan:

```text
hari 1: stok 50
hari 2: stok 40
hari 3: stok 30
sisa: 20, terpakai: 30
```

## Yang diserahkan

Satu program Python (satu berkas) untuk varian yang diberikan.

## Penilaian

| Pemeriksaan | Aturan | Poin |
|---|---|---|
| Test 1 (terlihat) | Keluaran sama persis setelah normalisasi → `PASS` | 8 |
| Test 2–5 (tersembunyi, 4 test) | Idem, setiap test dinilai terpisah | 4 × 8 = 32 |
| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **40** |

Test tersembunyi memeriksa kasus lain di dalam domain yang sama (misalnya nilai batas, nol putaran, atau data kosong). Masukan dan hasil yang diharapkan untuk test tersembunyi tidak ditampilkan, sebelum maupun sesudah evaluasi.

## Kasus gagal

| Kode hasil | Kapan | Poin test itu |
|---|---|---|
| `FAIL_OUTPUT` | Program selesai, tetapi keluarannya berbeda (termasuk teks petunjuk di `input()`, spasi tersisa, huruf besar/kecil, banyak putaran salah) | 0 |
| `FAIL_ERROR` | Program/fungsi berhenti karena error (`SyntaxError`, `NameError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, ...), fungsi tidak ditemukan, atau program kosong | 0 |
| `FAIL_TIMEOUT` | Melewati 600 ms, misalnya perulangan `while` yang tidak pernah berhenti | 0 |
| `FAIL_OUTPUT_LIMIT` | Keluaran lebih dari 64 KB | 0 |
| `NOT_RUN_LEARNER` | Tidak dijalankan karena anggaran waktu habis oleh kode pelajar (mode TB-A) | 0 |
| `EVALUATION_ERROR` | Gangguan sistem, bukan kesalahan pelajar | Tidak dinilai; evaluasi diulang dari kiriman yang sama tanpa attempt baru dan tanpa skor 0 (D-24 IE-2) |

Test lain tetap dinilai walaupun satu test gagal.

## Umpan balik (setelah evaluasi)

- **Test terlihat:** kode hasil, masukan, keluaran yang diharapkan, dan keluaran programmu.
- **Test tersembunyi:** hanya kode hasil dan deskripsi singkat kasusnya, tanpa masukan atau hasil (D-36 HF-A).

## Remedial

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-FOR (`range`, batas akhir), R-AKUM (nilai awal, urutan pembaruan).
