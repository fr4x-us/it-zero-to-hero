# W13 — Bukti review mandiri penulis

| Field | Nilai |
|---|---|
| Penyusun dan reviewer mandiri | Codex Contributor B · CB-4.1 · 6 Desember 2026 |
| Dasar | Reservasi #57; baseline produksi `7f01f2a977db0d0e721e86047de24fd130ea6149`; INT-04 terintegrasi melalui `483ed8454eb8d2f5984cf56cd708a34e48083cef`; D-31, D-33, I54:K-1–K-5 |
| Dokumentasi | PRODUCED · konten dan bukti modul tercakup di bawah |
| Review independen dan penerimaan owner | Catatan ChatGPT atas revisi sebelumnya telah ditindaklanjuti. Review atas revisi ini dan penerimaan owner menunggu. |
| Runtime Android dan isolasi aplikasi | NOT VERIFIED · termasuk kompatibilitas SQLite perangkat dan LB-6/S-04. Workspace tidak menjalankan prototipe Android |
| Uji pelajar | NOT RUN · durasi adalah estimasi |

## Inventaris, cakupan, dan ambang

| Bagian | Hasil inventaris |
|---|---|
| Materi | 4 pelajaran berbahasa Indonesia, 4 latihan tidak dinilai, cek pemahaman, glosarium, pembahasan terpisah, teks alternatif untuk tabel/relasi |
| Theory | 20 slot × 2 varian · D1/D2/D3 = 8/8/4 · setiap kompetensi 3–4 slot · format 8/1/8/2/1 (TF-1–TF-5) |
| Laboratory | 3 aktivitas × 2 varian · 6/5/6 pemeriksaan per varian · 30/40/30 poin · 34 pemeriksaan bernilai total di bank |
| Mini-project | 5 kueri Laporan toko dan 5 alasan K4; MPV-A |
| Concept explanation | 6 slot × 2 varian, maksimal 3 + 3 + 3 + 3 + 4 + 4 = 20; CE-S2, CE-S3, CE-S4, CE-S5. CE-S1 dipakai pada K4 terpisah |
| Remedial | 6 paket latihan berdasarkan LO; pembahasan terpisah, VA-2/VA-4a, latihan tidak ber-XP |

Bobot akademik 30/40/20/10. Maksimum 56/100/100/20 dapat dicapai. Ambang
komponen tepat 42/75/75/15. Semua komponen tepat 75% hanya memberi total
75%, sehingga modul belum lulus. Contoh lulus tepat 80%: 42/56, 75/100,
100/100, 15/20 memberi 22,5 + 30 + 20 + 7,5 = 80. Bila teori turun
menjadi 41/56 sementara komponen lain maksimum, modul tetap gagal
syarat per-komponen meskipun bobot total di atas 80. Nilai akademik
memakai perbandingan rasional tanpa pembulatan penentu kelulusan.

HA-A: 150 + 45 + 150 + 90 + 30 + 15 = 480 menit. Teori: S=1.650 detik,
buffer 1.815 detik, 33 menit standar + 12 menit review; TA-B 50 menit,
di luar nominal. XP: 4×5 pelajaran + 4×10 latihan + 50+70+50+25 komponen
+ 50 milestone = 305 dari 13 identitas. Pengulangan tidak menambah award.

## Bukti QC-01–QC-13

