---
lesson_id: mod-w14.les-01
practice_id: mod-w14.prac-01
content_version: '1.0'
duration_minutes: 35
competencies: [comp-w14-doc-01, comp-w14-content-01]
prerequisites: [Dapat membaca teks dan mengelompokkan informasi]
accessibility:
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
  diagrams: []
---
# 1. Struktur dokumen dan peta halaman

## Tujuan dan manfaat

Susun satu dokumen HTML dengan kepala, judul tab, dan isi. Bentuk hierarki
judul serta navigasi internal yang masih bisa dipahami ketika gaya tidak
ditampilkan. HTML (*HyperText Markup Language*) memberi struktur dan makna
pada informasi. CSS mengatur penyajiannya di Pelajaran 3.

## Dari outline ke pohon elemen

Pikirkan pengumuman perpustakaan. Nama pengumuman adalah judul halaman.
Jam layanan dan aturan kunjungan adalah bagian yang sejajar. Bila aturan
punya subbagian peminjaman, tingkat judul peminjaman berada di bawah
aturan. Tingkat judul menyatakan hubungan isi. Ukuran huruf diatur lewat CSS.

Tag awal dan tag akhir membatasi sebagian besar elemen. Pada
`<p>Jam berubah pada hari libur.</p>`, `p` adalah elemen paragraf.
Atribut menambah informasi di tag awal. Pada `<html lang="id">`,
`lang` menyatakan bahasa utama. Elemen kosong seperti `meta` dan `img`
tidak membungkus anak. Tutup elemen yang bersarang dari yang terdalam.

| Bagian | Fungsi |
|---|---|
| `<!DOCTYPE html>` | Deklarasi awal untuk dokumen HTML modern |
| `html lang="id"` | Akar dokumen serta bahasa utama halaman |
| `head` dan `title` | Metadata dan nama pada tab atau riwayat |
| `body` dan `h1` | Isi dokumen dan judul utama yang dibaca dari halaman |
| `header`, `nav`, `main` | Pengantar, kelompok navigasi, dan isi utama |
| `section`, `footer` | Bagian bertopik dan informasi penutup dokumen |

## Contoh terbimbing

Buat pengumuman perpustakaan dengan dua bagian. Pertama tentukan judul
tab dan judul utama. Kedua beri ID unik pada tiap tujuan. Ketiga tulis
tautan dengan tanda pagar dan ID yang sama. Teks tautan menyebut tujuan,
misalnya “Jam buka”, sehingga pembaca tidak bergantung pada “klik di sini”.

```html
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Informasi Perpustakaan</title>
</head>
<body>
  <header>
    <h1>Pengumuman Perpustakaan</h1>
    <nav>
      <a href="#jam">Jam buka</a>
      <a href="#aturan">Aturan kunjungan</a>
    </nav>
  </header>
  <main>
    <section id="jam">
      <h2>Jam buka</h2>
      <p>Senin sampai Jumat, pukul 09.00–15.00.</p>
    </section>
    <section id="aturan">
      <h2>Aturan kunjungan</h2>
      <ul>
        <li>Isi daftar hadir.</li>
        <li>Kembalikan buku ke meja petugas.</li>
      </ul>
    </section>
  </main>
</body>
</html>
```

Telusuri anak setiap elemen. Kedua tautan berada di dalam `nav` dan kedua
judul bagian berada di dalam `main`. Bila tag penutup `nav` muncul sebelum
tautan kedua, jumlah tautan dokumen tetap dua, tetapi hanya satu yang
bersarang di `nav`. Jika tujuan berganti menjadi `id="jam-baru"`, ubah
`href` yang mengarah ke sana. Pada kasus ini `ul` mewakili aturan sejajar.
Gunakan `ol` untuk langkah yang urutannya penting, seperti daftar prosedur.

## Latihan terbimbing (`prac-01`, tidak dinilai)

1. Tambahkan bagian “Kontak meja” dan tautan navigasinya. Berikan ID unik
   dan gunakan `h2` sejajar dengan dua bagian lain.
2. Buat daftar langkah peminjaman yang berurutan. Jelaskan pilihan elemen
   daftar dan pindahkan satu `li` ke tempat yang keliru untuk didiagnosis.
3. Ubah nama tab tanpa mengubah judul yang terlihat di isi halaman.

## Cek pemahaman

Jika kepala dokumen sudah punya `title`, di manakah judul utama yang
dibaca saat membuka isi? Apakah warna tautan membuktikan tujuan fragmen
sudah benar?

## Pembahasan latihan (setelah mencoba)

1. Tambahkan `href="#kontak"` di dalam `nav` dan satu bagian
   `id="kontak"` di dalam `main`. Nama atribut dan nilai tujuan harus utuh.
2. `ol` membungkus ketiga `li`, misalnya siap kartu, serahkan buku, simpan
   tanggal kembali. Item di luar `ol` tidak lagi menjadi anak daftar itu.
3. Ganti teks di `title` saja. `h1` tetap. Tautan internal diuji dengan
   mencocokkan fragmen dan ID, lalu menelusuri struktur sumber.

## Ringkasan

Mulai dari kerangka, gunakan satu judul utama pada tugas W14, dan beri
judul sejajar untuk topik sejajar. Telusuri pasangan fragmen/ID serta
keberadaan anak di dalam induk. Indentasi membantu membaca struktur.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| elemen | element | Unit struktur dokumen seperti paragraf |
| atribut | attribute | Informasi tambahan pada tag awal |
| judul bagian | heading | Penanda tingkat topik |
| tautan | link | Elemen yang mengarah ke tujuan |
| fragmen | fragment | Bagian tujuan setelah tanda pagar |
