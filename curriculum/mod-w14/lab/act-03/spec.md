# Lab 3 — Tata kartu dengan ruang dan pembungkusan

ID `mod-w14.lab.act-03` · versi 1.0 · 50 menit. Prasyarat Pelajaran 3–4.

## Skenario dan langkah

Atur dua kartu informasi pada satu wadah main. Kedua article menjadi
anak langsung main. Terapkan kelas wadah pada main dan kelas kartu pada
kedua artikel. Tulis satu style di head. Gunakan display flex dan
pembungkusan wrap pada selektor wadah. Tiap artikel punya judul dan satu
paragraf deskripsi. Pertahankan urutan sumber.

| Varian | Wadah | Kartu | Dua judul kartu | Padding | Border | Margin | Gap |
|---|---|---|---|---|---|---|---|
| A | deret-info | kartu-info | Layanan Pagi; Layanan Sore | 10px | 1px solid #243449 | 4px | 12px |
| B | deret-arsip | kartu-arsip | Arsip Gambar; Arsip Catatan | 12px | 2px solid #3f4660 | 6px | 14px |

## Contoh terlihat (0 poin)

Untuk dua pengingat di luar fixture, `.papan { display: flex; flex-wrap: wrap; gap: 8px; }`
membuat wadah flex dengan izin membungkus dan jarak. Jika aturan itu
ditempel pada kelas pengingat, yang ditata adalah isi internal tiap
pengingat. Berikan padding pada selektor pengingat untuk memberi jarak
antara isi kartu dan tepinya.

## Penyerahan dan skor

Tempel satu dokumen HTML statis, lalu konfirmasi. Gunakan nilai deklarasi
dari tabel. Tidak perlu foto layar atau perhitungan piksel hasil render.

| ID | Syarat yang diperiksa | Poin |
|---|---|---:|
| C01 | Satu style di dalam head. | 5 |
| C02 | Nilai padding pada selektor kartu yang ditetapkan. | 5 |
| C03 | Nilai border pada selektor kartu yang ditetapkan. | 5 |
| C04 | Nilai margin pada selektor kartu yang ditetapkan. | 5 |
| C05 | Satu main berkelas dengan tepat dua artikel berkelas serta display: flex pada selektor wadah. | 5 |
| C06 | Selektor wadah memiliki flex-wrap: wrap dan nilai gap yang diminta. | 5 |

Periksa kecocokan token kelas dan hubungan anak langsung dari sumber.
Model mendeteksi atribut kelas terisi, keturunan, dan deklarasi pada
selektor. Jika gap dipindah ke kartu, C06 gagal meskipun kartu punya
padding. Gunakan status dan kelas kasus dari umpan balik. Ubah satu
penyebab, uji ulang, dan buat attempt baru untuk remedial menurut VA-2.
Pratinjau bersifat opsional dan tidak menambah skor.
