# W14 — Review mandiri penulis

| Field | Bukti |
|---|---|
| Tugas | CB-4.2 · reservasi #62 · Codex Contributor B |
| Basis | main `6313d085ca59d2fed051fd6f60dfb164840502d3`; W13 diterima melalui #58 |
| Keputusan | D-31 HT-1–HT-5; D-33 halaman profil statis; D-39 QC-13 |
| Status | PRODUCED, review mandiri penulis. Temuan W14-F01 pada revisi sebelumnya ditindaklanjuti. Review atas revisi ini dan penerimaan owner menunggu. |
| Runtime | Model parser desktop HV-A. WebView Android offline, isolasi, dan render perangkat NOT VERIFIED. |
| Uji pelajar | NOT RUN. Durasi adalah estimasi dengan alokasi HA-A. |

## Inventaris dan rancangan penilaian

Empat pelajaran dan empat latihan berjumlah 150 menit. Teori terdiri dari
20 slot × dua varian, jenjang D1/D2/D3 sebanyak 8/8/4 dan total 56 poin.
Format TF-1–TF-5 berturut-turut berjumlah 8/1/8/2/1. Posisi kunci tunggal
tersebar 5/5/5/5. Jumlah waktu butir 1.650 detik, buffer 1.815 detik,
durasi 33 menit plus 12 menit review. TA-B 50 menit di luar waktu nominal.

Tiga lab memiliki dua varian masing-masing, anggaran 30/40/30, dan
kelompok pemeriksaan 6/8/6 per varian. Mini-project profil statis
memakai K1/K2/K3/K4 sebesar 60/20/10/10. Concept explanation terdiri dari
enam pasangan berformat CE-S2, CE-S4, dan CE-S5 dengan maksimum
3 + 3 + 3 + 4 + 3 + 4 = 20. Urutan diagnosis juga diukur pada teori TF-5.
Enam latihan remedial mengikuti LO dan aturan VA-2/MPV-A.

Skor lulus komponen adalah 42/75/75/15 untuk teori/lab/proyek/concept.
Bobot akademik 30/40/20/10. Komponen pada ambang 75% semua menghasilkan
total 75% dan masih di bawah ambang modul. Skor 42/56, 75/100, 100/100,
15/20 menghasilkan 22,5 + 30 + 20 + 7,5 = 80% dan semua komponen lulus.
Jika teori turun menjadi 41, syarat teori gagal walau total modul tinggi.
Perbandingan ambang bersifat eksak. Alokasi HA-A 150 + 45 + 150 + 90 + 30
+ 15 = 480 menit. XP maksimum 305 dari 13 ID stabil.

## QC-01–QC-13

| Gate | Status penulis | Bukti |
|---|---|---|
| QC-01 | PASS | Tujuh acuan dan tujuh alternatif mencapai semua 48 kelompok HV-A. K2 mencapai 20 dengan profil yang dapat diurai. Lima kunci K4 dan kunci teori/konsep memungkinkan skor penuh. |
| QC-02 | PASS | Rubrik MR-A 60/20/10/10. Lima contoh dihitung ulang: acuan 100, alt kosong 90, doctype hilang 95, profil kosong dengan K4 benar 10, dan satu alasan salah 98. |
| QC-03 | N/A | Tidak ada konversi satuan terkunci. Penjumlahan model kotak diperiksa: 140 dan 126 px pada teori s10, 122 px pada latihan pelajaran 3. |
| QC-04 | PASS penulis | Semua pasangan mempertahankan kompetensi, format, bobot, dan beban penalaran. Audit 528 kombinasi CE-S2/S4/S5 membuktikan skor valid, kredit parsial, dan satu jawaban penuh per varian pada model. Kesetaraan waktu belum diuji pada pelajar. |
| QC-05 | PASS | Sumber membedakan title/h1, anak/keturunan, alt dan src, for/id dan name, CSS dan render. Contoh fleksibel tidak menjanjikan jumlah jalur tertentu saat wrap aktif. |
| QC-06 | PASS | Pelajaran, latihan, dan remedial memakai contoh perpustakaan, taman, loket, atau arsip yang terpisah dari fixture bernilai. Contoh terlihat pada tiap lab bernilai nol. |
| QC-07 | PASS | C01–C06, C01–C08, C01–C06 cocok dengan YAML. Keberadaan atribut serta kecocokan nilainya dijelaskan sebagai bukti yang berbeda. Spesifikasi proyek cocok dengan 6 kelompok K1 dan 2 kelompok K3. |
| QC-08 | PASS | Alternatif membungkus tautan dalam paragraf, menambah span pada judul, atau menukar urutan deklarasi independen. Model menerima ketujuh alternatif dan menolak 56/56 kasus salah. |
| QC-09 | PASS | ID soal/varian stabil, kunci opsi lengkap, pasangan dan urutan sah, kredit D-23/TP-B, dan aturan HV-A dari Lampiran A.3. |
| QC-10 | PASS | Semua 48 kelompok memiliki saksi negatif. Termasuk dua judul utama, tautan di luar nav dengan jumlah global tetap, atribut kosong, input di luar form dengan hitungan global tetap, selektor keliru, wrap mati, dan nilai gap keliru. |
| QC-11 | PASS | V-L memuat brief, data awal, dan contoh nol poin. V-E menyimpan rubrik bernilai, solusi dan mutasi. Umpan balik memakai status dan kelas kasus. |
| QC-12 | N/A | Materi tidak memperkenalkan satuan penyimpanan atau konversi prefiks. |
| QC-13 | PASS jalur; semantik penulis | 22/22 konsep PASS, 0 OPEN, 0 GAP; 6/6 pasangan setara menurut audit penulis. Menghapus bukti tiap konsep menghasilkan 22/22 GAP. Data cakupan W13 dipertahankan identik. |

