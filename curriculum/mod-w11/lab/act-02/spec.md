---
activity_id: mod-w11.lab.act-02
component: mod-w11.lab
content_version: "1.1"   # TPL-17 minor: jumlah digit domain dan batas int() pada teks digit panjang (W11-F05)
variants: [mod-w11.lab.act-02.vA, mod-w11.lab.act-02.vB]
competencies: [comp-w11-elif-01, comp-w11-logic-01, comp-w11-compare-01]
max_points: 40
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W11 · Aktivitas 2 — Kategori dengan if–elif–else, and, dan not

## Tujuan

Menulis program yang menentukan satu kategori dari empat dengan rantai `if`–`elif`–`else` yang urutannya benar, lalu menentukan sebuah peringatan dengan kondisi gabungan `and` dan `not`.

## Prasyarat

Pelajaran 2 (`and`, `not`, prioritas), Pelajaran 3 (`if`–`elif`–`else`, urutan kondisi, nilai batas).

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

Domain masukan ditulis di setiap varian. Semua test, termasuk yang tersembunyi, memakai masukan **di dalam domain**. Programmu harus benar untuk **seluruh** domain, bukan hanya untuk contoh terlihat. Nilai yang domainnya dijamin bilangan bulat boleh langsung diubah dengan `int()`; nilai yang domainnya **tidak** dijamin harus diperiksa dulu dengan `if`: isinya dengan `isdigit()` **dan** panjangnya dengan `len()` (validasi otomatis, pelajaran 4).

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa (ASCII): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam domain ini, `isdigit()` bernilai `True` hanya untuk teks yang seluruhnya digit `0`–`9`; di luar ASCII tidak demikian (`"²".isdigit()` bernilai `True`, tetapi `int("²")` menghasilkan `ValueError`; W10, pelajaran 4). Teks digit ASCII pun belum tentu dapat diubah: CPython yang dipakai untuk verifikasi (3.10–3.13) menolak teks digit yang lebih dari 4300 digit (nol di depan ikut dihitung) dengan `ValueError`. Karena itu setiap domain di bawah menyebut **jumlah digit paling banyak**, dan nilai yang tidak dijamin juga diperiksa panjangnya dengan `len()` sebelum `int()` (pelajaran 4).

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

**Ingat:** kondisi `elif` diperiksa dari atas dan hanya cabang pertama yang True yang dijalankan, jadi mulailah dari ambang **terbesar** (pelajaran 3). Hasil perbandingan dapat disimpan di variabel, mis. `mengisi = status == "ya"`, lalu dipakai dengan `not` (pelajaran 1–2). Strip status sebelum dibandingkan.

## Soal per varian

### Varian A — Indikator baterai

Aplikasi menampilkan level baterai dan memberi peringatan bila baterai hampir habis **dan** ponsel **tidak** sedang diisi.

| Level | Aturan |
|---|---|
| `penuh` | persen 80 atau lebih |
| `sedang` | persen 40 sampai 79 |
| `rendah` | persen 15 sampai 39 |
| `kritis` | persen di bawah 15 |

Peringatan `ya` bila persen di bawah 20 **dan** tidak sedang mengisi; selain itu `tidak`.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | persen baterai | bilangan bulat 0–100, ditulis dengan 1–3 digit ASCII, dijamin sah |
| 2 | sedang mengisi | `ya` atau `tidak`, huruf kecil, boleh berspasi di tepi |

Keluaran: tepat dua baris, berurutan:

```text
level: <penuh, sedang, rendah, atau kritis>
peringatan: <ya atau tidak>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian A** (5 test × 8 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 8 |
| 2 | tersembunyi | 8 |
| 3 | tersembunyi | 8 |
| 4 | tersembunyi | 8 |
| 5 | tersembunyi | 8 |

Test 1 (terlihat). Masukan (stdin):

```text
55
tidak
```

Keluaran yang diharapkan:

```text
level: sedang
peringatan: tidak
```

### Varian B — Tandon air

Sensor tandon menampilkan status air dan menyarankan isi ulang bila air hampir habis **dan** pompa **tidak** sedang menyala.

| Status | Aturan |
|---|---|
| `penuh` | persen 90 atau lebih |
| `cukup` | persen 50 sampai 89 |
| `rendah` | persen 20 sampai 49 |
| `kosong` | persen di bawah 20 |

Isi ulang `ya` bila persen di bawah 30 **dan** pompa tidak aktif; selain itu `tidak`.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | persen air | bilangan bulat 0–100, ditulis dengan 1–3 digit ASCII, dijamin sah |
| 2 | status pompa | `aktif` atau `mati`, huruf kecil, boleh berspasi di tepi |

Keluaran: tepat dua baris, berurutan:

```text
status: <penuh, cukup, rendah, atau kosong>
isi ulang: <ya atau tidak>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian B** (5 test × 8 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 8 |
| 2 | tersembunyi | 8 |
| 3 | tersembunyi | 8 |
| 4 | tersembunyi | 8 |
| 5 | tersembunyi | 8 |

Test 1 (terlihat). Masukan (stdin):

```text
70
mati
```

Keluaran yang diharapkan:

```text
status: cukup
isi ulang: tidak
```

## Yang diserahkan

Satu program Python (satu berkas) untuk varian yang diberikan.

## Penilaian

| Pemeriksaan | Aturan | Poin |
|---|---|---|
| Test 1 (terlihat) | Keluaran sama persis setelah normalisasi → `PASS` | 8 |
| Test 2–5 (tersembunyi, 4 test) | Idem, setiap test dinilai terpisah | 4 × 8 = 32 |
| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **40** |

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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-ELIF (urutan kondisi, batas), R-LOGIC (`and`, `not`, prioritas).
