# Lab 1 — Kerangka dan navigasi halaman

ID `mod-w14.lab.act-01` · versi 1.0 · 45 menit. Prasyarat Pelajaran 1.

## Skenario dan langkah

Bantu pengunjung mencapai informasi tanpa menebak letak bagian. Buat satu
dokumen HTML untuk varian yang diberikan. Tulis kerangka dahulu, susun
judul, cocokkan fragmen dengan ID, lalu buat daftar langkah.

| Varian | Tujuan pertama | Tujuan kedua | Tujuan ketiga |
|---|---|---|---|
| A — Agenda ruang baca | Jam buka (`#jam`), bagian berjudul dengan informasi jam | Cara pinjam (`#pinjam`), bagian berjudul berisi tunjukkan kartu, pilih buku, catat tanggal kembali | Bantuan (`#bantuan`), informasi meja bantuan di penutup |
| B — Kunjungan galeri | Loket masuk (`#loket`), bagian berjudul dengan keterangan loket | Rute tur (`#rute`), bagian berjudul berisi ambil tiket, kenali penanda ruang, ikuti rute | Bantuan (`#bantuan`), informasi meja bantuan di penutup |

Gunakan satu judul utama tentang tema varianmu, nama tab yang informatif,
dan lang `id`. Beri ID unik pada setiap tujuan. Pastikan kedua heading
bagian sejajar dan gunakan ol untuk daftar tiga langkah.

## Contoh terlihat (0 poin)

Pada contoh wisata, `<a href="#peta">Peta</a>` dapat menuju
`<section id="peta">…</section>`. Mengganti href menjadi `#arah`
tanpa mengganti ID memutus tautan. Jika tautan dipindahkan keluar dari
nav, ia juga hilang dari hitungan navigasi meski ID-nya masih tepat.

## Penyerahan dan skor

Tempel satu dokumen pada isian aktivitas, lalu konfirmasi penyerahan.
Gunakan sumber lokal, tanpa skrip, data pribadi, atau tautan jaringan.

| ID | Syarat yang diperiksa | Poin |
|---|---|---:|
| C01 | Deklarasi HTML dan atribut bahasa terisi. | 5 |
| C02 | Satu head, satu body, satu title di dalam head. | 5 |
| C03 | Tepat satu h1 di dalam body. | 5 |
| C04 | Satu nav memuat ketiga a; tiap a punya href terisi. | 5 |
| C05 | Satu main memuat dua section ber-ID dan dua h2. | 5 |
| C06 | Satu ol pada main memuat seluruh tiga li. | 5 |

Model menguji keberadaan atribut dan hitungan menurut induknya.
Kecocokan fragmen/ID, kode bahasa, dan makna judul diperiksa saat
membaca sumber. Indentasi, pilihan teks yang tetap informatif, dan
pembungkusan tautan dapat berbeda selama properti terpenuhi. Jika
satu tautan keluar dari nav, diagnosis C04. Hasil evaluasi menunjukkan
status dan deskripsi kasus tanpa membuka kunci. Remedial memakai attempt
komponen baru mengikuti VA-2. Pratinjau offline bersifat opsional.
