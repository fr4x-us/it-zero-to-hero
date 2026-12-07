---
activity_id: mod-w12.lab.act-03
component: mod-w12.lab
content_version: "2.1"
variants: [mod-w12.lab.act-03.vA, mod-w12.lab.act-03.vB]
competencies: [comp-w12-collection-01, comp-w12-func-01, comp-w12-for-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W12 · Aktivitas 3 — Fungsi Rekap per Kunci dengan Validasi

## Tujuan

Menulis **fungsi** yang menerima list catatan berformat `nama;angka`, melewati catatan yang rusak **tanpa error**, lalu menjumlahkan angka per nama di dict dengan pola `if k in d`, dan **mengembalikan** dict itu. Di W11 pemeriksaan ini ditulis dua kali untuk dua baris; dengan `for` dan fungsi, pemeriksaan yang sama berlaku untuk list sepanjang apa pun.

## Prasyarat

Pelajaran 2 (`for` atas list), Pelajaran 3 (fungsi, `return`, tanda tangan tetap), Pelajaran 4 (kasus uji); W11 pelajaran 4 (validasi `len`/`isdigit`/batas panjang, `if k in d`).

## Asumsi (model modul)

Program ditulis dalam Python subset W9–W12: semua yang sah di W11, ditambah `while`, `for` (atas list, teks, dan `range`), `range()`, pemberian nilai gabungan `+=` dan `-=`, serta fungsi `def` di tingkat modul dengan parameter posisi dan `return`. Tanpa `import`, `break`, `continue`, `pass`, `try`/`except`, ekspresi `a if c else b`, comprehension, `lambda`, fungsi di dalam fungsi, parameter bawaan atau kata kunci (mis. `print(..., end="")`), tuple, dan builtin lain seperti `sum`, `max`, `min`, `sorted`, `round`, `enumerate`, atau `zip`. Di dalam f-string, pakai tanda kutip yang berbeda dari kutip luar agar sah di Python 3.10–3.11.

Kontrak test fungsi (KA-03) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Tanda tangan fungsi **tetap** | Nama fungsi dan banyak parameternya harus persis seperti di soal |
| Kode hanya berisi definisi fungsi (dan komentar) | Jangan memanggil `input()` atau `print()` di luar fungsi; pemeriksa yang memanggil fungsimu. Penilaian hanya membandingkan nilai kembali (tanpa pemeriksaan struktur kode atau pengurangan poin karena aturan ini), tetapi `input()` di luar fungsi menghentikan program saat dimuat sehingga setiap test `FAIL_ERROR` |
| Yang dinilai **nilai kembali** (`return`) | `print` di dalam fungsi diabaikan; fungsi tanpa `return` mengembalikan `None` dan gagal |
| Nilai dan **tipenya** dibandingkan | `{'a': 1}` ≠ `{'a': '1'}`; dict dibandingkan beserta **urutan kunci** (urutan sisipan) |
| Setiap test memanggil fungsimu dari awal | Test tidak saling bergantung; batas waktu per test 600 ms |

Semua test, termasuk yang tersembunyi, memakai argumen **di dalam domain**. Fungsimu harus benar untuk **seluruh** domain.

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa (ASCII): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam domain ini `isdigit()` bernilai `True` hanya untuk teks yang seluruhnya digit `0`–`9`. Itu belum menjamin `int()` berhasil: CPython yang dipakai untuk verifikasi (3.10–3.13) menolak teks digit yang lebih dari 4300 digit (nol di depan ikut dihitung) dengan `ValueError`. Karena itu setiap domain di bawah menyebut **jumlah digit paling banyak**, dan nilai yang tidak dijamin diperiksa isinya dengan `isdigit()` **dan** panjangnya dengan `len()` sebelum `int()` (W11, pelajaran 4).

**Runtime.** Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Kunci dan seluruh test diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13 (I54:K-4), bukan di runtime Android.

**Ingat:** urutan pengaman di `and` penting: `len(bagian) == 2` sebelum membaca `bagian[1]`, lalu `isdigit()` dan batas panjang dengan `len()` sebelum `int()`. `d[k] += x` untuk kunci yang belum ada menimbulkan `KeyError`; periksa `k in d` dulu. `return` ditulis **sejajar** `for`, bukan di dalamnya. Uji fungsimu sendiri dengan list kosong dan catatan rusak sebelum menyerahkan (pelajaran 4).

## Soal per varian

### Varian A — Rekap menit belajar per modul

Tulis fungsi `rekap_menit(catatan)`. `catatan` adalah list teks; setiap teks berformat `modul;menit`. Catatan **sah** bila tepat dua bagian (dipisah `;`), dan bagian menit (setelah spasi tepi dibuang) terdiri atas **1–3 digit** dengan nilai lebih dari 0. Batas 3 karakter itu termasuk nol di depan: `0045` tidak sah, `045` sah. Kembalikan dict modul → total menit dari catatan sah saja, dengan nama modul tanpa spasi tepi dan urutan kunci menurut kemunculan pertama. Catatan yang tidak sah dilewati.

| Parameter | Isi | Domain |
|---|---|---|
| `catatan` | list teks ASCII | 0–50 teks; setiap teks mungkin tanpa `;` atau dengan lebih dari satu `;`, mungkin menit memuat huruf, tanda minus, bernilai 0, kosong, atau berupa digit yang sangat panjang; boleh ada spasi di sekitar bagian |

Nilai kembali: dict, misalnya `{"W10": 60, "W11": 30}`; dict kosong `{}` bila tidak ada catatan sah.

**Test varian A** (3 test × 10 poin; argumen dan hasil hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Pemanggilan:

```python
rekap_menit(["W10;45", "W11;30", "W10;15"])
```

Nilai kembali yang diharapkan:

```python
{"W10": 60, "W11": 30}
```

### Varian B — Rekap belanja per kategori

Tulis fungsi `rekap_belanja(catatan)`. `catatan` adalah list teks; setiap teks berformat `kategori;harga`. Catatan **sah** bila tepat dua bagian (dipisah `;`), dan bagian harga (setelah spasi tepi dibuang) terdiri atas **1–7 digit** dengan nilai lebih dari 0. Batas 7 karakter itu termasuk nol di depan: `00012000` tidak sah, `0012000` sah. Kembalikan dict kategori → total harga dari catatan sah saja, dengan nama kategori tanpa spasi tepi dan urutan kunci menurut kemunculan pertama. Catatan yang tidak sah dilewati.

| Parameter | Isi | Domain |
|---|---|---|
| `catatan` | list teks ASCII | 0–50 teks; setiap teks mungkin tanpa `;` atau dengan lebih dari satu `;`, mungkin harga memuat huruf, tanda minus, bernilai 0, kosong, atau berupa digit yang sangat panjang; boleh ada spasi di sekitar bagian |

Nilai kembali: dict, misalnya `{"buah": 15000, "sayur": 8000}`; dict kosong `{}` bila tidak ada catatan sah.

**Test varian B** (3 test × 10 poin; argumen dan hasil hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Pemanggilan:

```python
rekap_belanja(["buah;12000", "sayur;8000", "buah;3000"])
```

Nilai kembali yang diharapkan:

```python
{"buah": 15000, "sayur": 8000}
```

## Yang diserahkan

Satu berkas Python yang hanya berisi definisi fungsi varian yang diberikan (boleh dengan komentar). Jangan memanggil `input()` atau `print()` di luar fungsi.

## Penilaian

| Pemeriksaan | Aturan | Poin |
|---|---|---|
| Test 1 (terlihat) | Nilai kembali dan tipenya sama persis → `PASS` | 10 |
| Test 2–3 (tersembunyi, 2 test) | Idem, setiap test dinilai terpisah | 2 × 10 = 20 |
| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **30** |

Test tersembunyi memeriksa kasus lain di dalam domain yang sama (misalnya nilai batas, nol putaran, atau data kosong). Masukan dan hasil yang diharapkan untuk test tersembunyi tidak ditampilkan, sebelum maupun sesudah evaluasi.

## Kasus gagal

| Kode hasil | Kapan | Poin test itu |
|---|---|---|
| `FAIL_OUTPUT` | Fungsi selesai, tetapi nilai kembalinya berbeda (termasuk tipe, urutan kunci dict, atau tidak ada `return`) | 0 |
| `FAIL_ERROR` | Program/fungsi berhenti karena error (`SyntaxError`, `NameError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, ...), fungsi tidak ditemukan, atau program kosong | 0 |
| `FAIL_TIMEOUT` | Melewati 600 ms, misalnya perulangan `while` yang tidak pernah berhenti | 0 |
| `FAIL_OUTPUT_LIMIT` | Keluaran lebih dari 64 KB | 0 |
| `NOT_RUN_LEARNER` | Tidak dijalankan karena anggaran waktu habis oleh kode pelajar (mode TB-A) | 0 |
| `EVALUATION_ERROR` | Gangguan sistem, bukan kesalahan pelajar | Tidak dinilai; evaluasi diulang dari kiriman yang sama tanpa attempt baru dan tanpa skor 0 (D-24 IE-2) |

Test lain tetap dinilai walaupun satu test gagal.

## Umpan balik (setelah evaluasi)

- **Test terlihat:** kode hasil, argumen, nilai kembali yang diharapkan, dan nilai kembali fungsimu.
- **Test tersembunyi:** hanya kode hasil dan deskripsi singkat kasusnya, tanpa masukan atau hasil (D-36 HF-A).

## Remedial

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-KOLEKSI (fungsi atas list, `if k in d`), R-FUNGSI (`return`), R-DEBUG (kasus uji).
