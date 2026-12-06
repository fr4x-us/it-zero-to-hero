---
module_id: mod-w13
content_version: "1.0"
template: TPL-14
---
# Remedial W13 — diagnosa dan uji ulang

Latihan berikut tidak dinilai dan tidak memberi XP. Kerjakan ulang hanya
bagian yang terkait umpan balik, lalu gunakan attempt baru. Attempt teori,
lab, dan concept memakai varian paling jarang dipakai, lalu yang bukan
varian sebelumnya, lalu indeks terkecil (VA-2). Identitas dan versi
varian dibekukan bersama attempt (VA-4/VA-4a). Remedial tidak terbatas;
skor komponen terbaik dan riwayat dipertahankan. Proyek memakai brief sama
dan salinan submission dalam attempt baru (MPV-A). Tidak ada XP ulang untuk
identitas yang sudah diberi award.

## LO1 — Mengira atribut adalah identitas

Katalog alat musik mencatat dua biola dengan ukuran sama, dipinjam beberapa
kali. Gambar dua tabel minimal dalam teks: entitas, kunci, dan arah
referensinya. Sebutkan mana satu baris per alat dan mana satu baris per
kejadian.

Pembahasan: `alat(id_alat, jenis, ukuran)` satu baris per alat;
`pinjam(id_pinjam, id_alat)` satu baris per kejadian. Kunci unik
masing-masing id_alat dan id_pinjam. Referensi
`pinjam.id_alat → alat.id_alat` boleh berulang, sehingga dua peminjaman
alat yang sama tidak melebur.

## LO2 — Keliru memilih batas atau NULL

Bacaan meter: `(id, angka, area)` = (1,12,A), (2,12,B), (3,NULL,A),
(4,9,A), (5,14,B). Prediksi hasil ID bila area A dan angka minimal 12
**atau belum diketahui**, tetapi area B selalu dikeluarkan. Tuliskan
tanda kurung dan uji ID 2, 3, dan 5 secara terpisah.

Pembahasan: `area = 'A' AND (angka >= 12 OR angka IS NULL)`.
ID 1 dan 3 lolos. ID 2 dan 5 adalah kontrol area; ID 4 membedakan batas.
`angka = NULL` tidak membuat ID 3 lolos.

## LO3 — Menyaring pada tingkat yang salah

Catatan antrean: (meja A,3), (A,9), (meja B,10), (meja C,10),
(meja D,8). Abaikan baris di bawah 5 dan ambil dua meja dengan total
tertinggi, seri menurut kode meja terawal. Tuliskan keadaan setelah
filter, hasil agregasi, dan dua baris teratas.

Pembahasan: baris A=3 dibuang lewat WHERE. Agregat A=9, B=10, C=10,
D=8; hasil B, C. Jika instruksi mengubah ambang menjadi total meja minimal
5, A=12 karena baris bernilai 3 ikut dijumlahkan sebelum HAVING. Uji
LIMIT 1 untuk melihat bahwa pemutus seri benar-benar memengaruhi hasil.

## LO4 — Salah membaca sisi kanan

Tiga lemari memiliki ID 10, 11, 12. Peminjaman untuk lemari 10 muncul
dua kali, satu komentarnya NULL. Lemari 11 punya satu peminjaman dengan
komentar NULL. Lemari 12 belum punya peminjaman. Tentukan ID yang harus
lolos dan kondisi untuk mendapatkannya.

Pembahasan: LEFT JOIN dari lemari dan uji kunci primer pinjam di sisi
kanan dengan IS NULL. Hasil hanya 12. Memeriksa kolom komentar juga
mengeluarkan 10 dan 11 sebagai positif palsu. INNER JOIN tidak dapat
menemukan 12 karena tidak menyediakan baris pelengkap.

## LO5 — Perubahan terlalu luas

Tabel tiket latihan berisi `(id, loket, status)` = (41,A,tunggu),
(42,A,selesai), (43,B,tunggu). Pindahkan tiket tunggu loket A ke status
`panggil`. Tulis pemeriksaan sebelum dan sesudah, termasuk baris kontrol.

Pembahasan: kondisi `loket = 'A' AND status = 'tunggu'` memilih hanya
41. Gunakan kondisi yang sama untuk UPDATE. Harapan seluruh tabel:
(41,A,panggil), (42,A,selesai), (43,B,tunggu). Baris 42 menangkap lupa
memeriksa status, 43 menangkap lupa memeriksa loket. Jalankan ulang dari
fixture awal, bukan hasil attempt lama.

## LO6 — Tampilan sama belum tentu hasil sama

Untuk kueri tanpa urutan wajib, harapan satu kolom adalah [integer 4,
integer 4, NULL]. Bandingkan dengan hasil X = [NULL, integer 4, integer 4],
Y = [integer 4, NULL], dan Z = [teks "4", integer 4, NULL]. Tulis satu
kasus uji lanjutan untuk mendeteksi LIMIT tanpa pemutus seri.

Pembahasan: X setara, Y kehilangan salinan, Z salah tipe pada satu sel.
Untuk LIMIT, buat tiga kelompok dengan total 9, 7, dan 7 serta minta dua
baris. Ganti urutan input kedua kelompok seri; hanya urutan yang
menyertakan pemutus seri yang menjamin kelompok mana yang terpilih.
