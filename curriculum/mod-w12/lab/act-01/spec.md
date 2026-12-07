---
activity_id: mod-w12.lab.act-01
component: mod-w12.lab
content_version: "1.2"
variants: [mod-w12.lab.act-01.vA, mod-w12.lab.act-01.vB]
competencies: [comp-w12-while-01, comp-w12-accum-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W12 · Aktivitas 1 — Perulangan while dengan += dan -=

## Tujuan

Menulis program yang mengulang perubahan nilai dengan `while` sampai sebuah kondisi tidak lagi terpenuhi, menghitung banyak putaran, dan mencetak nilai akhirnya. Perhatikan kasus ketika perulangan berhenti **tepat** di batas dan ketika badan perulangan tidak dijalankan sama sekali.

## Prasyarat

Pelajaran 1 (`while`, kondisi sebelum setiap putaran, `+=` dan `-=`, nol putaran); W11 (perbandingan dan nilai batas).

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

**Ingat:** kondisi `while` diperiksa **sebelum** setiap putaran: bila sudah False sejak awal, badan dijalankan 0 kali (ke mana pun arah perubahannya). Bila kondisi True di awal, program ini (tidak berada di dalam fungsi, jadi tidak ada `return`) hanya berhenti bila badan mengubah variabel kondisi sampai kondisi menjadi False; tanpa perubahan ke arah itu perulangan tidak pernah berhenti (`FAIL_TIMEOUT`). Error menghentikan program lebih awal (`FAIL_ERROR`). Uji nilai yang membuat perulangan berhenti **tepat** di batas (pelajaran 1).

## Soal per varian

### Varian A — Target tabungan

Seseorang menabung `setoran` rupiah setiap minggu, mulai dari `saldo` awal, sampai saldonya **mencapai atau melewati** `target`. Hitung berapa minggu yang diperlukan dan saldo akhirnya. Bila saldo awal sudah mencapai target, tidak perlu menabung (0 minggu).

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | saldo awal | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 2 | setoran per minggu | bilangan bulat 1–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 3 | target | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |

Keluaran: tepat dua baris, berurutan:

```text
minggu: <banyak minggu>
saldo akhir: <saldo setelah minggu terakhir>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian A** (3 test × 10 poin; masukan dan hasil hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
50000
20000
110000
```

Keluaran yang diharapkan:

```text
minggu: 3
saldo akhir: 110000
```

### Varian B — Daya baterai

Sebuah perangkat memakai `pakai` satuan daya setiap jam, mulai dari `daya` awal, sampai dayanya **turun ke atau di bawah** `batas`. Hitung berapa jam perangkat menyala dan daya akhirnya. Bila daya awal sudah tidak di atas batas, perangkat tidak menyala (0 jam).

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | daya awal | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 2 | pemakaian per jam | bilangan bulat 1–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 3 | batas | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |

Keluaran: tepat dua baris, berurutan:

```text
jam: <banyak jam>
daya akhir: <daya setelah jam terakhir; boleh negatif>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian B** (3 test × 10 poin; masukan dan hasil hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
900
200
100
```

Keluaran yang diharapkan:

```text
jam: 4
daya akhir: 100
```

## Yang diserahkan

Satu program Python (satu berkas) untuk varian yang diberikan.

## Penilaian

| Pemeriksaan | Aturan | Poin |
|---|---|---|
| Test 1 (terlihat) | Keluaran sama persis setelah normalisasi → `PASS` | 10 |
| Test 2–3 (tersembunyi, 2 test) | Idem, setiap test dinilai terpisah | 2 × 10 = 20 |
| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **30** |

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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-WHILE (kondisi, nol putaran, berhenti), R-AKUM (`+=`, `-=`).
