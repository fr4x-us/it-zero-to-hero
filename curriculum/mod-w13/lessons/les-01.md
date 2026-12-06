---
lesson_id: mod-w13.les-01
practice_id: mod-w13.prac-01
content_version: '1.1'
duration_minutes: 35
competencies:
- comp-w13-schema-01
- comp-w13-filter-01
prerequisites:
- Membaca tabel dan membandingkan bilangan; tidak memerlukan Python
accessibility:
  alt_text: Semua tabel mempunyai kepala kolom. SQL dan hasil dijelaskan dengan teks; warna dan video
    tidak diperlukan.
  language: id
  tables_with_core_data: true
  english_terms: Dijelaskan dalam konteks dan glosarium
---
# 1. Membaca tabel dan memilih data

## Tujuan dan manfaat

Tentukan apa yang diwakili satu baris, kenali kunci primer dan kunci asing,
lalu tulis kueri yang memilih baris, kolom, dan label keluaran. Ini dasar
membuat laporan yang dapat diperiksa kembali tanpa menyalin data tangan.

## Dari benda nyata ke skema

Basis data relasional menyimpan fakta dalam tabel. **Butir data per baris**
(*grain*) adalah janji desain: satu baris `koleksi` berarti satu eksemplar,
bukan satu judul. Dua eksemplar judul yang sama tetap dua baris. Kunci primer
mengidentifikasi baris; judul yang bisa berulang bukan pengganti ID. Kunci
asing pada `peminjaman.id_koleksi` menunjuk eksemplar yang dipinjam.
Banyak peminjaman dapat menunjuk satu koleksi. Kunci asing tidak harus unik.

| id | judul | rak | halaman |
|---:|---|---|---:|
| 8 | Atlas | Utara | 120 |
| 2 | Botani | Utara | 90 |
| 11 | Atlas | Barat | 120 |
| 5 | Cerita | Barat | 60 |

Tabel berisi empat eksemplar. ID 8 dan 11 memiliki judul dan jumlah halaman
sama, tetapi ID berbeda. Diagram teks: `koleksi.id ← peminjaman.id_koleksi`
berarti satu eksemplar dapat direferensikan oleh nol atau banyak peminjaman.

Skema adalah definisi tabel; fixture adalah data contoh. Pada SQLite,
literal teks memakai tanda kutip tunggal, angka contoh ini memakai
`INTEGER`, dan `NULL` berarti informasi tidak tersedia. Teks kosong
`''`, angka `0`, dan `NULL` mempunyai arti berbeda. Selama W13 kita
memilih data bertipe sesuai skema latihan. Ini model pembelajaran: SQLite
memakai kelas penyimpanan dan *type affinity* (kecenderungan tipe), sehingga
deklarasi kolom biasa tidak selalu cukup untuk menolak semua tipe yang salah.

## Contoh terbimbing: baca sebelum menulis

Cari judul dan jumlah halaman untuk eksemplar dari Utara yang mempunyai
setidaknya 100 halaman. Telusuri tabel satu baris pada satu waktu.

```sql
SELECT judul, halaman AS panjang
FROM koleksi
WHERE rak = 'Utara' AND halaman >= 100;
```

1. `FROM` menentukan sumber dan makna satu baris.
2. `WHERE` mempertahankan kondisi yang bernilai benar. ID 8 lolos kedua
   syarat; ID 2 gagal ambang, ID 11 gagal rak, dan ID 5 gagal keduanya.
3. `SELECT` memproyeksikan kolom dalam urutan yang diminta. Hasil satu baris:
   `Atlas | 120`. `AS panjang` mengubah label keluaran, bukan skema tabel.

`=`, `<>`, `<`, `<=`, `>` dan `>=` membaca nilai secara berpasangan.
`AND` meminta kedua syarat dan `OR` menerima minimal satu. `NOT` menukar
benar dan salah. Jika hasil kondisi tidak diketahui (`UNKNOWN`), `NOT`
tetap menghasilkan `UNKNOWN`, seperti dijelaskan pada Pelajaran 2.
Pakai tanda kurung untuk membedakan `rak = 'Utara' AND
(halaman < 80 OR halaman >= 100)` dari `(rak = 'Utara' AND halaman < 80)
OR halaman >= 100`. ID 11 lolos bentuk kedua, tetapi tidak yang pertama.

`SELECT judul` mempertahankan kedua baris Atlas. `SELECT DISTINCT judul`
membuat satu baris per judul. Pada `DISTINCT judul, rak`, yang dibuat unik
adalah **pasangan** judul dan rak. Mengubah kolom yang dipilih dapat
mengubah jumlah baris DISTINCT, walaupun sumbernya tetap sama.

## Latihan terbimbing (`prac-01`, tidak dinilai)

1. Untuk tabel di atas, tulis kueri yang menampilkan `id` dan `judul`
   untuk eksemplar dari Barat dengan 60 sampai 120 halaman, inklusif.
2. Abaikan rak untuk langkah ini dan bandingkan hanya syarat halaman.
   Seorang teman memakai `halaman <= 60 OR halaman >= 120`. Uji ID 5,
   ID 11, dan ID 2. Jelaskan mengapa itu bukan tes rentang.
3. Sebutkan data apa yang hilang jika laporan eksemplar mengganti
   `SELECT id, judul` dengan `SELECT DISTINCT judul`.

## Cek pemahaman

Apakah urutan hasil SQL ditentukan oleh urutan tabel di halaman ini?
Apakah alias dapat dipakai untuk mengganti ID eksemplar?

## Pembahasan latihan (setelah mencoba)

1. `SELECT id, judul FROM koleksi WHERE rak = 'Barat' AND
   halaman >= 60 AND halaman <= 120;` menghasilkan ID 11 dan 5,
   tanpa janji urutan. Angka 60 dan 120 termasuk.
2. ID 5 dan 11 lolos, 2 tidak; 90 seharusnya lolos tes rentang. Bentuk itu
   memilih kedua ujung dan bagian luar, bukan bagian di antaranya.
3. Kedua eksemplar Atlas melebur. Tanpa ID, laporan tak bisa lagi membedakan
   eksemplar. Alias hanya memberi label keluaran. Tanpa `ORDER BY`, tidak
   ada janji urutan.

## Ringkasan

Tulis dahulu arti satu baris dan kolom yang dibutuhkan. Periksa satu nilai
tepat pada batas. Pilih DISTINCT hanya bila satu baris per nilai/pasangan
sesuai tujuan laporan.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| tabel | table | Kumpulan baris dengan kolom bernama |
| baris | row | Satu fakta pada tingkat perincian tertentu |
| kolom | column | Atribut yang sama untuk setiap baris |
| kueri | query | Permintaan pengolahan data |
| kunci primer | primary key | Pengenal unik satu baris |
| kunci asing | foreign key | Rujukan dari baris ke kunci tabel terkait |
