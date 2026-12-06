---
activity_id: mod-w09.lab.act-01
component: mod-w09.lab
content_version: "1.0"
variants: [mod-w09.lab.act-01.vA, mod-w09.lab.act-01.vB]
competencies: [comp-w09-arith-01, comp-w09-input-01, comp-w09-print-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W9 · Aktivitas 1 — Membagi ke dalam Kelompok (`//` dan `%`)

## Tujuan

Menulis program yang membaca dua bilangan bulat dan memakai **pembagian bulat** `//` serta **sisa bagi** `%` untuk menjawab pertanyaan "berapa kelompok penuh dan berapa sisanya", dengan keluaran berformat tepat.

## Prasyarat

Pelajaran 1 (`print`), Pelajaran 2 (`//`, `%`), Pelajaran 3 (`input`, `int`).

## Asumsi (model modul)

Program ditulis dalam Python subset W9 (pelajaran 1–4): `print`, `input`, `int`, `float`, variabel, dan operator aritmetika; tanpa `import`, percabangan, perulangan, f-string, atau `round()`.

Kontrak masukan dan keluaran (KA-02) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Masukan lewat stdin, satu nilai per baris | Setiap `input()` membaca satu baris, berurutan sesuai tabel masukan |
| `input()` **tanpa** teks petunjuk | Teks petunjuk ikut tercetak dan membuat test gagal |
| Keluaran dibandingkan persis setelah normalisasi | Spasi/tab di **akhir** baris dan baris kosong di **akhir** keluaran diabaikan; spasi di awal/tengah baris, huruf besar/kecil, titik dua, dan tanda baca lain **harus sama** |
| Setiap test menjalankan programmu dari awal | Test tidak saling bergantung |
| Batas waktu per test 600 ms; keluaran ≤ 64 KB | Program W9 yang benar selesai jauh di bawah batas ini |

Domain masukan ditulis di setiap varian. Semua test, termasuk yang tersembunyi, memakai masukan **di dalam domain**. Programmu harus benar untuk **seluruh** domain, bukan hanya untuk contoh terlihat.

**Runtime.** Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Kunci dan seluruh test diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13 (I54:K-4), bukan di runtime Android.

**Contoh format (0 poin, soal lain):** program yang membaca dua bilangan bulat lalu mencetak jumlahnya dengan format `jumlah: ...`.

```python
a = int(input())
b = int(input())
print("jumlah:", a + b)
```

Masukan (stdin):

```text
3
4
```

Keluaran yang diharapkan:

```text
jumlah: 7
```

Perhatikan: tidak ada teks petunjuk di `input()`, dan `print` dengan dua argumen menambahkan tepat satu spasi setelah `jumlah:`.

## Soal per varian

### Varian A — Kelompok diskusi

Panitia membagi peserta ke dalam kelompok diskusi berukuran sama. Peserta yang tidak cukup untuk satu kelompok penuh dicatat sebagai sisa.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | jumlah peserta | bilangan bulat ≥ 0 |
| 2 | ukuran satu kelompok | bilangan bulat ≥ 1 |

Keluaran: tepat dua baris, berurutan:

```text
kelompok penuh: <banyak kelompok penuh>
sisa peserta: <banyak peserta yang tersisa>
```

(`<...>` diganti bilangan; tanda `<` `>` tidak ditulis.)

**Test varian A** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
23
5
```

Keluaran yang diharapkan:

```text
kelompok penuh: 4
sisa peserta: 3
```

### Varian B — Kotak telur

Seorang pedagang mengemas telur ke dalam kotak berisi sama. Telur yang tidak cukup untuk satu kotak penuh dicatat sebagai sisa.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | jumlah telur | bilangan bulat ≥ 0 |
| 2 | isi satu kotak | bilangan bulat ≥ 1 |

Keluaran: tepat dua baris, berurutan:

```text
kotak penuh: <banyak kotak penuh>
telur tersisa: <banyak telur yang tersisa>
```

(`<...>` diganti bilangan; tanda `<` `>` tidak ditulis.)

**Test varian B** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
50
12
```

Keluaran yang diharapkan:

```text
kotak penuh: 4
telur tersisa: 2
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
| `FAIL_OUTPUT` | Program selesai, tetapi keluarannya berbeda (termasuk teks petunjuk di `input()`, spasi ganda, `7` vs `7.0`) | 0 |
| `FAIL_ERROR` | Program berhenti karena error (`SyntaxError`, `NameError`, `ValueError`, ...) atau program kosong | 0 |
| `FAIL_TIMEOUT` | Melewati 600 ms | 0 |
| `FAIL_OUTPUT_LIMIT` | Keluaran lebih dari 64 KB | 0 |
| `NOT_RUN_LEARNER` | Tidak dijalankan karena anggaran waktu habis oleh kode pelajar (mode TB-A) | 0 |
| `EVALUATION_ERROR` | Gangguan sistem, bukan kesalahan pelajar | Tidak dinilai; evaluasi diulang dari kiriman yang sama tanpa attempt baru dan tanpa skor 0 (D-24 IE-2) |

Test lain tetap dinilai walaupun satu test gagal.

## Umpan balik (setelah evaluasi)

- **Test terlihat:** kode hasil, masukan, keluaran yang diharapkan, dan keluaran programmu.
- **Test tersembunyi:** hanya kode hasil dan deskripsi singkat kasusnya (misalnya "nilai batas"), tanpa masukan atau keluaran (D-36 HF-A).

## Remedial

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-ARITH (`//`, `%`), R-INPUT (`int(input())`), R-PRINT (format keluaran).
