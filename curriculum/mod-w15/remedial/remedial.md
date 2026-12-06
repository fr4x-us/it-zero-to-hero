---
module_id: mod-w15
content_version: '1.0'
template: TPL-14
---
# Remedial W15 — telusuri keadaan, lalu perbaiki

Latihan ini tidak dinilai dan tidak memberi XP. Gunakan umpan balik
untuk memilih latihan. Pada attempt baru, teori, lab, dan concept
memakai varian yang paling jarang dipakai, kemudian yang bukan varian
sebelumnya dan akhirnya indeks terkecil (VA-2). Riwayat, versi
jawaban, dan skor komponen terbaik tetap tersedia. Mini-project
menggunakan MPV-A dengan salinan submission sebelumnya dan brief
yang sama. XP untuk ID yang sudah mendapat award tidak diulang.

## LO1 — Draf lebih baru dari staging

Letak pintu “Utara” sudah di-add. Ganti working tree menjadi “Barat”.
Tulis tiga keadaan sebelum commit, sesudah commit tanpa add, dan
sesudah add ulang.

Pembahasan: sebelum commit, working tree Barat dan staging Utara.
Commit memakai Utara. Sesudah add ulang staging menjadi Barat dan
commit lama tetap Utara sampai commit berikutnya.

## LO2 — Induk bukan urutan visual

Graf punya C, D, E dengan D berinduk C dan E berinduk D. Main menunjuk
D. Tentukan semua snapshot yang terjangkau dan isi yang dimaksud
ketika soal menyebut “commit terbaru pada main”.

Pembahasan: main menjangkau D dan C. Commit E tidak dapat dicapai dari D.
Isi sasaran adalah snapshot D, bukan draf atau commit yang paling
baru dibuat di cabang lain.

## LO3 — Membuat nama tanpa berpindah

Dari basis U di main, buat branch pamflet. Tanpa switch, catat V.
Di mana V berada? Jelaskan cara mencegah kekeliruan pada attempt baru.

Pembahasan: V menjadi ujung main dan pamflet masih menunjuk U.
Buat branch lalu periksa HEAD. Pindah saat keadaan bersih sebelum
merekam pekerjaan pamflet.

## LO4 — Dua jenis merge

Jalur kartu punya L2 berinduk L1. Jalur main masih L1. Bandingkan
hasil merge jika main tetap di L1 atau jika main sudah maju ke M2
berinduk L1 dengan perubahan berkas berbeda dari kartu.

Pembahasan: posisi L1 mengizinkan fast-forward ke L2 tanpa commit
baru. Pada M2, jalur bercabang dan berkas berbeda dapat digabung
dengan satu commit yang berinduk M2 dan L2.

## LO5 — Resolusi belum dicatat

Pada konflik rute, penerima “Bukit” dan sumber “Lembah”. Kesepakatan
“Lembah via Bukit”. Draf sudah bersih, tetapi stage tidak diperbarui.
Prediksi cara mencatat hasil, lalu sebutkan dua induknya.

Pembahasan: lakukan add terhadap berkas resolusi, lalu commit
dengan pesan yang menjelaskan kesepakatan. Induknya adalah ujung
penerima sebelum merge dan ujung sumber. Edit saja belum menyelesaikan
pencatatan.

## LO6 — Bukti akhir dan kolaborasi

Tim melihat PR fiktif siap review. Working tree berisi teks yang
diminta, tetapi log main belum mencapai ujung fitur. Apa yang sudah
terbukti? Bukti apa yang masih dibutuhkan?

Pembahasan: review dapat diusulkan, dan draf tampak benar. Penggabungan
masih memerlukan bukti keterjangkauan fitur dari ujung main. Sertakan
pemeriksaan isi commit ujung. Push/pull adalah konsep sinkronisasi
remote, bukan langkah penilaian GS-A.
