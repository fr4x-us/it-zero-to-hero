---
lesson_id: mod-w15.les-02
practice_id: mod-w15.prac-02
content_version: '1.0'
duration_minutes: 40
competencies: [comp-w15-commit-01, comp-w15-branch-01]
prerequisites: [mod-w15.les-01]
accessibility:
  diagrams:
  - id: w15-head-pointers
    alt: Kedua branch berasal dari C1. Setelah satu commit di fitur, fitur menunjuk C2 dan main tetap di C1.
    long_description: C1 adalah induk C2. HEAD menunjuk fitur. Branch main masih menamai C1 meski C2 sudah ada di repositori.
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
---
# 2. Branch, HEAD, dan jejak induk

## Tujuan dan manfaat

Prediksi branch aktif sebelum mencatat perubahan. Baca riwayat dari
ujung branch menuju induk dan bedakan keberadaan commit dalam
repositori dengan keterjangkauannya dari branch tertentu. Ini menjaga
pekerjaan baru terpisah dari jalur utama sampai siap digabung.

## Penunjuk yang bergerak

Cabang Git adalah nama yang menunjuk ke commit ujung. Branch baru
mulai dari commit aktif, sehingga tidak menyalin seluruh riwayat dan
tidak membuat commit. `git branch fitur` membuat nama tersebut
tanpa berpindah. `git switch fitur` membuat `fitur` aktif. `HEAD`
berperan sebagai penunjuk ke branch aktif; dalam subset latihan
ia tidak digunakan untuk berpindah langsung ke ID commit.

Saat commit dibuat, branch aktif bergerak ke commit baru dan branch
lain tetap. Setiap commit biasa setelah commit pertama memiliki satu
induk, yaitu ujung branch aktif sebelumnya. Pembacaan graf dari suatu
ujung menuju induk menentukan commit yang dapat dicapai dari branch itu.

```text
C1 <--- C2
^       ^
main    fitur
        ^
        HEAD
```

C1 dapat dicapai dari main dan fitur. C2 hanya dapat dicapai dari fitur
pada gambar ini. Artinya main belum berisi C2 meski C2 ada di repositori.
Pada GS-A, perpindahan branch hanya dilakukan setelah working tree
dan staging bersih terhadap snapshot branch aktif. Ini aturan latihan;
Git asli memiliki aturan perpindahan yang lebih lengkap.

## Contoh terbimbing

Di cabang utama, simpan “Ada 4 meja” dalam `RUANG.txt` sebagai C1.
Di simulasi, buat branch `papan` dari main. Periksa branch aktif
sebelum pindah. Pindah ke `papan`, ubah teks menjadi “Ada 5 meja”,
lalu stage dan commit. Pindah kembali ke main.

| Aksi setelah C1 | HEAD | Ujung main | Ujung papan | Isi pohon kerja |
|---|---|---|---|---|
| Buat branch papan | main | C1 | C1 | Ada 4 meja |
| Switch papan | papan | C1 | C1 | Ada 4 meja |
| Edit, add, commit | papan | C1 | C2 | Ada 5 meja |
| Switch main | main | C1 | C2 | Ada 4 meja |

Saat kembali ke main, C2 tetap tersimpan di papan. Jika yang terlihat
adalah versi lama, periksa branch aktif sebelum menyimpulkan data hilang.
Gunakan status sebelum berpindah dan log untuk menghubungkan snapshot
dengan riwayat. Pada Git asli, istilah checkout lebih luas; simulator
hanya memakai `switch` sesuai subset.

## Latihan terbimbing (`prac-02`, tidak dinilai)

1. Dari A pada main, buat branch `poster`, tetapi jangan switch.
   Jika sekarang mencatat B, branch mana yang bergerak?
2. Anda sedang di poster dengan draf yang belum dicatat. Apa akibat
   meminta switch main pada GS-A, dan mengapa?
3. Jika ujung satu branch E berinduk D, dan D berinduk C,
   berapa commit yang dapat dicapai dari E bila C tidak berinduk?

## Cek pemahaman

Apa perbedaan antara “commit ada dalam repositori” dan “commit dapat
dicapai dari ujung main”?

## Pembahasan latihan (setelah mencoba)

1. Main bergerak ke B karena HEAD masih di main, poster tetap di A.
2. Model menolak switch. Selesaikan draf yang ingin dicatat dengan
   add dan commit pada branch yang tepat, kemudian periksa keadaan.
3. Tiga, yaitu E, D, dan C. Mengikuti orang tua berhenti pada C.

## Ringkasan

Buat branch, pindah secara eksplisit, kemudian periksa HEAD sebelum
menyunting. Snapshot berubah saat berpindah ke branch lain yang bersih,
tetapi commit branch lama tetap ada.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| cabang Git (branch) | branch (Git) | Nama yang menunjuk commit ujung |
| ujung cabang | branch tip | Commit yang ditunjuk branch saat ini |
| induk | parent | Commit pendahulu yang ditunjuk commit lain |
| leluhur | ancestor | Commit yang dapat ditelusuri melalui hubungan induk |
| penunjuk aktif | HEAD | Penunjuk posisi kerja, yaitu branch aktif dalam subset GS-A |
