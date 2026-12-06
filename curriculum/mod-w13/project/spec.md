# Mini-project W13 — Laporan toko

ID `mod-w13.project` · versi 1.0 · estimasi 90 menit dalam sesi fleksibel.

## Skenario dan tujuan

Pemilik toko ingin mengetahui pelanggan tanpa pesanan, volume per pelanggan,
dan tanggal sibuk tanpa menyamakan banyak baris dengan banyak pelanggan.
Tulis lima kueri baca terpisah. Catatan NULL, duplikat hasil, dan nilai seri
adalah bagian kasus nyata yang harus ditangani.

## Skema dan fixture awal

```sql
CREATE TABLE pelanggan (id INTEGER PRIMARY KEY, nama TEXT NOT NULL, kota TEXT);
CREATE TABLE produk (id INTEGER PRIMARY KEY, nama TEXT NOT NULL, kategori TEXT NOT NULL, harga INTEGER NOT NULL, stok INTEGER NOT NULL);
CREATE TABLE pesanan (id INTEGER PRIMARY KEY, pelanggan_id INTEGER NOT NULL REFERENCES pelanggan(id), tanggal TEXT NOT NULL, status TEXT NOT NULL, catatan TEXT);
CREATE TABLE item_pesanan (id INTEGER PRIMARY KEY, pesanan_id INTEGER NOT NULL REFERENCES pesanan(id), produk_id INTEGER NOT NULL REFERENCES produk(id), jumlah INTEGER NOT NULL);
```

### Tabel `pelanggan`

| id | nama | kota |
| --- | --- | --- |
| 54 | Intan | Manado |
| 51 | Galih | Bitung |
| 56 | Sari | Manado |
| 52 | Bayu | NULL |
| 53 | Dini | Medan |

### Tabel `produk`

| id | nama | kategori | harga | stok |
| --- | --- | --- | --- | --- |
| 505 | Senter | daya | 22 | 6 |
| 501 | Baterai | daya | 36 | 4 |
| 506 | Tali | ikat | 36 | 0 |
| 502 | Lampu | daya | 36 | 5 |
| 504 | Kabel | daya | 55 | 7 |
| 503 | Saklar | ikat | 15 | 0 |

### Tabel `pesanan`

| id | pelanggan_id | tanggal | status | catatan |
| --- | --- | --- | --- | --- |
| 5003 | 54 | 2026-10-07 | selesai | NULL |
| 5006 | 54 | 2026-10-03 | baru | kirim |
| 5004 | 51 | 2026-10-05 | selesai | NULL |
| 5002 | 54 | 2026-10-05 | selesai | loket |
| 5001 | 56 | 2026-10-01 | batal | NULL |
| 5005 | 51 | 2026-10-09 | baru | ambil |

### Tabel `item_pesanan`

| id | pesanan_id | produk_id | jumlah |
| --- | --- | --- | --- |
| 50007 | 5003 | 505 | 13 |
| 50002 | 5003 | 505 | 13 |
| 50006 | 5006 | 501 | 21 |
| 50003 | 5004 | 502 | 6 |
| 50001 | 5002 | 506 | 8 |
| 50005 | 5001 | 504 | 14 |
| 50004 | 5005 | 501 | 6 |


## Deliverable dan kriteria

Masukkan satu SELECT SQLite (subset KA-04) per isian Q1–Q5, tanpa DML atau
perintah tambahan. Pastikan bentuk kolom dan urutan memenuhi kebutuhan
laporan. Lengkapi lima soal alasan K4 yang disediakan terpisah saat
penilaian proyek. Fixture kedua menggunakan skema yang sama dengan data
berbeda; menyalin hasil yang terlihat tidak memenuhi tugas.

| Isian | Kebutuhan |
|---|---|
| Q1 | Tampilkan pelanggan_id dan total_unit (jumlah unit), hanya pelanggan yang memiliki item pesanan, pelanggan_id menaik. |
| Q2 | Tampilkan ID dan nama pelanggan tanpa satu pun pesanan (label kolom id dan nama), ID menaik. |
| Q3 | Tampilkan tanggal dan total_unit untuk tiga tanggal dengan jumlah unit tertinggi dari semua pesanan beritem, total menurun lalu tanggal menaik. |
| Q4 | Dari produk berstok positif, tampilkan kategori, minimum harga (termurah), dan maksimum harga (termahal), hanya kategori dengan minimal dua produk yang tersedia; urutkan kategori menaik. |
| Q5 | Untuk tiap baris item berjumlah minimal 2 pada pesanan selesai, tampilkan nama produk (alias nama_produk) lalu tanggal pesanan. Pertahankan duplikat; urutan baris bebas. |

## Panduan kerja (tanpa jawaban)

1. Tentukan makna satu baris output untuk masing-masing Q.
2. Pilih tabel, prediksi efek pasangan ganda dan NULL, serta tentukan
   batas ranking sebelum mencoba contoh.
3. Uji hasil contoh dengan baris kontrol. Periksa jumlah/urutan kolom
   dan alias bila diminta, kemudian konfirmasi pengiriman.
4. Isi alasan terstruktur K4 secara terpisah. Bukti dinilai dari hasil
   kueri, bentuk deliverable, dan jawaban K4; pernyataan “sudah selesai”
   maupun refleksi tidak memperoleh poin.

Contoh bentuk yang diterima pada data lain: satu pernyataan baca dengan
kolom berlabel sesuai instruksi. Dua pernyataan berbeda dalam satu isian,
pengulangan label yang salah, atau data keluaran diketik sebagai pengganti
kueri tidak memenuhi kontrak.

## Skor, umpan balik dan remedial

| Kriteria | Maksimum | Perhitungan |
|---|---:|---|
| K1 kebenaran fungsional | 60 | Lima kali 12, hasil bertipe pada kedua fixture |
| K2 kelengkapan | 20 | Lima kali 4, satu isian SQL baca yang sah per deliverable |
| K3 struktur dan format | 10 | Lima kali 2, jumlah dan susunan kolom serta alias yang diminta |
| K4 penjelasan | 10 | Lima soal CE-S1 kali 2, penuh atau nol tiap soal |

Pemeriksaan independen mengikuti MR-2. Kueri setara diterima jika memenuhi
kontrak keluaran. Kegagalan evaluator diulang dari submission yang sama
(IE-2); bukan penalti akademik. Hasil dan arahan tampil setelah evaluasi
sesuai kebijakan, tanpa data fixture tersembunyi. Remedial MPV-A memakai
brief yang sama dan membuat attempt baru dari salinan submission lama.

Pola Q1–Q3 menyiapkan pekerjaan W16: jumlah per entitas, induk tanpa anak,
dan tiga kelompok dengan pemutus seri. Fixture di sini tetap bertema toko.
W16 akan memakai skema `modul`/`sesi` di D-33 B.1a. Tidak ada prasyarat
Python untuk proyek ini. Evaluasi SQLite desktop tidak memverifikasi runtime
Android atau isolasi database aplikasi.
