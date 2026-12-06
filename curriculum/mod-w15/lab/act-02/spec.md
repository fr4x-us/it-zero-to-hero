# Lab 2 — Branch fitur dan merge fast-forward

ID `mod-w15.lab.act-02` · versi 2.0 · 55 menit. Prasyarat Pelajaran 1–3.

## Skenario dan fixture

Publikasikan jadwal fiktif secara lokal pada repositori simulasi kosong.
Mulai dengan satu commit di `main`. Buat branch `fitur` dari commit
tersebut dan pindah ke sana. Catat dua perubahan berurutan pada
`README.txt` di fitur. Pastikan `main` tidak maju sebelum penggabungan.

| Varian | Snapshot dasar | Commit fitur pertama | Commit fitur kedua |
|---|---|---|---|
| A — Agenda galeri | Agenda: draf | Agenda: pameran pagi | Agenda: pameran pagi dan sore |
| B — Jadwal bengkel | Jadwal: draf | Jadwal: sesi awal | Jadwal: sesi awal dan akhir |

Akhiri setiap isi dengan satu baris baru. Cek keadaan bersih dan kembali
ke `main`. Gabungkan `fitur` lalu periksa bahwa sumber sudah dapat
ditelusuri dari main. Ujung lama main masih leluhur sumber dan model
maju langsung tanpa menambah commit gabung. Catat prediksi sebelum
melihat hasil. Saat bekerja, pastikan HEAD menunjuk branch yang dimaksud.

## Contoh terlihat (0 poin)

Pada contoh pamflet, main menunjuk P1 dan `warna` menunjuk P2 yang
berinduk P1. Dari main aktif, merge `warna` membuat main dan warna
menunjuk P2, tanpa P3. Jika HEAD masih warna, menggabungkan main dari
sana tidak memajukan main.

## Penyerahan, skor, dan remedial

Konfirmasi repositori simulasi. Lihat status serta log untuk
membedakan perubahan pointer dari commit baru. Format teks log dan
pesan commit tertentu tidak menjadi kunci.

| ID | Pemeriksaan akhir | Poin |
|---|---|---:|
| C01 | Tepat tiga commit terjangkau dari main. | 8 |
| C02 | Fitur dibuat saat main aktif pada commit pertama main. | 8 |
| C03 | Fitur memiliki tepat dua commit sendiri sejak dibuat. | 8 |
| C04 | Ujung fitur terjangkau dari main. | 8 |
| C05 | Hasil jadwal akhir tercatat di README.txt pada ujung main. | 8 |

Contoh gagal: dua commit tercatat pada fitur, tetapi pelajar hanya
berpindah ke main tanpa menggabungkan. C03 dapat lulus dan C04 gagal.
Tiga commit yang tampak tepat juga belum cukup bila fitur baru dibuat
setelah commit kedua di main. Situasi itu gagal C02 dan C03.
Model menolak switch ketika pohon kerja atau staging belum bersih.
Gunakan status dan kelas kasus untuk mendiagnosis, lalu buat attempt
baru dengan varian VA-2 bila remedial. Seluruh aktivitas offline.
