---
activity_id: mod-w10.lab.act-03
component: mod-w10.lab
content_version: "2.0"
variants: [mod-w10.lab.act-03.vA, mod-w10.lab.act-03.vB]
competencies: [comp-w10-dict-01, comp-w10-list-01, comp-w10-string-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W10 · Aktivitas 3 — Rekap dengan Dict dan List (ubah atau tambah kunci, in, append)

## Tujuan

Menulis program yang menyimpan data berlabel dalam **dict** dan semua catatan dalam **list**, lalu menunjukkan perbedaan keduanya: memberi nilai ke kunci yang sudah ada **mengubah** nilainya (posisi tetap), ke kunci baru **menambah** pasangan di akhir, sedangkan list mencatat semuanya dengan `append`.

## Prasyarat

Pelajaran 2 (split, strip), Pelajaran 4 (list, append, dict, urutan sisipan, `in` pada kunci).

## Asumsi (model modul)

Program ditulis dalam Python subset W9–W10: semua yang sah di W9, ditambah indeks dan slicing, list dan dict, f-string dengan penentu `:.Nf`, operator `in`, `type`, `str`, `bool`, `len`, dan metode `upper`, `strip`, `split`, `isdigit`, `append`, `keys`, `values`. Tanpa `import`, percabangan (`if`), perulangan, perbandingan (`==`, `<`, …), atau `round()`. Di dalam f-string, pakai tanda kutip yang berbeda dari kutip luar (mis. `f"{'a' in kata}"`) agar sah di Python 3.10–3.11.

Kontrak masukan dan keluaran (KA-02) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Masukan lewat stdin, satu nilai per baris | Setiap `input()` membaca satu baris, berurutan sesuai tabel masukan |
| `input()` **tanpa** teks petunjuk | Teks petunjuk ikut tercetak dan membuat test gagal |
| Keluaran dibandingkan persis setelah normalisasi | Spasi/tab di **akhir** baris dan baris kosong di **akhir** keluaran diabaikan; spasi di awal/tengah baris, huruf besar/kecil, titik dua, dan tanda baca lain **harus sama** |
| Setiap test menjalankan programmu dari awal | Test tidak saling bergantung |
| Batas waktu per test 600 ms; keluaran ≤ 64 KB | Program W10 yang benar selesai jauh di bawah batas ini |

Domain masukan ditulis di setiap varian. Semua test, termasuk yang tersembunyi, memakai masukan **di dalam domain**. Programmu harus benar untuk **seluruh** domain, bukan hanya untuk contoh terlihat.

Masukan tetap ASCII (huruf Latin, digit `0`–`9`, spasi, dan tanda baca).

**Prasyarat manual untuk setiap token bilangan bulat yang dikonversi:** setelah `strip()`, token memuat **1–6 digit ASCII `0`–`9`**. Nol di depan ikut dihitung. Satu tanda `+` atau `-` yang sah untuk nilai itu tidak dihitung sebagai digit. Spasi di tengah dan karakter non-digit selain tanda tersebut berada di luar domain. Rentang numerik tiap varian tetap berlaku. Prasyarat ini diperiksa sebelum program dijalankan. Kode W10 mengolah masukan yang sudah memenuhi domain.

**Runtime.** Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Kunci dan seluruh test diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13 (I54:K-4), bukan di runtime Android.

**Contoh format (0 poin, soal lain):** program yang membaca satu kata lalu mencetaknya dua kali dengan format `kata: ...`.

```python
kata = input()
print(f"kata: {kata * 2}")
```

Masukan (stdin):

```text
ya
```

Keluaran yang diharapkan:

```text
kata: yaya
```

Perhatikan: tidak ada teks petunjuk di `input()`, dan label `kata:` diikuti tepat satu spasi.

**Ingat:** dict dicetak dengan kurung kurawal dan teks bertanda kutip satu, misalnya `{'a': 1}`; list dengan kurung siku, misalnya `[1, 2]` (pelajaran 4). Kunci yang sudah ada **tidak berpindah** saat nilainya diubah. `in` pada dict memeriksa **kunci**.

## Soal per varian

### Varian A — Rekap nilai per mata pelajaran

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | `mapel;nilai` | nilai bilangan bulat sesuai prasyarat manual di atas untuk ketiga baris data; boleh ada spasi di sekitar nama mapel |
| 2 | `mapel;nilai` | mapel berbeda dari baris 1 |
| 3 | `mapel;nilai` | mapel boleh sama dengan baris 1 atau 2 (mengubah nilainya) atau baru (menambah) |
| 4 | nama mapel yang dicari | boleh ada spasi di awal/akhir |

Program menyimpan nilai per mapel dalam dict (kunci = nama mapel tanpa spasi tepi, nilai = bilangan bulat) dan **semua** nilai yang diketik, berurutan, dalam list. Keluaran: tepat lima baris, berurutan:

```text
nilai: <dict mapel → nilai, seperti dicetak Python>
riwayat: <list semua nilai yang diketik, seperti dicetak Python>
jumlah mapel: <banyak kunci dict>
jumlah catatan: <banyak elemen list>
ada <mapel dicari>: <True atau False: apakah mapel itu kunci dict>
```

**Test varian A** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
matematika;80
fisika;75
fisika;90
kimia
```

Keluaran yang diharapkan:

```text
nilai: {'matematika': 80, 'fisika': 90}
riwayat: [80, 75, 90]
jumlah mapel: 2
jumlah catatan: 3
ada kimia: False
```

### Varian B — Rekap stok per barang

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | `barang;jumlah` | jumlah bilangan bulat sesuai prasyarat manual di atas untuk ketiga baris data; boleh ada spasi di sekitar nama barang |
| 2 | `barang;jumlah` | barang berbeda dari baris 1 |
| 3 | `barang;jumlah` | barang boleh sama dengan baris 1 atau 2 (mengubah jumlahnya) atau baru (menambah) |
| 4 | nama barang yang dicari | boleh ada spasi di awal/akhir |

Program menyimpan stok per barang dalam dict (kunci = nama barang tanpa spasi tepi, nilai = bilangan bulat) dan **semua** jumlah yang diketik, berurutan, dalam list. Keluaran: tepat lima baris, berurutan:

```text
stok: <dict barang → jumlah, seperti dicetak Python>
riwayat: <list semua jumlah yang diketik, seperti dicetak Python>
jumlah barang: <banyak kunci dict>
jumlah catatan: <banyak elemen list>
ada <barang dicari>: <True atau False: apakah barang itu kunci dict>
```

**Test varian B** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
pena;12
buku;5
buku;8
tas
```

Keluaran yang diharapkan:

```text
stok: {'pena': 12, 'buku': 8}
riwayat: [12, 5, 8]
jumlah barang: 2
jumlah catatan: 3
ada tas: False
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
| `FAIL_OUTPUT` | Program selesai, tetapi keluarannya berbeda (termasuk teks petunjuk di `input()`, spasi tersisa, huruf besar/kecil, banyak angka desimal) | 0 |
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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-DICT (ubah/tambah kunci, urutan sisipan, in), R-LIST (append, len), R-STRING (strip kunci).
