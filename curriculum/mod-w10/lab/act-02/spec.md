---
activity_id: mod-w10.lab.act-02
component: mod-w10.lab
content_version: "2.0"
variants: [mod-w10.lab.act-02.vA, mod-w10.lab.act-02.vB]
competencies: [comp-w10-convert-01, comp-w10-fstring-01, comp-w10-list-01]
max_points: 40
estimated_minutes: 50
lab_kind: python
checks_file: checks.yaml
---

# Lab W10 · Aktivitas 2 — Memecah Baris Data (split, konversi, isdigit, f-string :.2f)

## Tujuan

Menulis program yang memecah satu baris data dengan `split(";")`, membersihkan setiap bagian, mengonversi tiga bilangan, menghitung rata-rata yang ditampilkan dengan tepat dua angka di belakang titik, dan memeriksa apakah sebuah kode berupa angka dengan `isdigit()`.

## Prasyarat

Pelajaran 1 (konversi, isdigit), Pelajaran 2 (split, strip), Pelajaran 3 (f-string `:.2f`), Pelajaran 4 (list hasil split, `len`).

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

**Ingat:** `split(";")` tidak membuang spasi di sekitar `;`; spasi bukan digit, jadi `" 12 ".isdigit()` bernilai `False` (pelajaran 1–2). Rata-rata dibagi **tiga nilai**, bukan banyak bagian. `int()` menerima spasi di tepi, tetapi `isdigit()` tidak. Baris `kode berupa angka` adalah **pemeriksaan manual**: programmu menampilkan hasil `isdigit()`, dan pembaca keluaran yang menilainya; program W10 belum dapat memilih langkah berdasarkan hasil itu (validasi otomatis memakai `if`, W11). Kode kelas/toko hanya diperiksa bentuknya dan tidak dikonversi. Batas enam digit berlaku pada tiga token nilai/penjualan yang dikonversi, bukan pada kode.

## Soal per varian

### Varian A — Baris nilai siswa

Satu baris berisi nama siswa, tiga nilai ulangan, dan kode kelas, dipisah tanda `;`.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | `nama;nilai1;nilai2;nilai3;kode` | tepat 5 bagian; boleh ada spasi di sekitar setiap bagian; nilai bilangan bulat 0–100; kode teks tanpa `;` |

Keluaran: tepat empat baris, berurutan:

```text
nama: <nama tanpa spasi tepi>
jumlah data: <banyak bagian hasil split>
rata-rata: <rata-rata tiga nilai, tepat 2 angka di belakang titik>
kode berupa angka: <True atau False: apakah kode (tanpa spasi tepi) seluruhnya digit>
```

**Test varian A** (4 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |
| 4 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
Andi;85;90;78;K07
```

Keluaran yang diharapkan:

```text
nama: Andi
jumlah data: 5
rata-rata: 84.33
kode berupa angka: False
```

### Varian B — Baris penjualan toko

Satu baris berisi nama toko, penjualan tiga hari, dan kode toko, dipisah tanda `;`.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | `toko;hari1;hari2;hari3;kode` | tepat 5 bagian; boleh ada spasi di sekitar setiap bagian; penjualan bilangan bulat 0–1000; kode teks tanpa `;` |

Keluaran: tepat empat baris, berurutan:

```text
toko: <nama toko tanpa spasi tepi>
jumlah data: <banyak bagian hasil split>
rata-rata penjualan: <rata-rata tiga hari, tepat 2 angka di belakang titik>
kode berupa angka: <True atau False: apakah kode (tanpa spasi tepi) seluruhnya digit>
```

**Test varian B** (4 test × 10 poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):

| Test | Jenis | Poin |
|---|---|---|
| 1 | terlihat | 10 |
| 2 | tersembunyi | 10 |
| 3 | tersembunyi | 10 |
| 4 | tersembunyi | 10 |

Test 1 (terlihat). Masukan (stdin):

```text
Toko Maju;12;15;9;T01
```

Keluaran yang diharapkan:

```text
toko: Toko Maju
jumlah data: 5
rata-rata penjualan: 12.00
kode berupa angka: False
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

Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). Materi remedial: R-CONVERT (isdigit sebelum konversi), R-STRING (split, strip), R-FSTRING (`:.2f`).