| Gate | Status penulis | Bukti |
|---|---|---|
| QC-01 | PASS | Ambil kunci tiap slot, seluruh kueri acuan dan isian K2/K3 yang sesuai, plus lima alasan K4 benar. Theory dan concept dapat maksimum pada kedua varian. Pada lab, pemeriksaan independen dijalankan dari fixture awal per isian sehingga perubahan c02–c04 tidak bertabrakan. |
| QC-02 | PASS | MR-A 60+20+10+10. Q2 kosong kehilangan 12+4+2, total 82; seri Q3 salah kehilangan 12, total 88 bila bentuk dan alasan benar. Q5 kehilangan duplikat dan dua alasan salah: 100−12−4=84. Lima contoh dihitung dan dicocokkan. |
| QC-03 | N/A | W13 tidak memperkenalkan rumus konversi satuan. Pembulatan AVG adalah aturan hasil SQ-6, bukan konversi. |
| QC-04 | PASS penulis | Enam pasangan concept mempertahankan operasi dan pola kredit (register matriks). Pasangan teori mempertahankan difficulty, poin, bentuk, dan operasi; posisi kunci tunggal tersebar 5/5/5/5. Pasangan lab memakai jenis, jumlah, skor, visibilitas, dan batas yang setara pada data berbeda. Durasi dan kesetaraan belum diuji pada pelajar. |
| QC-05 | PASS | `les-01` membedakan tipe deklarasi dari penyimpanan SQLite; `les-02` menamai urutan logis, bukan rencana eksekusi mesin. `les-04` membatasi klaim isolasi. |
| QC-06 | PASS | Pelajaran memakai koleksi perpustakaan, kunjungan ruang, reservasi ruang, dan antrean, bukan fixture toko. Latihan remedial memakai alat musik, meter, meja, lemari, tiket, serta multiset terpisah. Contoh lab memakai loket berbeda dan bernilai nol. |
| QC-07 | PASS | C01–C06 / C01–C05 / C01–C06 sesuai metadata YAML. Q1–Q5 memiliki kolom/alias dan urutan sesuai rubrik. K2 menilai kelengkapan, K3 metadata bentuk, K4 alasan proyek; semuanya bergantung pada isian terkait. |
| QC-08 | PASS | Multiset menerima perubahan urutan saja, menolak hilangnya salinan. Integer 1 dan teks '1' dibedakan; NULL cocok dengan NULL dalam pembanding, bukan SQL. Contoh diterima: `DISTINCT kota` dan `GROUP BY kota` untuk proyeksi unik. Contoh ditolak: kueri tanpa DISTINCT atau salah cakupan. |
| QC-09 | PASS | Metadata memakai ID stabil, `key`, `accepted_answers`, `normalization`, `accepted_sequences`, `depends_on`, `expected_rows`, serta format SQL Lampiran A.2. |
| QC-10 | PASS | Harga tepat di batas bawah dan atas, stok nol dan non-nol, NULL, duplikat hasil, induk tanpa anak, dan saksi di luar lingkup UPDATE/DELETE. Peringkat tanggal memiliki seri yang melintasi posisi 3/4 pada enam dari enam fixture Lab 3 C05 dan proyek Q3. |
| QC-11 | PASS | V-L menampilkan fixture **terlihat** dan kebutuhan hasil, tanpa query acuan atau keluaran tersembunyi. Kunci, query acuan, dan fixture tersembunyi ada di V-E. Contoh non-skor memakai skema lain; umpan balik tersembunyi menyebut status dan kelas kasus saja. |
| QC-12 | N/A | Tidak ada satuan penyimpanan, prefix biner, atau konversi GB/GiB di W13. |
| QC-13 | PASS jalur; semantik mandiri | 35/35 konsep PASS, 0 OPEN, 0 GAP; register kesetaraan 6/6 dari penulis. Setiap konsep mempunyai satu lokasi wajib AB atau proyek tetap, sehingga pemilihan VA-2 tidak dapat menghindari konsep. Penghapusan bukti pada tiap baris secara terpisah menghasilkan 35/35 GAP. Anotasi cakupan dan kesetaraan bukan hasil reviewer independen. |

### Tindak lanjut temuan W13

