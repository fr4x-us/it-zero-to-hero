# Lab 3 — Gabungkan dua jalur yang berkonflik

ID `mod-w15.lab.act-03` · versi 2.0 · 50 menit. Prasyarat Pelajaran 1–4.

## Skenario dan fixture

Dua pengelola menyunting README yang sama. Dari repositori kosong,
buat commit dasar di `main` dan buat `fitur` dari sana. Simpan satu
perubahan berbeda pada tiap branch. Pada fitur, sertakan
`CATATAN.txt` sebagai berkas tambahan dalam commit README. Pastikan
kedua branch bersih sebelum kembali ke main untuk menggabungkan fitur.

| Varian | README dasar | README pada main | README pada fitur | Resolusi README | CATATAN di fitur |
|---|---|---|---|---|---|
| A — Taman | Lokasi: tengah | Lokasi: timur | Lokasi: barat | Baris 1 “Lokasi: barat”, baris 2 “Pembukaan: timur” | Catatan: bawa botol |
| B — Museum | Meja: aula | Meja: utara | Meja: selatan | Baris 1 “Meja: selatan”, baris 2 “Pengantar: utara” | Catatan: bawa tiket |

Tambahkan satu baris baru setelah setiap baris isi, tanpa baris kosong
tambahan. Jalankan merge dari main. Amati penanda sebelum menyunting.
Tulis isi resolusi, lakukan staging atas README, lalu catat commit
gabung. Pertahankan catatan yang berhasil digabung dari sisi fitur.
Bandingkan graf akhir dengan prediksi dua induk.

## Contoh terlihat (0 poin)

Pada tim papan pengumuman, basis satu berkas berbunyi “Pagi”, penerima
“Sore”, sumber “Malam”. Dalam GS-A keduanya mengubah basis secara berbeda
dan konflik muncul. Jika isi kesepakatan sudah disunting tetapi belum
di-add, commit resolusi ditolak. Contoh tidak memakai data fixture.

## Penyerahan, skor, dan remedial

Konfirmasi repositori akhir pada isian aktivitas. C04 menelusuri seluruh
berkas tercatat pada ujung main, sedangkan C05 membandingkan README
dengan isi kesepakatan. Draf yang tampak bersih belum membuktikan merge.

| ID | Pemeriksaan akhir | Poin |
|---|---|---:|
| C01 | Sedikitnya empat commit terjangkau dari main. | 3 |
| C02 | Fitur memiliki commit sendiri. | 5 |
| C03 | Riwayat fitur terjangkau dari main. | 5 |
| C04 | Snapshot main bebas penanda konflik. | 2 |
| C05 | Resolusi README yang disepakati tercatat di main. | 5 |
| C06 | Isi CATATAN.txt yang tidak berkonflik tetap tercatat. | 5 |
| C07 | Ujung main berinduk dua dan membuktikan resolusi konflik README.txt dari kedua jalur, dengan fitur sebagai sumber. | 5 |

Resolusi yang isinya salah dapat memenuhi C04 dan C07 serta gagal C05.
Riwayat linear dengan isi akhir benar dapat memenuhi C05 serta gagal C07.
Periksa dua induk, basis bersama dan kedua versi sebelum merge saat
membaca graf. Umpan balik berupa status dan
kelas kasus. Untuk remedial pilih attempt baru mengikuti VA-2.