Audit model HTML memeriksa 388 node pada dokumen acuan dan alternatif.
Audit tambahan mencocokkan fragmen/ID, for/id, kelas pada CSS dengan
elemen yang memakai kelas, tipe tombol latihan, dan aset PNG 32 × 20.
Audit ini memeriksa contoh yang disusun, sedangkan skor HV-A mengikuti
kelompok aturan eksplisit. Atribut terisi tidak membuktikan bahwa
nilainya tepat atau teksnya bermakna. Parser desktop tidak membuktikan
computed layout, aksesibilitas perangkat, atau isolasi offline Android.

## Tindak lanjut W14-F01 dan audit ulang seluruh konsep

Sebelumnya, opsi yang dirujuk pada s02 menilai `ol` saja. Revisi menilai
`ol` untuk langkah yang urutannya bermakna dan `ul` untuk pilihan yang
bebas urutan. A:`d` dan B:`a` benar hanya jika kedua jenis daftar dipilih
sesuai konteks. A:`e` dan B:`d` memberi penalti bila pelajar memilih `ol`
berdasarkan jumlah item. Kedua varian tetap menilai nesting navigasi dan
pasangan fragmen/ID. Tiga dari lima opsi benar, dengan kunci A `a,c,d`
dan B `a,b,e` serta aturan kredit CE-S2 tetap.

Audit menemukan peluang penguatan serupa pada s05. A:`c` dan B:`a`
sekarang membedakan artikel atau panel yang merupakan anak langsung
wadah flex dari judul yang bersarang di dalamnya. Bukti pembungkusan dan
jarak antaritem tetap dinilai dengan opsi terpisah. Teori s16 tetap
menguji jumlah anak langsung pada struktur yang lebih dalam. Versi kedua
berkas dan kedua variannya naik ke `2.0` sesuai TPL-17 karena makna yang
dinilai diperluas. ID, kompetensi, kunci, dan maksimum tetap.

| Kelompok | Konsep diperiksa | Bukti semantik yang dapat diberi skor |
|---|---:|---|
| s01 | 4 | Kedua varian memilih doctype sebelum akar, `lang` pada akar, dan peran title/h1. Lab 1 C03 menguji tepat satu h1 di body. |
| s02 | 4 | Kedua varian menghitung tautan di nav, mencocokkan fragmen/ID, dan menentukan ol/ul menurut fungsi. Lab 1 C04 menguji href terisi. |
| s03 | 3 | Kedua varian memilih alt sesuai informasi, membedakan th/td, dan mencocokkan for dengan ID kontrol. |
| s04 | 5 | Kedua varian memasangkan kelas, padding, border, dan margin. Teori s10 menghitung lebar luar border dari lebar isi, padding, dan border. |
| s05 | 3 | Kedua varian menentukan wadah flex dan item langsung, memilih wrap saat ruang kurang, dan menentukan jarak antaritem melalui gap. |
| s06 | 3 | Kedua varian CE-S5 mengoreksi klaim nesting dari jumlah global. Proyek K4.q5 memilih bukti deklarasi, dan teori s19 menempatkan uji ulang setelah koreksi. |

