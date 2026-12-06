# Lab 03 — Memutakhirkan dan mengaudit toko

ID `mod-w13.lab.act-03` · versi 1.0 · 50 menit nominal (sesi fleksibel).

## Tujuan dan prasyarat

Buktikan perubahan hanya mengenai sasaran, lalu pindahkan pola peringkat dan hitungan nol ke laporan. Baca pelajaran terkait dan pahami satu baris per entitas.

## Cara mengerjakan

Pakai hanya varian yang ditampilkan untuk attempt ini. Setiap C adalah satu isian SQL dan dijalankan dari fixture awalnya sendiri. Tabel di bawah adalah snapshot latihan yang terlihat; fixture penilaian lain memakai skema sama dan isi berbeda. Semua data sintetis dan offline. Jangan menjadikan urutan tabel di halaman ini sebagai urutan hasil kueri.

```sql
CREATE TABLE pelanggan (id INTEGER PRIMARY KEY, nama TEXT NOT NULL, kota TEXT);
CREATE TABLE produk (id INTEGER PRIMARY KEY, nama TEXT NOT NULL, kategori TEXT NOT NULL, harga INTEGER NOT NULL, stok INTEGER NOT NULL);
CREATE TABLE pesanan (id INTEGER PRIMARY KEY, pelanggan_id INTEGER NOT NULL REFERENCES pelanggan(id), tanggal TEXT NOT NULL, status TEXT NOT NULL, catatan TEXT);
CREATE TABLE item_pesanan (id INTEGER PRIMARY KEY, pesanan_id INTEGER NOT NULL REFERENCES pesanan(id), produk_id INTEGER NOT NULL REFERENCES produk(id), jumlah INTEGER NOT NULL);
```

## Contoh terlihat, 0 poin

Di skema lain, tabel `loket(id,nama)` berisi (13, Informasi) dan (17, Tiket). `SELECT nama FROM loket WHERE id = 17;` menghasilkan satu kolom dan satu baris berisi Tiket. Ini latihan membaca bentuk hasil, bukan data dinilai.

## Varian A — masukan terlihat

### Tabel `pelanggan`

| id | nama | kota |
| --- | --- | --- |
| 14 | Intan | Bogor |
| 11 | Galih | Solo |
| 16 | Sari | Bogor |
| 12 | Bayu | NULL |
| 13 | Dini | Kupang |

### Tabel `produk`

| id | nama | kategori | harga | stok |
| --- | --- | --- | --- | --- |
| 105 | Kertas | tulis | 18 | 6 |
| 101 | Binder | tulis | 30 | 4 |
| 106 | Map | arsip | 30 | 0 |
| 102 | Pena | tulis | 30 | 5 |
| 104 | Kotak | arsip | 45 | 7 |
| 103 | Klip | tulis | 14 | 0 |

### Tabel `pesanan`

| id | pelanggan_id | tanggal | status | catatan |
| --- | --- | --- | --- | --- |
| 1003 | 14 | 2026-02-07 | selesai | NULL |
| 1006 | 14 | 2026-02-03 | baru | kirim |
| 1004 | 11 | 2026-02-05 | selesai | NULL |
| 1002 | 14 | 2026-02-05 | selesai | loket |
| 1001 | 16 | 2026-02-01 | batal | NULL |
| 1005 | 11 | 2026-02-09 | baru | ambil |

### Tabel `item_pesanan`

| id | pesanan_id | produk_id | jumlah |
| --- | --- | --- | --- |
| 10007 | 1003 | 105 | 9 |
| 10002 | 1003 | 105 | 9 |
| 10006 | 1006 | 101 | 16 |
| 10003 | 1004 | 102 | 6 |
| 10001 | 1002 | 106 | 4 |
| 10005 | 1001 | 104 | 10 |
| 10004 | 1005 | 101 | 3 |

### Isian yang diserahkan

| ID | Tugas | Poin |
|---|---|---:|
| C01 | Buat tabel catat_kemas dengan kolom id INTEGER dan label TEXT (dalam urutan itu). Untuk latihan desain, pertimbangkan kunci primer id dan label wajib terisi. Isi satu baris (900, 'Kemas'); kirim kedua pernyataan. | 5 |
| C02 | Tambahkan satu produk ke tabel produk: id 900, nama 'Paket Uji', kategori 'promosi', harga 26, stok 8. Jangan mengubah baris lain. | 5 |
| C03 | Setel stok menjadi 8 hanya untuk produk yang stoknya 0. Penilaian membandingkan seluruh tabel produk. | 5 |
| C04 | Hapus dari item_pesanan hanya baris dengan jumlah lebih kecil atau sama dengan 4. Sisakan seluruh baris lain. | 5 |
| C05 | Dari semua pesanan yang punya item, tampilkan tanggal dan total_unit (jumlah unit) untuk tiga tanggal teratas: total menurun, pemutus seri tanggal terdahulu dahulu. | 5 |
| C06 | Tampilkan id pelanggan dan jumlah_order, termasuk pelanggan dengan nol pesanan, ID menaik. Hitung baris pesanan nyata untuk tiap pelanggan. | 5 |

