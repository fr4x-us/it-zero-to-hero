# W15 — Bukti review mandiri penulis

| Field | Nilai |
|---|---|
| Tugas | CB-4.3 · reservasi #64 · Codex Contributor B |
| Dasar | Baseline aktivasi `0edc5d81622cb568b433f1a93d3942513db6902a`. Basis PR setelah sinkronisasi `7191d58feb7453654c71834938f4064c33528cf7`. W14 diterima dan #62 ditutup. |
| Kontrak | D-31 GT-1–GT-4, D-33 A.3/MR-A, D-39 QC-13, KA-05, KA-09 dan KA-10. |
| Status | PRODUCED. Review mandiri penulis selesai. Review independen dan keputusan owner menunggu. |
| Lingkungan | Model dokumentasi GS-A desktop. Runtime Android dan integrasi simulator pada perangkat NOT VERIFIED. |
| Uji pelajar | NOT RUN. Durasi merupakan estimasi. |

## Inventaris dan aritmetika

Empat pelajaran, empat latihan, dan ilustrasi teks memakai 150 menit.
Teori 20 slot × dua varian, sebaran D1/D2/D3 = 8/8/4, format
TF-1–TF-5 = 8/1/8/2/1, dan maksimum 56 poin. Posisi kunci tunggal
tersebar 5/5/5/5. Waktu butir 1.650 detik, buffer 1.815 detik,
durasi standar 33 menit dan review 12 menit. TA-B 50 menit di luar
nominal. Lab tiga aktivitas × dua varian dengan 6/5/7 kelompok
dan 30/40/30 poin. Mini-project MR-A 60/20/10/10. Concept enam
pasangan dengan maksimum 3 + 3 + 3 + 4 + 3 + 4 = 20.
Enam paket remedial memetakan diagnosis ke LO.

Bobot akademik 30/40/20/10. Ambang komponen 42/75/75/15. Semua skor
itu menghasilkan 75%, sehingga belum mencapai ambang modul.
Teori 42/56, lab 75/100, proyek 100/100, serta concept 15/20 menghasilkan
22,5 + 30 + 20 + 7,5 = 80% dengan seluruh komponen lulus. Menurunkan
teori menjadi 41 menggagalkan ambang teori walau total bisa tinggi.
Perbandingan ambang memakai rasio eksak. HA-A berjumlah
150 + 45 + 150 + 90 + 30 + 15 = 480 menit. XP maksimum 305 pada 13 ID.

## QC-01–QC-13

| Gate | Status penulis | Bukti |
|---|---|---|
| QC-01 | PASS | Ketujuh acuan dan tujuh alternatif mencapai maksimum pemeriksaan keadaan. K2/K3, lima kunci K4, serta kunci teori dan concept dapat mencapai maksimum bersama. |
| QC-02 | PASS | Lima contoh proyek dihitung ulang menjadi 100, 90, 85, 10, dan 98. Contoh 85 menunjukkan jalur lurus gagal pada bukti resolusi K1 dan struktur K3. |
| QC-03 | N/A | Materi tidak mencakup konversi satuan. |
| QC-04 | PASS penulis | Kedua varian setiap slot mempertahankan struktur, jenis keputusan, kompetensi, dan maksimum. Audit 720 kombinasi CE-S2/S3/S4 memberi satu kombinasi penuh per varian, dengan skor parsial sesuai D-23. |
| QC-05 | PASS | GS-A membandingkan isi per berkas, memakai switch hanya ketika bersih, dan menilai snapshot/graf. Model ini terbatas dibanding cakupan Git asli dan tidak menilai format log terminal. |
| QC-06 | PASS | Contoh taman, ruang, pameran, dan jadwal pada pelajaran serta remedial memakai data berbeda dari fixture bernilai. Setiap lab mempunyai contoh nol poin. |
| QC-07 | PASS | Anggaran dan tugas pada spec cocok dengan YAML. Lab 1 C01–C06 (9/5/3/6/4/3), Lab 2 C01–C05 (masing-masing 8), dan Lab 3 C01–C07 (3/5/5/2/5/5/5). Proyek merinci K1–K4 serta ketergantungan field. |
| QC-08 | PASS | Model membandingkan keadaan akhir. Urutan kerja yang berbeda pada dua jalur proyek lulus. Isi salah tanpa marker dan jalur lurus tanpa konflik menurunkan skor pada cek terkait. |
| QC-09 | PASS | Format `git_state`, `reference_steps`, `negative_steps`, aturan, dan ID stabil mengikuti Lampiran A.4. K2/K3 memuat aturan berbutir dan dependensi terstruktur. |
| QC-10 | PASS | Tiap 42 kelompok aturan memiliki contoh keadaan yang gagal. Dari 54 kasus negatif, 44 gagal pemeriksaan keadaan dan 10 ditolak pada langkah GS-A. Termasuk batas jumlah commit, switch kotor, sumber belum terjangkau, penanda, dan isi salah. |
| QC-11 | PASS | V-L memuat data awal, langkah instruksional, dan contoh nol poin. V-E memuat kunci, urutan acuan, serta saksi negatif. Umpan balik sesudah dinilai memakai status dan kelas kasus. |
| QC-12 | N/A | Materi tidak mencakup prefiks desimal/biner atau satuan penyimpanan. |
| QC-13 | PASS jalur; semantik penulis | 25/25 konsep PASS, 0 OPEN, 0 GAP; kesetaraan 6/6. Menghapus bukti per konsep menghasilkan 25/25 GAP. Blok W13, W14, dan W16 identik dengan basis. |

