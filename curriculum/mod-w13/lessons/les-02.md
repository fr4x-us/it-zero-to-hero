---
lesson_id: mod-w13.les-02
practice_id: mod-w13.prac-02
content_version: '1.0'
duration_minutes: 40
competencies:
- comp-w13-filter-01
- comp-w13-group-01
prerequisites:
- mod-w13.les-01
accessibility:
  alt_text: Data dan urutan langkah demi langkah ditulis sebagai tabel dan teks; tanpa warna.
  language: id
  tables_with_core_data: true
  english_terms: Dijelaskan dalam konteks dan glosarium
---
# 2. Nilai hilang, agregasi, dan peringkat

## Tujuan dan manfaat

Prediksi efek NULL pada penyaringan dan agregat; bedakan filter baris dari
filter kelompok; buat laporan top-N yang dapat diulang ketika ada nilai seri.
Ringkasan yang salah dapat tampak wajar pada satu dataset kecil.

## NULL dan tiga nilai kebenaran

`NULL` berarti nilai tidak ada atau belum diketahui. Bila `durasi` NULL,
`durasi >= 30` tidak bernilai benar atau salah, melainkan *unknown* (tak
diketahui). `NOT unknown` tetap unknown, bukan benar. `WHERE` hanya
mempertahankan **true**. Karena itu `durasi = NULL` dan `durasi <> NULL`
bukan tes keberadaan. Gunakan `IS NULL` atau `IS NOT NULL`.

| ekspresi | jika durasi = NULL |
|---|---|
| durasi >= 30 | unknown |
| NOT (durasi >= 30) | unknown |
| durasi IS NULL | benar |
| durasi IS NOT NULL | salah |
| durasi IS NULL OR durasi >= 30 | benar |

Jika ingin memasukkan catatan hilang sebagai kategori tersendiri, tulis itu
dalam persyaratan. Memperlakukan nilai hilang sebagai nol biasanya mengubah
makna, misalnya peserta yang tak tercatat durasinya bukan peserta berdurasi nol.

## Dari baris ke kelompok

Dalam capstone kelak, tingkat perincian laporan berubah dari satu sesi
menjadi satu modul atau tanggal. Latih pola ini dengan kunjungan ruang
perpustakaan, tanpa Python. Skala menit memakai bilangan bulat.

| id | ruang | menit |
|---:|---|---:|
| 4 | Zeta | 25 |
| 3 | Beta | 18 |
| 2 | Alfa | 30 |
| 6 | Gama | 25 |
| 7 | Alfa | NULL |
| 9 | Beta | 7 |
| 8 | Delta | 10 |

Untuk Alfa, `COUNT(*)` = 2, `COUNT(menit)` = 1, `SUM(menit)` = 30,
`AVG(menit)` = 30, dan `MIN(menit)` = `MAX(menit)` = 30. COUNT kolom,
SUM, AVG, MIN, dan MAX mengabaikan NULL; bila tidak ada nilai non-NULL,
SUM/AVG/MIN/MAX menghasilkan NULL, COUNT kolom menghasilkan 0. COUNT(*)
menghitung baris termasuk yang berisi NULL. Tanpa `GROUP BY` agregat
merangkum set masukan sebagai satu kelompok; dengan pengelompokan, tiap
kunci kelompok menghasilkan satu baris.

```sql
SELECT ruang, SUM(menit) AS total_menit
FROM kunjungan
GROUP BY ruang
HAVING SUM(menit) >= 20
ORDER BY total_menit DESC, ruang ASC
LIMIT 3;
```

Langkah logis: `FROM` → `WHERE` bila ada → kelompok/agregat → `HAVING` →
kolom keluaran → `ORDER BY` → `LIMIT`. Ini cara menalar hasil, bukan urutan
internal yang wajib dipakai mesin. Tanpa filter baris, semua catatan masuk
kelompok. HAVING mengeluarkan Delta dengan total 10. Urutannya Alfa 30,
Beta 25, Gama 25, Zeta 25; LIMIT memilih tiga pertama. Tanpa kunci kedua,
baris pada peringkat ketiga belum ditentukan. Karena masing-masing ruang
hanya punya satu baris setelah GROUP BY, ruang adalah tie-break unik.

Gunakan `WHERE menit >= 10` jika sesi di bawah 10 sendiri harus dibuang.
Itu akan mengubah Beta menjadi 18, berbeda dari menguji total Beta dengan
HAVING. Setiap kolom biasa dalam SELECT sebaiknya menjadi kunci GROUP BY;
jangan mengandalkan SQLite memilih salah satu ID dari kelompok. Untuk
laporan rata-rata dua desimal, pakai `ROUND(AVG(menit), 2) AS rata_menit`.
Penilaian memakai skala tepat dua desimal (mis. 12.50). SQLite dapat
menampilkan 12.5 sebagai angka; aturan perbandingan dokumentasi membentuk
skala, dan tidak membandingkan real mentah atau mengubah kolom menjadi teks
dengan fungsi lain.

## Latihan terbimbing (`prac-02`, tidak dinilai)

1. Untuk Beta, hitung `COUNT(*)`, `COUNT(menit)`, SUM, MIN, MAX, dan rata-rata
   dua desimal. Ulangi hitungan COUNT bila menit 7 menjadi NULL.
2. Pilih tiga ruang dengan rata-rata tertinggi. Tulis kunci pemutus seri dan
   jelaskan apakah memakai `AVG` atau alias hasil pembulatan untuk peringkat.
   Anggap instruksi memeringkat nilai yang dilaporkan setelah pembulatan.
3. Tambah catatan NULL pertama untuk ruang Epsilon. Prediksi hasil
   `HAVING SUM(menit) >= 0` untuk Epsilon.

## Cek pemahaman

Mengapa dua laporan dengan jumlah baris sama dapat memiliki peringkat
berbeda? Di mana posisi DISTINCT berbeda dari GROUP BY?

## Pembahasan latihan (setelah mencoba)

1. Beta: 2, 2, 25, 7, 18, 12.50. Jika 7 menjadi NULL, COUNT(*) 2 dan
   COUNT(menit) 1. Mengganti NULL dengan 0 memberi penyebut yang berbeda.
2. Pakai `ROUND(AVG(menit), 2) AS rata`, `GROUP BY ruang`,
   `ORDER BY rata DESC, ruang ASC LIMIT 3`. Hasil Alfa 30.00, Gama 25.00,
   Zeta 25.00. Aturan peringkat harus eksplisit bila nilai mentah berbeda
   tetapi nilai setelah pembulatan sama.
3. SUM Epsilon adalah NULL; perbandingan dengan 0 unknown, jadi Epsilon
   tidak lolos. DISTINCT menghapus duplikasi tupel keluaran; GROUP BY
   membangun kelompok tempat agregat dihitung, termasuk menghitung ulang
   kontribusi baris duplikat.

## Ringkasan

Awali dengan tingkat perincian keluaran. Bedakan baris hilang dari nilai
hilang, lalu buktikan kunci terakhir membuat urutan unik. Uji seri yang
melintasi batas LIMIT.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| nilai hilang | null | Penanda ketiadaan nilai |
| agregasi | aggregation | Mengubah sekumpulan baris menjadi ringkasan |
| kelompok | group | Baris dengan nilai kunci pengelompokan yang sama |
| pemutus seri | tie-breaker | Kunci lanjutan untuk membedakan nilai urut yang sama |
