# Mini-project W15 — Riwayat proyek dengan branch

ID `mod-w15.project` · versi 2.0 · 90 menit. Prasyarat Pelajaran 1–4.

## Tujuan dan fixture

Bangun riwayat fiktif panduan meja bacaan. Mulai dari repositori GS-A
kosong. Panduan ada di `README.txt`. Semua kerja berlangsung di simulasi
offline.

| Tahap | Isi satu baris README.txt |
|---|---|
| Dasar pada main | Layanan: membaca di tempat |
| Perubahan pada main | Layanan: periksa kartu |
| Perubahan pada fitur | Layanan: pinjam terjadwal |

Buat `fitur` dari `main` setelah commit dasar. Gunakan hanya kedua
nama branch tersebut. Tiap branch harus memiliki perubahan terpisah
atas dasar yang sama. Ketika main aktif dan kedua branch bersih,
gabungkan fitur. Simpan hasil kesepakatan berikut di README.

```text
Layanan: pinjam terjadwal
Persiapan: periksa kartu
```

Akhiri setiap baris dengan Enter, termasuk baris terakhir. Simpan
resolusi sebagai commit gabung terakhir pada main. Periksa bahwa
commit tersebut berinduk ujung main lama dan ujung fitur.

## Deliverable dan langkah kerja

Serahkan satu repositori simulasi pada isian **Repositori**. Konfirmasi
penyerahan dan jawab lima soal alasan K4 terpisah. Tentukan apa yang
harus dicatat pada setiap tahap. Setelah penyiapan dasar, buat fitur
sebelum membuat perubahan cabang. Boleh menyelesaikan commit main
atau fitur terlebih dahulu setelah branch dibuat. Namun saat
menggabungkan, pastikan main aktif dan staging bersih.

Contoh sepadan pada proyek lain: kedua jalur berawal dari satu
catatan, membuat isi berbeda, dan commit resolusi menghubungkan
keduanya. Contoh gagal: satu jalur tetap pada basis sehingga merge
maju langsung, lalu pelajar menulis hasil akhir sebagai commit biasa.
Isi bisa cocok, tetapi graf tidak menunjukkan resolusi tiga arah.

## Rubrik MR-A

| Kriteria | Poin | Pemeriksaan |
|---|---:|---|
| K1 keadaan | 60 | Enam pemeriksaan × 10 sesuai D-33 A.3, dirinci di bawah. |
| K2 kelengkapan | 20 | Isian repositori terbaca sebagai urutan GS-A dan menghasilkan repositori terinisialisasi dengan commit. |
| K3 struktur | 10 | Dua pemeriksaan × 5. Graf hanya memiliki main dan fitur yang bercabang dari jalur main. Ujung main adalah resolusi berinduk dua dari konflik README. |
| K4 alasan | 10 | Lima soal CE-S1 × 2 tentang proyek. Setiap jawaban dinilai terpisah. |

K1 memeriksa enam keadaan berikut yang masing-masing bernilai 10.

1. Sedikitnya empat commit terjangkau dari ujung main.
2. Branch fitur dibuat ketika main aktif. K1.c02 membaca asal yang
   tercatat saat branch dibuat. Dua branch yang menunjuk basis sama
   belum membuktikan nama branch asalnya.
3. Fitur punya sedikitnya satu commit sendiri sejak dibuat.
4. Ujung fitur terjangkau dari main.
5. Ujung main adalah commit resolusi dengan dua induk. K1.c05 memeriksa
   ujung fitur sebagai induk kedua, perubahan README yang berbeda dari
   basis pada kedua jalur, dan resolusi README bebas penanda.
6. Isi README pada commit ujung main tepat seperti kesepakatan.

K3 tetap memeriksa struktur yang diminta, termasuk dua nama branch,
basis pada jalur main, dan bentuk graf resolusi. Bukti asal dan konflik
tetap dinilai langsung di K1. Pemeriksa dokumentasi menjalankan aturan
GS-A K1. Audit penulis terpisah memeriksa contoh aturan K2 dan K3.

Jika isian repositori kosong, K1–K3 tidak memperoleh kredit, dan
jawaban K4 masih dapat dinilai. Pernyataan selesai dan teks pesan
commit tidak menjadi bukti keadaan. Umpan balik menampilkan status
dan kelas kasus. Galat evaluator dapat dinilai ulang pada submission
yang sama. Remedial MPV-A memakai brief tetap dan attempt baru dari
salinan submission sebelumnya. Runtime simulator Android belum
diverifikasi.