## Varian B — masukan terlihat

### Tabel `pelanggan`

| id | nama | kota |
| --- | --- | --- |
| 34 | Intan | Malang |
| 31 | Galih | Kediri |
| 36 | Sari | Malang |
| 32 | Bayu | NULL |
| 33 | Dini | Padang |

### Tabel `produk`

| id | nama | kategori | harga | stok |
| --- | --- | --- | --- | --- |
| 305 | Wadah | dapur | 19 | 6 |
| 301 | Tutup | dapur | 33 | 4 |
| 306 | Sikat | bersih | 33 | 0 |
| 302 | Gelas | dapur | 33 | 5 |
| 304 | Kendi | dapur | 49 | 7 |
| 303 | Lap | bersih | 13 | 0 |

### Tabel `pesanan`

| id | pelanggan_id | tanggal | status | catatan |
| --- | --- | --- | --- | --- |
| 3003 | 34 | 2026-06-07 | selesai | NULL |
| 3006 | 34 | 2026-06-03 | baru | kirim |
| 3004 | 31 | 2026-06-05 | selesai | NULL |
| 3002 | 34 | 2026-06-05 | selesai | loket |
| 3001 | 36 | 2026-06-01 | batal | NULL |
| 3005 | 31 | 2026-06-09 | baru | ambil |

### Tabel `item_pesanan`

| id | pesanan_id | produk_id | jumlah |
| --- | --- | --- | --- |
| 30007 | 3003 | 305 | 10 |
| 30002 | 3003 | 305 | 10 |
| 30006 | 3006 | 301 | 15 |
| 30003 | 3004 | 302 | 4 |
| 30001 | 3002 | 306 | 7 |
| 30005 | 3001 | 304 | 11 |
| 30004 | 3005 | 301 | 4 |

### Isian yang diserahkan

| ID | Tugas | Poin |
|---|---|---:|
| C01 | Buat tabel catat_rak dengan kolom id INTEGER dan label TEXT (dalam urutan itu). Untuk latihan desain, pertimbangkan kunci primer id dan label wajib terisi. Isi satu baris (901, 'Rak'); kirim kedua pernyataan. | 5 |
| C02 | Tambahkan satu produk ke tabel produk: id 901, nama 'Set Uji', kategori 'promosi', harga 26, stok 9. Jangan mengubah baris lain. | 5 |
| C03 | Setel stok menjadi 9 hanya untuk produk yang stoknya 0. Penilaian membandingkan seluruh tabel produk. | 5 |
| C04 | Hapus dari item_pesanan hanya baris dengan jumlah lebih kecil atau sama dengan 5. Sisakan seluruh baris lain. | 5 |
| C05 | Dari semua pesanan yang punya item, tampilkan tanggal dan total_unit (jumlah unit) untuk tiga tanggal teratas: total menurun, pemutus seri tanggal terdahulu dahulu. | 5 |
| C06 | Tampilkan id pelanggan dan jumlah_order, termasuk pelanggan dengan nol pesanan, ID menaik. Hitung baris pesanan nyata untuk tiap pelanggan. | 5 |

## Penilaian dan langkah berikutnya

Maksimum 30 poin, bilangan bulat. Satu pemeriksaan bernilai penuh
bila bentuk dan hasil cocok pada **kedua** fixture. Pemeriksaan lain tetap
dinilai terpisah. Urutan dan jumlah kolom harus tepat; alias hanya diperiksa
jika diminta. Bila urutan baris tidak diminta, gunakan multiset. Hasil
integer dan teks dibedakan. Kueri setara diterima berdasarkan hasil yang
diminta. Untuk DML, periksa tabel akhir dan baris yang harus tetap sama.
Contoh terlihat bernilai 0. Hasil fixture tersembunyi tidak ditampilkan di
sini; umpan balik menyebut status pemeriksaan dan jenis kasus, tanpa
mengungkap masukan atau keluaran tersembunyi.

Jawaban kosong atau tidak terbaca membuat isian itu gagal. Sintaks salah,
pernyataan di luar subset, dan hasil salah juga gagal pada pemeriksaannya.
Kegagalan evaluator atau konten berstatus EVALUATION_ERROR dan diulang
dari submission yang sama. Basis latihan terpisah dan reset per evaluasi;
mekanisme SQLite Android dan isolasi belum diverifikasi. Jangan menggunakan
ATTACH, PRAGMA, ekstensi atau fitur di luar KA-04.

Kerjakan semua tiga aktivitas dalam satu attempt lab (RA-1). Konfirmasi
penyerahan tiap aktivitas; latihan/jalankan contoh berbeda dari
penyerahan bernilai. Bila belum memenuhi ambang, lihat remedial dan
coba attempt baru dengan pilihan varian sesuai VA-2.
