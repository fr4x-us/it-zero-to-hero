# Lab 2 — Panel informasi yang dapat dibaca

ID `mod-w14.lab.act-02` · versi 1.0 · 55 menit. Prasyarat Pelajaran 1–2.

## Skenario dan langkah

Buat halaman jadwal dengan satu gambar informatif, satu tabel dua kolom
dan dua baris data, serta formulir latihan. Tulis makna gambar, pisahkan
kepala dan isi tabel, lalu pasangkan label dan kontrol. Halaman tidak
mengirim data dan tidak menggunakan internet.

| Varian | Caption dan kolom | Baris data | Label dan ID kontrol | Tombol |
|---|---|---|---|---|
| A | Jadwal Kebun; Hari, Kegiatan | Rabu — Menyiram; Jumat — Menyiapkan bibit | Kegiatan pilihan (`pilihan`), Waktu pilihan (`waktu`) | Coba pilihan |
| B | Jadwal Lokakarya; Sesi, Kegiatan | Pagi — Melipat kertas; Sore — Membuat penanda | Tema pilihan (`tema`), Sesi pilihan (`sesi`) | Lihat simulasi |

Gunakan [ikon buku tersemat](../assets.md). Tulis alt yang relevan untuk
halaman jadwal. Gunakan `thead`, `tbody` dan dua `th scope="col"`.
Cocokkan atribut for setiap label dengan ID unik kontrol. Gunakan
`type="text"` untuk input dan `type="button"` untuk tombol tanpa skrip.
Nama field boleh mengikuti ID. Gunakan hanya data fiktif.

## Contoh terlihat (0 poin)

Pada halaman pendataan alat, `<label for="alat">Nama alat</label>`
mengarah ke `<input id="alat" name="inventaris" type="text">`.
Mengganti for menjadi inventaris meninggalkan atribut terisi, tetapi
memutus hubungannya. Pengecekan keberadaan dan kecocokan berbeda.

## Penyerahan dan skor

Tempel satu dokumen HTML dan konfirmasi. Setiap kelompok berikut dinilai
secara independen.

| ID | Syarat yang diperiksa | Poin |
|---|---|---:|
| C01 | Satu img dengan src dan alt terisi. | 5 |
| C02 | Satu table memuat satu caption. | 5 |
| C03 | Satu thead di tabel memuat dua th dengan scope terisi. | 5 |
| C04 | Satu tbody di tabel memuat dua tr dan seluruh empat td. | 5 |
| C05 | Satu form memuat kedua label dan kedua input. | 5 |
| C06 | Kedua label memiliki for terisi. | 5 |
| C07 | Kedua input mempunyai id, name, dan type terisi. | 5 |
| C08 | Satu tombol di form memiliki type terisi. | 5 |

Jika label berada di luar form, C05 bisa gagal walau atributnya masih
memenuhi C06. Model menguji atribut terisi. Periksa makna alt, kecocokan
for/id, jenis kontrol, dan penempatan tiap nilai di kolom yang tepat
dari sumber. Umpan balik memakai status dan kelas kasus. Remedial memakai
attempt baru dengan pemilihan varian VA-2. Pratinjau tidak dinilai.
