# Mini-project W14 — Halaman profil statis

ID `mod-w14.project` · versi 1.0 · 90 menit dalam sesi fleksibel.

## Tujuan dan fixture

Nara adalah tokoh rekaan yang mendokumentasikan cerita lingkungan
setempat. Buat profil untuk memperkenalkan minat dan kegiatan Nara.
Profil tetap terbaca melalui struktur sumber dan dapat dinilai tanpa
pratinjau. Pakai hanya konten fiktif, tanpa skrip, tautan jaringan,
atau pengiriman formulir.

| Bagian | ID tujuan | Isi awal |
|---|---|---|
| Tentang | tentang | Perkenalan Nara dan tiga minat: membaca arsip, mencatat peta, merawat koleksi |
| Kegiatan | kegiatan | Kartu Arsip Keluarga dan Peta Kampung; tabel jadwal di bawah |
| Kontak simulasi | kontak | Keterangan simulasi, input Sapaan rekaan dan tombol Lihat contoh |

| Hari | Kegiatan |
|---|---|
| Senin | Membaca arsip |
| Rabu | Menelaah peta |

Gunakan [ikon buku studi](../assets.md) dengan alternatif yang menjelaskan
maknanya pada profil. Tautkan ketiga tujuan dengan fragmen di nav.
Gunakan daftar tanpa urutan untuk minat. Pakai caption Jadwal belajar,
kepala kolom dengan scope, serta input berlabel (id sapaan) dan tombol
bertipe button tanpa tindakan.

## Deliverable dan langkah kerja

Serahkan dokumen pada isian `profil.html` dan jawab lima soal K4
yang tampil terpisah. Nama tab menjelaskan profil dan satu h1 menyebut
judul utama. Buat tiga section di dalam main dengan h2 sejajar, lalu h3
pada setiap kartu. Dua artikel merupakan anak langsung wadah berkelas
deret-profil. Kelas masing-masing artikel adalah kartu-profil. Letakkan
satu style di dalam head.

| Selektor | Deklarasi yang diminta |
|---|---|
| `.deret-profil` | display: flex; flex-wrap: wrap; gap: 16px |
| `.kartu-profil` | padding: 12px; border: 1px solid #304b78; margin: 4px |

1. Bentuk outline dari judul utama, tiga judul bagian, serta judul kartu.
2. Tulis pasangan fragmen/ID, lalu cek jumlah tautan dalam nav.
3. Tempatkan aset dan alt, tabel, serta kontrol. Cocokkan for dan id.
4. Pisahkan deklarasi wadah dari deklarasi kotak. Baca ulang sumber.
5. Konfirmasi pengiriman dan jawab K4.

Contoh yang diterima pada tugas analog: tiga tautan berada dalam nav
walau dikemas dalam paragraf. Contoh gagal: satu dari tiga tautan
berada di footer sehingga syarat nesting gagal. Bila kartu tampak
sejajar tetapi display: flex hanya pada kelas kartu, syarat deklarasi
pada wadah juga gagal.

## Penilaian

| Kriteria | Poin | Bukti |
|---|---:|---|
| K1 kebenaran | 60 | Enam pemeriksaan bernilai 10: outline, nav/daftar, gambar, tabel, formulir, deklarasi kotak dan flex. |
| K2 deliverable | 20 | Isian profil.html ada dan dapat diurai menjadi sedikitnya satu elemen. |
| K3 format | 10 | Dua pemeriksaan bernilai 5: deklarasi HTML dan lang; jumlah head/body dan nesting title/style. |
| K4 alasan | 10 | Lima soal alasan tentang profil ini; dua poin per jawaban benar, dinilai terpisah. |

K1 menguji hitungan, nesting, atribut terisi, dan nilai deklarasi pada
selektor. Periksa makna alt, kecocokan nilai atribut, dan pasangan kelas
dengan selektor saat membaca sumber. Skor bergantung pada pemeriksaan
yang lulus. Jika profil tidak diserahkan, hanya kriteria yang bergantung
pada isian itu bernilai nol. Centang selesai, tangkapan layar, dan
refleksi tidak mendapat poin. Galat evaluator dapat dinilai ulang dari
submission yang sama.

Umpan balik memberikan status serta kelas kasus. Remedial MPV-A memakai
brief yang sama dan membuat attempt baru dari salinan submission lama.
Pratinjau tidak memengaruhi skor. Kompatibilitas serta isolasi WebView
Android belum diverifikasi.
