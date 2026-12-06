---
module_id: mod-w14
content_version: '1.0'
template: TPL-14
---
# Remedial W14 — dari selisih bukti ke perbaikan

Latihan ini tidak dinilai dan tidak memberi XP. Kerjakan bagian yang
sesuai umpan balik, lalu buat attempt baru. Teori, lab, dan concept
memilih varian yang paling jarang dipakai, lalu yang berbeda dari
sebelumnya, lalu indeks terkecil (VA-2). ID dan versi dibekukan per
attempt. Skor komponen terbaik dan riwayat dipertahankan. Mini-project
MPV-A memakai brief yang sama dan salinan submission sebelumnya.
Remedial tidak terbatas. XP tidak diberikan ulang untuk ID yang sudah
diberi award.

## LO1 — Head, body, dan judul

Halaman klinik menulis judul isi di head dan nama tab di body.
Pindahkan keduanya ke elemen yang sesuai. Tulis pula lokasi doctype
dan lang dalam outline dokumen.

Pembahasan: doctype mendahului html. Lang di akar menyatakan bahasa.
Title di head menamai tab, dan h1 di body merupakan judul utama.
Gunakan satu judul utama pada latihan W14.

## LO2 — Navigasi dan daftar

Halaman peta punya fragmen #taman, #jembatan, dan #halte. ID tujuan
pada sumber adalah taman, sungai, dan halte. Tautan halte berada di
luar nav. Diagnosis masalah tujuan dan lokasi secara terpisah.

Pembahasan: fragmen jembatan tidak cocok dengan sungai. Samakan pasangan
sesuai tujuan yang dimaksud. Masukkan tautan halte ke nav agar terhitung
sebagai navigasi. Untuk rute berurutan gunakan ol dengan satu li per titik.

## LO3 — Gambar, tabel, dan kontrol

Gambar menunjukkan jalur pintas di sisi selatan. Tabel mempunyai kepala
Lokasi dan Menit, tetapi keduanya sel data. Label Tujuan punya for rute,
sedangkan input memakai id tujuan dan name rute. Perbaiki ketiganya.

Pembahasan: alternatif “Jalur pintas berada di sisi selatan” tepat bila
arah itulah pesan utamanya. Ubah sel kepala menjadi th scope col. Ganti
nilai for menjadi tujuan. Name boleh tetap rute.

## LO4 — Selektor dan ruang kotak

Aturan `.info { margin: 12px; }` dipasangkan dengan paragraf ber-ID info.
Pengelola ingin menerapkannya kepada dua paragraf dan memberi jarak
antara isi dan garis tepi. Perbaiki atribut dan properti.

Pembahasan: gunakan kelas info dan `.info { padding: 12px; }`.
Margin menambah ruang di luar garis. Jika lebar content-box 100 px
dan border 2 px tiap sisi, lebar hingga tepi luar border menjadi 128 px.

## LO5 — Wadah flex

Dua artikel langsung berada dalam div kelas rute. CSS memakai
`.pos { display: flex; gap: 10px; }` pada masing-masing artikel.
Tujuan sebenarnya adalah kedua artikel dapat membungkus dengan jarak
10 px. Perbaiki deklarasi.

Pembahasan: gunakan `.rute { display: flex; flex-wrap: wrap; gap: 10px; }`.
Kelas pos tetap dapat mengatur ruang dalam masing-masing kartu.
Periksa bahwa kedua artikel masih anak langsung div rute.

## LO6 — Bukti struktur

Dokumen terlihat rapi saat dipratinjau. Tiga syarat bernilai lima poin
masing-masing: tepat satu h1, tiga tautan dalam nav, dan display flex pada
selektor .layar. Sumber punya dua h1, tiga a di nav, dan flex hanya pada
.kartu. Tentukan skor dan tindakan pertama.

Pembahasan: hanya nav lulus, skor 5/15. Perbaiki hierarki dan selektor
secara terpisah, lalu uji ulang masing-masing pada sumber.
Pratinjau dapat membantu inspeksi dan tidak menambah skor.
