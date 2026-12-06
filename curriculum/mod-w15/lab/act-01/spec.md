# Lab 1 — Menyiapkan dua snapshot

ID `mod-w15.lab.act-01` · versi 1.0 · 45 menit. Prasyarat Pelajaran 1.

## Skenario dan fixture

Mulai pada repositori latihan kosong. Buat dua commit di `main`.
Snapshot pertama mencatat panduan draf dan katalog. Snapshot kedua
mencatat panduan siap dan catatan, dengan katalog dipertahankan.

| Varian | README.txt awal | README.txt akhir | KATALOG.txt | CATATAN.txt |
|---|---|---|---|---|
| A | Status: draf ruang baca | Status: ruang baca siap | Indeks: Pemula | Catatan: bawa kartu |
| B | Status: draf studio | Status: studio siap | Indeks: Praktik | Catatan: bawa alat |

Simpan setiap teks sebagai satu baris berakhiran baris baru. Tekan Enter
setelah baris terakhir. Baca status sebelum commit. Untuk menguji
beda working tree dan staging, cobalah menyiapkan draf README, menyunting
versi siap di working tree tanpa add ulang, lalu mencatat snapshot
pertama. Lihat apa yang benar-benar tercatat sebelum menyiapkan versi
akhir dan catatan. Gunakan pesan yang menjelaskan tujuan tiap snapshot.

## Contoh terlihat (0 poin)

Di repositori contoh kursi, catat “Stok: 3” di staging lalu ubah draf
menjadi “Stok: 4”. Commit pertama merekam `Stok: 3`, kecuali staging
diperbarui. Contoh ini satu berkas dan bukan jawaban untuk fixture lab.

## Penyerahan, skor, dan remedial

Konfirmasi keadaan repositori pada isian lab. Evaluasi membaca graf
dan snapshot akhir. Urutan yang menghasilkan keadaan sama dapat lulus.
Jejak yang memperlihatkan staging lama dilatih melalui skenario di atas
dan dinilai secara langsung pada bank soal keadaan.

| ID | Pemeriksaan akhir | Poin |
|---|---|---:|
| C01 | Tepat dua commit dapat dicapai dari main. | 9 |
| C02 | Isi akhir README.txt berada pada commit ujung main. | 9 |
| C03 | Isi KATALOG.txt benar pada commit ujung main. | 6 |
| C04 | Isi CATATAN.txt benar pada commit ujung main. | 6 |

Jika draf paling baru belum dicatat, C02 atau C04 dapat gagal walaupun
pohon kerja terlihat benar. Cek `status` dan snapshot, lalu konfirmasi
penyerahan. Umpan balik menampilkan status dan kelas kasus. Remedial
membuat attempt komponen baru dengan pilihan varian VA-2.