Pemeriksaan penulis mencakup 22 konsep dan tidak menemukan celah serupa
selain penguatan s02 dan s05. Pengujian skor mencakup seluruh 128 pilihan
valid pada kedua pasangan revisi. Setiap varian memiliki distribusi yang
sama: 16 pilihan berskor nol, 10 berskor satu, 5 berskor dua, dan 1
berskor tiga. Hasil jalur tetap 22 PASS, 0 OPEN, dan 0 GAP. Blok cakupan
W13 dipertahankan identik.

## Bukti QA per jenis isi

| Isi | Audit |
|---|---|
| Materi dan latihan | Struktur dokumen, tabel/form, selektor/model kotak, dan flex dikenalkan bertahap. Contoh dapat ditelusuri dalam sumber. Istilah elemen, atribut, selektor, deklarasi mengikuti KA-09. |
| Teori | 40/40 kunci diperiksa melalui hitung ulang dan telaah makna. Soal analitis membedakan label yang menarget ID dari name, properti pada selector yang diminta, dan jumlah global dari nesting. |
| Concept | 12/12 kunci diperiksa. Bukti bernilai mencakup kerangka, navigasi, data, kotak, flex, dan diagnosis. Contoh lokasi bukti verifikasi deklarasi adalah K4.q5; semua jalur proyek memakai butir yang sama. |
| Proyek | Profil rekaan Nara, referensi mandiri, tanpa data pribadi, tautan jaringan, JavaScript, atau pengiriman formulir. Penilaian proyek berdasarkan struktur dan deklarasi, plus alasan terstruktur. |
| Remedial | Enam konteks berbeda melatih diagnosis dan uji ulang. Poin dan XP tidak dipertukarkan dengan pernyataan refleksi atau pengulangan. |

## CA-01–CA-11 dan KA-01–KA-10

| Gate | Bukti |
|---|---|
| CA-01 | Module berisi 13 bagian melalui metadata, pelajaran, komponen, remedial, dan review. |
| CA-02 | Empat komponen, bobot tetap 30/40/20/10 dan skor integer. |
| CA-03 | Kunci kedua varian, kredit parsial, rubrik serta kebutuhan keluaran eksplisit. |
| CA-04 | Tiga aktivitas lab, dua varian masing-masing. Model desktop HV-A dan contoh positif/negatif tercatat. |
| CA-05 | Pemilihan VA-2/VA-3, remedial MPV-A, identitas dan versi stabil. |
| CA-06 | Teks, aset tersemat, fixture, dan acuan tersedia offline. Pratinjau opsional. |
| CA-07 | Bahasa Indonesia dan pengenalan istilah Inggris dalam konteks. |
| CA-08 | Satu h1 dan hierarki, alt informatif, kepala tabel, label eksplisit, serta keterangan tekstual bagi contoh struktur. |
| CA-09 | HA-A 480 menit dan durasi teori terhitung; waktu aksesibilitas di luar nominal. |
| CA-10 | Evaluasi objektif lokal. Tidak ada AI grading atau server wajib. |
| CA-11 | Review mandiri tercatat, menunggu review ChatGPT dan penerimaan owner. |

KA-01–KA-03 (Python), KA-04 (kontrak SQL), KA-05 (Git), serta KA-06–KA-07
(jembatan Python) tidak menambah materi penilaian W14. KA-08 menjaga
pembedaan jawaban salah dengan kegagalan evaluator dan tidak memakai
pesan khusus versi. KA-09 dipakai di glosarium. KA-10 capstone tidak
memerlukan HTML; W14 tidak menambah prasyarat capstone atau jangkar
penerimaan. W14 menggunakan W13 untuk urutan belajar, tanpa meminta SQL
dalam tugas HTML/CSS.

Review semantik, pengalaman pelajar, dan lingkungan Android memerlukan
bukti masing-masing. Bukti eksekusi seluruh validator resmi pada commit
akhir dicatat dalam PR.