| Temuan | Koreksi dan bukti penulis |
|---|---|
| W13-F01. Alias keluaran | SQLite desktop memberi header `id, ukuran` dan `kode, panjang`. Nama kolom sumber tetap `nilai` dan `jarak`. Bukti bernilai tetap A:`b` dan B:`e`. |
| W13-F02. Tes NULL | A:`e` membedakan hasil perbandingan UNKNOWN dari tes `IS NULL`. A:`c` dan B:`c` juga menilai hasil `IS NOT NULL`. Kunci dan aturan skor tetap. |
| W13-F03. Operator filter pada kedua varian | A:`a,d` dan B:`a,b` menilai batas, cabang prioritas, dan penolakan mode atau status terlarang. `OR` membolehkan prioritas di luar batas. `AND NOT` tetap mengecualikan baris terlarang meski nilainya memenuhi batas. Delapan mutasi operator dan tanda kurung terdeteksi pada dua fixture yang masing-masing memuat sembilan baris. |
| W13-F04. Batas ketat dan stok di Lab 1 C02 | Dua cabang membedakan stok nol dan non-nol pada dua sisi ambang. Empat alternatif salah per varian ditolak pada fixture terlihat, termasuk mengganti `<` dengan `<=` dan menghilangkan tiap tes stok. |
| W13-F05. DISTINCT dengan NULL berulang | Teori s06 kini menjadi bukti pada kedua varian, masing-masing dengan dua NULL. SQLite memberi tiga baris dan tepat satu NULL. Menghapus NULL memberi dua baris, sedangkan melewatkan DISTINCT memberi enam. |
| W13-F06. Kunci kanan untuk anti-join | Teori s13 dan concept s04 menegaskan bahwa ID anak pada sumber tidak boleh NULL. SQLite menunjukkan kunci kanan nullable dapat menimbulkan positif palsu, sedangkan kunci yang terjamin non-NULL hanya memilih induk tanpa pasangan. |

TPL-17 versi mayor berlaku pada s02 karena W13-F03 mengubah predikat dan
opsi bernilai (berkas `3.0`, varian A `2.0` dan B `3.0`), serta pada
lab act-01 dan teori s06 (`2.0`). W13-F02 sendiri adalah klarifikasi.
Penegasan prasyarat anti-join di teori s13 serta concept s04 dan
perbaikan petunjuk pemula di les-01 memakai versi minor `1.1`.

Audit akhir penulis mencakup kunci dan skor 40 varian teori, 12 varian
concept, 4 pelajaran dan latihan, 6 paket remedial, 3 lab dan proyek.
Evaluasi CE-S2 mencakup 192 kombinasi; pada s02 masing-masing varian
memiliki 16 pilihan berskor 0, 10 berskor 1, 5 berskor 2, dan 1 berskor 3.
Model CE-S3, CE-S4, dan CE-S5 memeriksa 48 permutasi, 240 pemetaan, dan
32 kombinasi lokasi dan koreksi. Uji desktop pada bank lab dan proyek
mencocokkan 28 tabel terlihat, 78 hasil acuan, 36 uji balik urutan,
70 alternatif salah, dan 5 contoh hitung rubrik. Bukti QC-13 diperiksa
per baris terhadap operasi yang dinilai, terpisah dari hasil jalur otomatis.

### Bukti jembatan ke W16 (KA-04, KA-10.7/10.8)

| D-33 CD-2 | Diukur pada W13 | Saksi negatif atau batas |
|---|---|---|
| Q1 — total menit per modul; SUM, GROUP BY, AS | Proyek K1.c01 total unit per pelanggan dengan alias; Lab 2 C01 total per pesanan dengan HAVING | COUNT mengganti SUM gagal; ambang HAVING berbeda dari filter baris |
| Q2 — modul tanpa sesi; LEFT JOIN dan IS NULL pada kunci kanan | Lab 2 C05 (AB) dan proyek K1.c02: pelanggan tanpa pesanan; Lab 3 C06: hitungan 0 untuk induk tanpa anak | Kunci anak NULL menunjukkan tak berpasangan; tes catatan nullable memberi positif palsu |
| Q3 — tiga tanggal, total DESC, tanggal ASC, LIMIT 3 | Lab 3 C05 (AB) dan proyek K1.c03; Lab 1 C06 melatih tie-break ID katalog | Semua fixture tanggal memuat total seri di batas posisi 3/4. Pembalikan arah kunci kedua atau LIMIT salah ditolak. |

