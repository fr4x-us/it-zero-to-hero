---
activity_id: mod-w09.lab.act-03
component: mod-w09.lab
content_version: "1.0"
variants: [mod-w09.lab.act-03.vA, mod-w09.lab.act-03.vB]
competencies: [comp-w09-error-01, comp-w09-program-01, comp-w09-input-01]
max_points: 30
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W9 · Aktivitas 3 — Membaca Pesan Error dan Memperbaiki Program

## Tujuan

Memperbaiki **program awal** yang berisi beberapa kesalahan dengan membaca **jenis error** dan **nomor baris**, satu perbaikan setiap kali, lalu memastikan program benar untuk **seluruh domain masukan**, termasuk bilangan desimal.

## Prasyarat

Pelajaran 3 (`int()` vs `float()`, domain masukan), Pelajaran 4 (membaca error, awakutu sistematis).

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

**Cara kerja yang disarankan (pelajaran 4 §7):** jalankan program awal → baca jenis error di baris terakhir pesan → temukan nomor baris (untuk `SyntaxError`, periksa juga baris sebelumnya) → perbaiki **satu** hal → jalankan lagi. Setelah tidak ada error, **bandingkan dengan domain masukan**: apakah program masih benar bila masukannya bilangan desimal? Program yang lolos test terlihat belum tentu lolos test tersembunyi.

Program awal sengaja memuat lebih dari satu jenis kesalahan. Python hanya melaporkan error **pertama** yang ditemukannya, jadi kamu akan melihat error berikutnya setelah memperbaiki yang pertama. Program awal **sendiri** mendapat 0 poin pada semua test.

## Soal per varian

### Varian A — Persegi panjang

Program menghitung luas dan keliling persegi panjang.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | panjang | bilangan **desimal** > 0, paling banyak 2 angka di belakang titik (bilangan bulat juga boleh, mis. `4`) |
| 2 | lebar | idem |

Keluaran: tepat dua baris, berurutan:

```text
luas: <panjang × lebar>
keliling: <2 × (panjang + lebar)>
```

**Program awal (berisi kesalahan; perbaiki, jangan tulis ulang dari nol):**

```python
# Program menghitung luas dan keliling persegi panjang
panjang = int(input())
lebar = int(input()
luas = panjang * lebar
keliling = 2 * (panjang + lebr)
print("luas:", luas)
print("keliling:", keliling)
```

**Test varian A** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
4
3
```

Keluaran yang diharapkan:

```text
luas: 12.0
keliling: 14.0
```

### Varian B — Belanja buah

Program menghitung total harga buah dan kembalian.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | berat buah (kg) | bilangan **desimal** > 0, paling banyak 2 angka di belakang titik (bilangan bulat juga boleh, mis. `2`) |
| 2 | harga per kg (rupiah) | bilangan bulat ≥ 1, tanpa pemisah ribuan |
| 3 | uang yang dibayarkan (rupiah) | bilangan bulat, tidak kurang dari total harga, tanpa pemisah ribuan |

Keluaran: tepat dua baris, berurutan:

```text
total: <berat × harga per kg>
kembalian: <uang dibayarkan − total>
```

**Program awal (berisi kesalahan; perbaiki, jangan tulis ulang dari nol):**

```python
# Program menghitung total harga buah dan kembalian
berat = int(input())
harga_per_kg = int(input())
bayar = int(input())
total = berat * harga_per_kg
kembalian = bayar - totl
print("total:", total
print("kembalian:", kembalian)
```

**Test varian B** (3 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
2
20000
50000
```

Keluaran yang diharapkan:

```text
total: 40000.0
kembalian: 10000.0
```

## Yang diserahkan

Satu program Python (satu berkas): program awal yang sudah diperbaiki. Struktur boleh diubah sedikit selama keluaran sama persis; tidak perlu mempertahankan kesalahan. Tidak perlu menyerahkan catatan error (catatan opsional tidak dinilai).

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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-ERROR (membaca error, awakutu), R-INPUT (`int()` vs `float()` dan domain), R-PROG (urutan eksekusi).
