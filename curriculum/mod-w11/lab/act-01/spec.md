---
activity_id: mod-w11.lab.act-01
component: mod-w11.lab
content_version: "1.1"   # TPL-17 minor: jumlah digit domain dan batas int() pada teks digit panjang (W11-F05)
variants: [mod-w11.lab.act-01.vA, mod-w11.lab.act-01.vB]
competencies: [comp-w11-compare-01, comp-w11-if-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W11 · Aktivitas 1 — Tarif dengan if–else dan Perbandingan

## Tujuan

Menulis program yang memilih satu dari dua tarif dengan `if`–`else` berdasarkan sebuah ambang, lalu memberi potongan bila kode yang dimasukkan **sama persis** (setelah dinormalisasi) dengan kode yang berlaku.

## Prasyarat

Pelajaran 1 (perbandingan, `==` pada teks, normalisasi), Pelajaran 3 (`if`–`else`, nilai batas).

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

**Ingat:** "di bawah 12" berarti `< 12`, jadi usia 12 sudah dewasa; uji nilai batas dan nilai tepat di bawahnya (pelajaran 3). `==` membandingkan teks persis, sedangkan `in` memeriksa potongan teks: `"HEMAT" in "HEMAT10"` bernilai `True`, padahal kodenya berbeda (pelajaran 1).

## Soal per varian

### Varian A — Tiket wahana

Wahana permainan menjual tiket anak (usia di bawah 12 tahun) seharga 20000 dan tiket dewasa (usia 12 tahun ke atas) seharga 35000. Pengunjung yang menyebut kode promo `HEMAT` mendapat potongan 5000. Petugas mengetik kode apa adanya: kadang huruf kecil, kadang dengan spasi di tepi.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | usia | bilangan bulat 0–99, ditulis dengan 1–2 digit ASCII, dijamin sah |
| 2 | kode promo | teks ASCII apa pun (boleh kosong, huruf kecil, atau berspasi di tepi); promo berlaku hanya bila kode, setelah spasi tepi dibuang dan diubah ke huruf besar, **sama persis** dengan `HEMAT` |

Keluaran: tepat dua baris, berurutan:

```text
tiket: <anak atau dewasa>
harga: <harga setelah potongan bila promo berlaku>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian A** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
8
hemat
```

Keluaran yang diharapkan:

```text
tiket: anak
harga: 15000
```

### Varian B — Ongkos kirim

Jasa kirim membedakan paket ringan (berat di bawah 5 kg) dengan ongkir 9000 dan paket berat (5 kg ke atas) dengan ongkir 16000. Pelanggan yang menyebut kode `KIRIM` mendapat potongan 4000. Petugas mengetik kode apa adanya: kadang huruf kecil, kadang dengan spasi di tepi.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | berat (kg) | bilangan bulat 1–50, ditulis dengan 1–2 digit ASCII, dijamin sah |
| 2 | kode diskon | teks ASCII apa pun (boleh kosong, huruf kecil, atau berspasi di tepi); diskon berlaku hanya bila kode, setelah spasi tepi dibuang dan diubah ke huruf besar, **sama persis** dengan `KIRIM` |

Keluaran: tepat dua baris, berurutan:

```text
paket: <ringan atau berat>
ongkir: <ongkir setelah potongan bila diskon berlaku>
```

(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)

**Test varian B** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
3
kirim
```

Keluaran yang diharapkan:

```text
paket: ringan
ongkir: 5000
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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-COMPARE (perbandingan dan normalisasi teks), R-IF (`if`–`else`, batas).
