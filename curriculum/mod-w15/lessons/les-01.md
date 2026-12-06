---
lesson_id: mod-w15.les-01
practice_id: mod-w15.prac-01
content_version: '1.0'
duration_minutes: 35
competencies: [comp-w15-state-01, comp-w15-commit-01]
prerequisites: [Dapat membaca isi dan nama berkas teks]
accessibility:
  diagrams:
  - id: w15-state-flow
    alt: Penyuntingan mengubah working tree, add menyiapkan staging, dan commit mencatat snapshot staging.
    long_description: Tiga kolom disusun dari kiri ke kanan. Isi working tree disalin ke staging ketika add dijalankan, lalu staging direkam oleh commit.
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
---
# 1. Dari draf ke riwayat versi

## Tujuan dan manfaat

Telusuri isi berkas di working tree, staging, dan commit. Gunakan
`init`, `status`, `add`, `commit -m`, dan `log` untuk menjelaskan
bagaimana sebuah catatan dipersiapkan lalu direkam. Riwayat membuat tim
dapat merujuk versi yang diketahui meski draf terus berubah.

## Tiga tempat untuk tiga tujuan

Working tree berisi versi yang sedang disunting. Area staging berisi
snapshot yang direncanakan untuk commit berikutnya. Commit merekam
snapshot permanen dalam riwayat model. Pada latihan GS-A, tindakan
sunting adalah aksi `edit` pada berkas, bukan perintah `git edit`.

```text
draf yang sedang disunting     versi yang disiapkan      riwayat
working tree                   staging                   snapshot commit
         |-------- add ------------>|-------- commit -------->|
```

Dalam diagram, arah panah menunjukkan penyalinan saat tindakan
dijalankan. Menyunting draf sesudah `add` tidak mengubah salinan
yang sudah disiapkan. Jalankan `add` kembali untuk menyiapkan draf baru.
`git add README.txt` menyiapkan berkas itu. `git add .` menyiapkan seluruh
working tree pada model ini. Pilih dengan sengaja agar catatan yang
belum siap tidak ikut direkam.

Simulator keadaan GS-A dibuat untuk belajar offline. `git init` memulai
repositori cerita ini dengan `HEAD` menunjuk ke `main`. Sebelum commit
pertama, belum ada snapshot ujung pada branch tersebut. Baca keadaan
dengan `git status` dan riwayat dengan `git log`. Yang penting untuk
penilaian adalah keadaan yang ditunjukkan oleh model. Format teks
terminal, hash Git asli, dan interaksi perangkat tidak dinilai.

## Contoh terbimbing

Tim taman menyimpan jam layanan dalam `JAM.txt`. Mulai dari
`git init`. Sunting berkas menjadi “Buka 08.00”, jalankan
`git add JAM.txt`, lalu sunting menjadi “Buka 09.00”. Periksa prediksi
sebelum mencatat commit pertama.

| Saat | Working tree | Staging | Commit terbaru |
|---|---|---|---|
| Setelah sunting pertama | Buka 08.00 | belum disiapkan | belum ada |
| Setelah add | Buka 08.00 | Buka 08.00 | belum ada |
| Setelah sunting kedua | Buka 09.00 | Buka 08.00 | belum ada |
| Setelah commit “Catat jam awal” | Buka 09.00 | Buka 08.00 | Buka 08.00 |
| Setelah add ulang dan commit “Perbarui jam” | Buka 09.00 | Buka 09.00 | Buka 09.00 |

Tuliskan pesan singkat yang menjelaskan perubahan. Pada model,
`git commit -m "Perbarui jam"` membutuhkan pesan tak kosong dan
perubahan yang sudah disiapkan. Jika staging sama dengan snapshot
commit saat ini dan tidak ada merge yang sedang diselesaikan,
model menolak commit.

## Latihan terbimbing (`prac-01`, tidak dinilai)

1. Siapkan `LOKASI.txt` dengan isi “Barat”, lalu sunting menjadi “Timur”.
   Prediksi isi commit jika belum melakukan add ulang.
2. Jika draf sudah tepat tetapi staging salah, tuliskan aksi terkecil
   untuk menyelaraskan dua keadaan dan catat pesan yang informatif.
3. Jelaskan mengapa status dan log dapat membantu diagnosis tanpa
   memindahkan draf ke staging.

## Cek pemahaman

Bagian mana yang berubah saat menyunting berkas? Mengapa berkas yang
tampak benar di working tree bisa salah pada commit terbaru?

## Pembahasan latihan (setelah mencoba)

1. Staging masih “Barat”, sehingga commit akan merekam “Barat”.
2. Jalankan `git add LOKASI.txt`, kemudian
   `git commit -m "Perbarui lokasi ke Timur"`.
3. Status membantu mengamati keadaan saat ini. Log membantu menelusuri
   commit yang sudah tercatat. Keduanya tidak menggantikan add.

## Ringkasan

Telusuri working tree, staging, dan snapshot commit secara terpisah.
Jika draf terakhir harus ikut commit, lakukan add setelah draf itu siap.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| repositori | repository | Riwayat proyek dan keadaan yang menyertainya |
| pohon kerja | working tree | Versi berkas yang sedang dikerjakan |
| area staging | staging area | Isi yang disiapkan untuk commit |
| commit | commit | Snapshot yang dicatat dalam riwayat |
| cuplikan | snapshot | Salinan isi pada satu keadaan |