W13 memakai skema toko yang ditetapkan SQ-2. W16 mempunyai skema B.1a
`modul(kode,nama)` dan `sesi(id,tanggal,kode_modul,menit)`; kunci
`kode_modul` menggantikan entitas pengelompokan, `sesi.id` menjadi
penanda pasangan, dan tanggal tetap menjadi kunci kedua. Nilai agregat
yang dibutuhkan capstone adalah integer. W13 menguji pola tersebut pada
skema berbeda dan tidak memerlukan keahlian Python dari W9–W12.

## Pemetaan penerimaan CA-01–CA-11 dan kontrak lain

| Gate | Hasil |
|---|---|
| CA-01 | 13 bagian terisi melalui metadata, pelajaran, empat komponen, remedial, dan review. |
| CA-02 | 4 komponen, semua poin integer; maksimum setiap komponen ≤ 10.000. |
| CA-03 | Kunci dua varian lengkap; kredit CE dan MR-2 eksplisit; padanan SQL berdasarkan hasil, bukan kecocokan teks. |
| CA-04 | Enam varian lab memakai skema toko identik dengan fixture terlihat/tersembunyi berbeda. Desktop: 78 eksekusi acuan (68 lab, 10 proyek), 36 uji ulang urutan terbalik, 4 hasil real berskala, 70/70 kueri salah ditolak setidaknya di satu fixture. |
| CA-05 | Dua varian per slot/aktivitas; MPV-A dan remedial tanpa batas; riwayat dan XP sesuai blueprint. |
| CA-06 | Seluruh pelajaran, fixture, latihan, dan contoh dapat dibaca offline; video tidak disyaratkan. |
| CA-07 | Bahasa Indonesia; istilah Inggris diperkenalkan di konteks dan glosarium KA-09. |
| CA-08 | Relasi dan urutan dijelaskan dengan teks; tabel memiliki kepala kolom. |
| CA-09 | HA-A 480 menit; waktu TA-B dan remedial tambahan terpisah. |
| CA-10 | Penilaian objektif lokal; tidak ada AI grading, tutor AI, atau server wajib. |
| CA-11 | Review mandiri penulis tercatat. Catatan ChatGPT atas revisi sebelumnya ditindaklanjuti. Revisi saat ini menunggu review dan penerimaan owner. |

CQ-01–CQ-20 ditelusuri melalui enam LO terukur dan indeksnya, inventaris
empat komponen, tabel QC, pembahasan/kunci terpisah, aritmetika,
identitas XP, aksesibilitas, versi, 480 menit, dan batas verifikasi di
atas. KA-01–03, KA-05–08 dipertahankan sebagai kontrak antarmodul: W13
tidak menambah Python, Git, format Boolean, atau penilaian pesan runtime
versi-spesifik. KA-08 menyatakan prinsip klasifikasi galat; dokumentasi
W13 membedakan jawaban gagal dari kegagalan infrastruktur IE-2.
KA-09 digunakan pada glosarium dan KA-10 berlaku untuk pengalihan pola di
tabel jembatan, tanpa memproduksi W16.

## Batas hasil

Pembalikan urutan penyimpanan mendeteksi masalah urutan pada fixture,
bukan bukti ekuivalensi kueri pada semua data. Model pemeriksa SQLite
desktop dan referensi hasil bukan bukti pembatasan SQL di aplikasi,
kompatibilitas SQLite Android, isolasi, performa, atau keberhasilan
pelajar. Untuk CREATE TABLE, pemeriksaan dokumentasi membuktikan tabel
baru, daftar kolom, dan data akhirnya; tidak mengklaim menguji seluruh
constraint DDL. Temuan penulis: contoh negatif HAVING pada rubrik
diperbaiki dengan fixture kategori yang hanya memiliki satu produk aktif,
dan hasil ambang batas diperiksa ulang dengan model Python sederhana di
luar repository. Bukti hasil perintah resmi untuk commit akhir dicatat
di PR; penerimaan independen dan owner tetap menunggu pihak berwenang.
