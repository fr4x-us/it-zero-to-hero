---
activity_id: mod-w10.lab.act-01
component: mod-w10.lab
content_version: "1.1"
variants: [mod-w10.lab.act-01.vA, mod-w10.lab.act-01.vB]
competencies: [comp-w10-string-01, comp-w10-fstring-01, comp-w10-type-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W10 · Aktivitas 1 — Kartu Nama dan Label (strip, upper, len, indeks, slicing)

## Tujuan

Menulis program yang membersihkan dua baris teks dengan `strip()`, lalu menampilkan teks dalam huruf besar, huruf pertamanya (indeks 0), panjangnya (`len`), dan potongan tiga huruf pertama (slicing).

## Prasyarat

Pelajaran 2 (teks, indeks, slicing, metode), Pelajaran 3 (f-string).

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

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa (ASCII): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam domain ini, teks yang sudah di-`strip()` dan bernilai `True` untuk `isdigit()` selalu dapat diubah dengan `int()`. Di luar domain ini jaminan itu tidak berlaku: Python juga menganggap karakter seperti `²` sebagai digit (`"²".isdigit()` bernilai `True`), tetapi `int("²")` menghasilkan `ValueError` (pelajaran 1).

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

**Ingat:** indeks dimulai dari 0 (W8 `A[1]` = Python `a[0]`), dan slicing `[a:b]` berhenti **sebelum** indeks `b` (pelajaran 2). Panjang dihitung **setelah** spasi tepi dibuang.

## Soal per varian

### Varian A — Kartu nama

Panitia mencetak kartu nama peserta. Data diketik tergesa-gesa, sehingga kadang ada spasi berlebih di awal atau akhir.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | nama peserta | teks berisi minimal satu huruf; boleh ada spasi di awal/akhir; spasi di tengah dipertahankan |
| 2 | kota asal | teks minimal tiga huruf setelah spasi tepi dibuang; boleh ada spasi di awal/akhir |

Keluaran: tepat empat baris, berurutan:

```text
nama: <nama tanpa spasi tepi, huruf besar semua>
inisial: <huruf pertama nama, huruf besar>
panjang nama: <banyak karakter nama tanpa spasi tepi>
kode kota: <tiga huruf pertama kota, huruf besar>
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
  Budi Santoso
bandung
```

Keluaran yang diharapkan:

```text
nama: BUDI SANTOSO
inisial: B
panjang nama: 12
kode kota: BAN
```

### Varian B — Label produk

Toko mencetak label produk. Data diketik tergesa-gesa, sehingga kadang ada spasi berlebih di awal atau akhir.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | nama produk | teks berisi minimal satu huruf; boleh ada spasi di awal/akhir; spasi di tengah dipertahankan |
| 2 | kategori | teks minimal tiga huruf setelah spasi tepi dibuang; boleh ada spasi di awal/akhir |

Keluaran: tepat empat baris, berurutan:

```text
produk: <nama produk tanpa spasi tepi, huruf besar semua>
huruf awal: <huruf pertama nama produk, huruf besar>
panjang nama produk: <banyak karakter nama produk tanpa spasi tepi>
kode kategori: <tiga huruf pertama kategori, huruf besar>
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
  Pensil Warna
alat tulis
```

Keluaran yang diharapkan:

```text
produk: PENSIL WARNA
huruf awal: P
panjang nama produk: 12
kode kategori: ALA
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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-STRING (indeks, slicing, metode), R-FSTRING (bentuk keluaran).
