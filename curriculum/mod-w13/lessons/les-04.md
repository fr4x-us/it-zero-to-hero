---
lesson_id: mod-w13.les-04
practice_id: mod-w13.prac-04
content_version: '1.0'
duration_minutes: 35
competencies:
- comp-w13-schema-01
- comp-w13-state-01
- comp-w13-verify-01
prerequisites:
- mod-w13.les-01
- mod-w13.les-03
accessibility:
  alt_text: Perubahan ditunjukkan dengan daftar baris sebelum dan sesudah plus deskripsi teks.
  language: id
  tables_with_core_data: true
  english_terms: Dijelaskan dalam konteks dan glosarium
---
# 4. Membuat tabel dan menguji perubahan data

## Tujuan dan manfaat

Definisikan tabel kecil, perkirakan baris yang akan ditulis atau dihapus,
dan uji keadaan akhir tanpa membahayakan data lain. Pahami perbedaan kueri
baca, perubahan data, serta masalah isi jawaban dan masalah evaluator.

## Skema dan perubahan yang dapat diprediksi

```sql
CREATE TABLE antrean (
  id INTEGER PRIMARY KEY,
  nama TEXT NOT NULL,
  giliran INTEGER NOT NULL,
  catatan TEXT
);
INSERT INTO antrean (id, nama, giliran, catatan)
VALUES (6, 'Nisa', 2, NULL);
INSERT INTO antrean (id, nama, giliran, catatan)
VALUES (9, 'Iwan', 3, 'Konfirmasi');
```

`NOT NULL` mewajibkan nilai. Kunci primer menjaga identitas baris.
`INSERT` dengan daftar kolom eksplisit menyelaraskan nilai dengan namanya
dan lebih jelas daripada mengandalkan urutan kolom. `UPDATE` mengubah
kolom yang disebut, `DELETE` menghapus baris, dan `SELECT` membaca hasil.
CREATE TABLE adalah definisi struktur (DDL), sedangkan INSERT, UPDATE,
DELETE adalah manipulasi data (DML).

Untuk memindahkan Iwan ke giliran 1, pilih calon baris dengan
`SELECT id, giliran FROM antrean WHERE id = 9;` terlebih dahulu.
Baru lakukan perubahan dan baca kembali.

```sql
UPDATE antrean SET giliran = 1 WHERE id = 9;
SELECT id, giliran FROM antrean ORDER BY id ASC;
```

Dua pasangan hasil: `(6,2)` dan `(9,1)`. Cek kedua baris; melihat
hanya ID 9 tidak mengungkap bila ID 6 ikut berubah karena WHERE hilang.
`DELETE FROM antrean WHERE id = 9;` selanjutnya menyisakan ID 6. Di lab
SQL, setiap pemeriksaan DML dimulai dari fixture baru. Dua pemeriksaan
terpisah tidak dapat saling mengandalkan mutasi hasil pemeriksaan lain.

## Membangun argumen pengujian

Tuliskan keadaan awal, perintah, keadaan akhir, dan keadaan yang **harus
tetap utuh**. Uji ID hadir, ID tidak hadir, batas, dan sedikitnya satu baris
tetangga yang tak boleh berubah. Periksa seluruh baris setelah DML.
Pembanding query menilai hasil pada fixture, bukan ejaan teks SQL.

- Jawaban kosong/tidak terbaca: pemeriksaan terkait bernilai 0. SQL salah
  sintaks, di luar cakupan, atau hasilnya keliru: gagal pada pemeriksaan
  terkait, tanpa menghapus kredit yang sudah tepat.
- Jika evaluator atau konten gagal, itu `EVALUATION_ERROR`, bukan skor 0;
  evaluasi ulang dari submission yang sama.
- Praktik berlangsung pada basis data latihan terpisah yang di-reset.
  `ATTACH`, `PRAGMA`, ekstensi, subquery, window function, `RIGHT/FULL
  JOIN`, `WITH`, `UNION`, trigger, view, dan indeks berada di luar subset
  penilaian. SQLite desktop untuk verifikasi fixture tidak membuktikan
  mekanisme isolasi maupun versi SQLite Android.

## Latihan terbimbing (`prac-04`, tidak dinilai)

1. Prediksi keadaan akhir dari dua INSERT di awal lalu
   `UPDATE antrean SET catatan = 'Tukar' WHERE giliran = 2;`. Uji satu
   kondisi yang membedakannya dari UPDATE tanpa WHERE.
2. Dalam basis awal, hapus entri dengan catatan tidak diketahui saja.
   Jelaskan mengapa menguji `catatan = NULL` gagal.
3. Usulkan fixture minimal yang menangkap INSERT salah urutan kolom dan
   DELETE terlalu luas. Apa bukti keberhasilan masing-masing?

## Cek pemahaman

Jika dua query baca mengembalikan nilai serupa tetapi satu mengubah tabel,
apakah keduanya dapat saling menggantikan? Mengapa reset diperlukan?

## Pembahasan latihan (setelah mencoba)

1. ID 6 memperoleh `Tukar`; ID 9 harus tetap `Konfirmasi`. UPDATE tanpa
   WHERE akan mengubah keduanya, sehingga baris kontrol mengungkap galat.
2. `DELETE FROM antrean WHERE catatan IS NULL;` menyisakan ID 9.
   `= NULL` memberi unknown, sehingga tidak ada yang dipilih.
3. Gunakan teks yang bukan representasi angka dan nilai giliran yang bisa
   dibedakan. Periksa tipe dan posisi setiap kolom. Untuk DELETE, sediakan
   setidaknya satu sasaran dan satu bukan sasaran. Periksa isi seluruh
   tabel. Query baca dan DML punya kontrak berbeda; reset mencegah satu
   evaluasi menyamarkan kesalahan evaluasi berikutnya.

## Ringkasan

Pisahkan skema, fixture, serta keadaan yang dinilai. Periksa calon baris
sebelum DML, dan saksi non-sasaran sesudah DML. Simpan data latihan
terpisah dari data aplikasi.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| skema | schema | Definisi tabel, kolom, dan batasan |
| kasus uji | test case | Kondisi, aksi, dan hasil untuk satu pemeriksaan |
| galat | error | Kegagalan dengan penyebab yang perlu diklasifikasi |
| keadaan tabel | table state | Isi tabel pada saat pemeriksaan |
