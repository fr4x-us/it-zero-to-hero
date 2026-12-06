---
activity_id: mod-w09.lab.act-02
component: mod-w09.lab
content_version: "1.0"
variants: [mod-w09.lab.act-02.vA, mod-w09.lab.act-02.vB]
competencies: [comp-w09-arith-01, comp-w09-var-01, comp-w09-input-01]
max_points: 40
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W9 · Aktivitas 2 — Total dan Rata-rata (Variabel dan Prioritas Operator)

## Tujuan

Menulis program yang membaca empat bilangan bulat, menyimpannya dalam **variabel**, lalu menghitung **total** dan **rata-rata** dengan urutan operasi yang benar. Hasil rata-rata berupa bilangan desimal (`float`).

## Prasyarat

Pelajaran 2 (prioritas operator, `/` menghasilkan `float`), Pelajaran 3 (variabel, `input`, `int`).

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

**Ingat prioritas operator.** Rata-rata empat bilangan berarti **seluruh** jumlah dibagi 4. Menulis pembagian tanpa tanda kurung di tempat yang salah membuat hanya bilangan terakhir yang dibagi (pelajaran 2 §4).

## Soal per varian

### Varian A — Nilai tugas

Seorang guru mencatat empat nilai tugas seorang siswa dan ingin mengetahui total serta rata-ratanya.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1–4 | nilai tugas 1, 2, 3, 4 (satu per baris) | bilangan bulat 0–100 |

Keluaran: tepat dua baris, berurutan:

```text
total: <jumlah keempat nilai>
rata-rata: <total dibagi 4>
```

Rata-rata dihitung dengan pembagian biasa `/`, sehingga selalu tampil sebagai bilangan desimal (misalnya `90.0`).

**Test varian A** (4 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |
| 4 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
80
90
75
85
```

Keluaran yang diharapkan:

```text
total: 330
rata-rata: 82.5
```

### Varian B — Harga barang

Seorang pembeli mencatat harga empat barang (dalam rupiah) dan ingin mengetahui total serta rata-rata harganya.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1–4 | harga barang 1, 2, 3, 4 (satu per baris, tanpa pemisah ribuan) | bilangan bulat 0 sampai 1000000 |

Keluaran: tepat dua baris, berurutan:

```text
total: <jumlah keempat harga>
rata-rata: <total dibagi 4>
```

Rata-rata dihitung dengan pembagian biasa `/`, sehingga selalu tampil sebagai bilangan desimal (misalnya `7000.0`). Masukan diketik tanpa titik ribuan (`12000`, bukan `12.000`).

**Test varian B** (4 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |
| 4 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
12000
15000
9000
14000
```

Keluaran yang diharapkan:

```text
total: 50000
rata-rata: 12500.0
```

## Yang diserahkan

Satu program Python (satu berkas) untuk varian yang diberikan.

## Penilaian

| Pemeriksaan | Aturan | Poin |
|---|---|---|
| Test 1 (terlihat) | Keluaran sama persis setelah normalisasi → `PASS` | 10 |
| Test 2–4 (tersembunyi, 3 test) | Idem, setiap test dinilai terpisah | 3 × 10 = 30 |
| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **40** |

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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-ARITH (prioritas operator), R-VAR (variabel), R-INPUT (`int(input())`).