## Audit GS-A dan bukti transfer ke capstone

Pada Lab 1, penulis mengikuti snapshot sebelum dan sesudah commit
pertama. Draf README terbaru belum masuk staging, commit pertama
memakai isi lama, dan catatan belum tercatat. Setelah penyiapan
ulang, isi akhir memenuhi aturan. Varian paralel dan cara add per
berkas diuji. Pada Lab 2, main awal terbukti leluhur fitur, jumlah
commit tetap tiga saat fast-forward, dan kedua ujung sama setelah
merge. Audit tambahan membuktikan switch ditolak ketika working
tree sudah sama dengan snapshot tetapi staging masih berbeda.

Pada Lab 3, konflik menghentikan perubahan ujung main. Ketiga
penanda ada pada README, dan staging masih perlu diperbarui.
Sesudah edit dan add, jejak masih dalam merge sampai commit.
Commit terakhir berinduk ujung main lama dan ujung fitur. Isi
README sesuai dan CATATAN dari fitur tetap tercatat. Audit juga
menjalankan merge bersih dari dua cabang, merge ulang tanpa commit
tambahan, serta penolakan push, pull, dan checkout di luar subset.

| Kompetensi KA-05 / D-33 CD-4 dan CR-5 | Bukti bernilai W15 |
|---|---|
| Commit yang dapat dicapai, terpisah dari staging | Lab 1 C01–C06 dan teori s04–s06. Proyek K1.c01 menguji sedikitnya empat commit, melampaui minimum tiga pada brief capstone. |
| Branch fitur dan commit miliknya | Lab 2 C02/C03 dan proyek K1.c02/c03. Concept s03 A/B menilai waktu pembuatan branch dan pergerakan HEAD. |
| Penggabungan dan keterjangkauan | Lab 2 C04, Lab 3 C03, proyek K1.c04. Teori s10/s12 membedakan fast-forward dari dua induk. |
| Resolusi tanpa penanda dan isi akhir tercatat | Lab 3 C04–C07, proyek K1.c05/c06 dan K4.q3. Concept s05 A/B menilai edit, add, commit. |

## Tindak lanjut audit independen W15-F01–F04

| Kasus adversarial | Sebelum | Sesudah | Cek yang gagal pada revisi |
|---|---:|---:|---|
| F01 Lab 1 A dan B, pertama salah dan katalog belum ada | 30/30 masing-masing | 23/30 masing-masing | C05 README historis dan C06 katalog historis |
| F02 Lab 2 A dan B, fitur baru dibuat di commit kedua dan hanya punya satu commit | 40/40 masing-masing | 24/40 masing-masing | C02 asal/basis dan C03 jumlah commit fitur |
| F03 Lab 3 A dan B, jalur linear dengan hasil teks benar | 30/30 masing-masing | 25/30 masing-masing | C07 graf resolusi konflik |
| F04 proyek, jalur tanpa konflik | K1 60/60 | K1 50/60 | K1.c05 bukti konflik README |
| F04 proyek, fitur dibuat dari branch perantara | K1 60/60 | K1 50/60 | K1.c02 asal fitur dari main |

Delapan urutan adversarial dipertahankan pada kedua varian tiap lab
dan pada rubrik proyek. Skor sebelum dihitung dari aturan YAML HEAD
audit. Skor sesudah dihitung dari aturan revisi pada urutan yang sama.
Ketujuh acuan serta ketujuh alternatif tetap mencapai maksimum. Aturan
sejarah memakai indeks jalur induk pertama yang dihitung dari akar.
Asal branch menyimpan nama branch aktif dan commit basis. Bukti
resolusi membandingkan isi kedua induk dengan basis bersama, memastikan
induk kedua adalah ujung sumber, dan memeriksa hasil bebas penanda.

D-33 A.3 menetapkan bahwa asal fitur dari main dan resolusi README
masing-masing bernilai 10 di K1. Revisi menguji keduanya di K1.c02
dan K1.c05. K1.c06 tetap menilai ketepatan isi akhir secara terpisah.
K3 mempertahankan aturan struktur dan alokasi awal. K2/K3 adalah aturan
deterministik yang diperiksa oleh audit penulis. Pemeriksa dokumentasi
menjalankan aturan GS-A bernilai K1. Bobot 30/40/30 dan 60/20/10/10
tetap, begitu juga kunci teori dan concept.

Skor acuan 100 dapat dicapai. Pada jalur proyek tanpa konflik, K1
turun menjadi 50 dan K3 tetap 5. Dengan K2 20 dan K4 10, totalnya
85, dari 95 sebelum revisi. Nilai yang sama berlaku pada kasus branch
perantara setelah masing-masing cek yang ditargetkan gagal.

Audit semantik QC-13 menelaah 25 konsep pada enam slot. S01 membedakan
edit, staging dan lingkup add. S02 menyandingkan snapshot, induk, status
dan log. S03 melacak pembuatan branch, switch, commit aktif, dan penolakan
switch kotor. S04 memetakan empat keadaan merge. S05 menilai urutan
resolusi dan dua induk. S06 menilai arah push/pull secara konseptual,
bukti graf/snapshot, dan makna PR.

## CA-01–CA-11 dan KA-01–KA-10

| Gate | Bukti |
|---|---|
| CA-01 | Metadata, empat pelajaran, semua komponen, remedial, dan review mengisi 13 bagian. |
| CA-02 | Bobot tetap 30/40/20/10 dan skor maksimum integer. |
| CA-03 | Semua kunci dapat dinilai secara deterministik, termasuk kredit CE dan pemeriksaan GS-A. |
| CA-04 | Enam varian lab, tiap acuan dan alternatif dijalankan dengan contoh negatif. |
| CA-05 | VA-2/VA-3, MPV-A, dan versi/ID yang disimpan per attempt. |
| CA-06 | Materi, ilustrasi, fixture, dan evaluasi berbasis keadaan dirancang offline. |
| CA-07 | Bahasa Indonesia dan glosarium istilah Inggris. |
| CA-08 | Ilustrasi graf mempunyai deskripsi tekstual dan tabel berkepala. |
| CA-09 | HA-A 480 menit dan perpanjangan TA-B terpisah. |
| CA-10 | Evaluasi objektif lokal, tanpa server atau AI grading. |
| CA-11 | Audit penulis dicatat, dengan review independen dan penerimaan owner menunggu. |

KA-01–KA-04, KA-06 dan KA-07 tidak memperluas subset Python/SQL
atau jembatan yang telah diatur modul lain. KA-05 memakai nama main
dan fitur, README.txt, urutan edit dan subset GT-2 sesuai kontrak.
KA-08 membedakan jawaban yang gagal dari kegagalan evaluator tanpa
bergantung teks versi runtime. KA-09 mengikuti istilah repositori,
area staging, commit, cabang Git, penggabungan cabang, dan konflik.
KA-10.7/10.8 terpenuhi oleh jembatan bukti di atas.

Integrasi simulator dengan perangkat dan runtime Android NOT VERIFIED.
Tidak ada Git CLI, operasi remote, atau akses GitHub dalam tugas
pelajar. Regresi resmi pada commit bersih dilaporkan melalui PR.
