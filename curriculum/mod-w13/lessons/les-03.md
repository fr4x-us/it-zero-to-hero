---
lesson_id: mod-w13.les-03
practice_id: mod-w13.prac-03
content_version: '1.0'
duration_minutes: 40
competencies:
- comp-w13-schema-01
- comp-w13-join-01
- comp-w13-verify-01
prerequisites:
- mod-w13.les-01
- mod-w13.les-02
accessibility:
  alt_text: Hubungan dan tabel hasil dijelaskan dengan teks dan kepala kolom; tidak mengandalkan diagram
    visual.
  language: id
  tables_with_core_data: true
  english_terms: Dijelaskan dalam konteks dan glosarium
---
# 3. Menggabungkan tabel tanpa kehilangan makna

## Tujuan dan manfaat

Telusuri relasi satu-ke-banyak, bedakan INNER dan LEFT JOIN, temukan entitas
yang belum mempunyai pasangan, dan periksa apakah hasil yang terlihat sama
masih berbeda dalam tipe, urutan, atau jumlah salinan baris.

## Satu kunci, banyak peristiwa

Bayangkan tabel `ruang(id, nama)` dan `reservasi(id, ruang_id, jam, catatan)`.
Teks hubungan: satu `ruang.id` dapat diacu oleh nol atau banyak
`reservasi.ruang_id`. Nama ruang boleh berulang; gabungkan dengan ID,
bukan dengan nama. Contoh berikut bukan fixture penilaian.

| ruang.id | ruang.nama |
|---:|---|
| 1 | Utara |
| 2 | Tengah |
| 3 | Barat |

| reservasi.id | ruang_id | jam | catatan |
|---:|---:|---:|---|
| 10 | 1 | 9 | NULL |
| 11 | 1 | 9 | Tim A |
| 17 | 2 | 10 | NULL |

`INNER JOIN` membuat satu baris per pasangan yang cocok. Untuk ruang 1
muncul dua baris, ruang 2 satu, ruang 3 nol. Dari hasil itu, proyeksi
`ruang.nama, reservasi.jam` menghasilkan dua salinan `Utara | 9`.
Menghapus duplikat di laporan jumlah reservasi akan menghilangkan kejadian
yang benar-benar berbeda. Kueri dan hasil yang dapat ditelusuri:

```sql
SELECT r.nama, p.jam
FROM ruang AS r
INNER JOIN reservasi AS p ON p.ruang_id = r.id
ORDER BY r.id ASC, p.id ASC;
```

Urutan hasil: Utara | 9, Utara | 9, Tengah | 10. Pasangan ID ruang
dan ID pemesanan membuat urutan penuh; dua baris keluaran pertama
tetap identik karena ID tidak diproyeksikan.

`LEFT JOIN` menambah satu baris pelengkap untuk
Barat dengan kolom sisi kanan NULL; ruang lain tetap muncul sebanyak jumlah
pasangannya.

```sql
SELECT r.id, r.nama
FROM ruang AS r
LEFT JOIN reservasi AS p ON p.ruang_id = r.id
WHERE p.id IS NULL
ORDER BY r.id ASC;
```

Hasil `3 | Barat`. Syarat memeriksa ID sisi kanan yang dijamin tidak NULL
pada pasangan sah. `p.catatan IS NULL` justru juga mengembalikan Utara dan
Tengah karena catatan boleh hilang meski reservasinya ada. `WHERE p.jam = 9`
menghapus baris pelengkap karena NULL tidak memenuhi persamaan. Jika tujuan
laporan adalah mempertahankan **semua** ruang sambil mencari pasangan jam 9,
tempatkan syarat jam pada `ON`. Hasil LEFT JOIN adalah semua ruang dengan
nol, satu, atau banyak reservasi jam 9; NULL di kanan berarti tidak ada
pasangan **sesuai ON**, belum tentu tidak ada reservasi sama sekali.

| Maksud | Konstruksi | Indikator kesalahan |
|---|---|---|
| Hanya pasangan nyata | INNER JOIN dengan ON pada kunci terkait | Menggabungkan nama menimbulkan pasangan palsu |
| Semua entitas induk | LEFT JOIN dari induk | Filter sisi kanan di WHERE dapat menghapus induk tanpa pasangan |
| Hanya induk tanpa anak | LEFT JOIN lalu IS NULL pada kunci kanan | Memeriksa kolom kanan nullable memberi positif palsu |
| Hitung anak termasuk nol | COUNT(kunci_anak) setelah LEFT JOIN | COUNT(*) memberi 1 pada baris pelengkap |

## Membaca bukti hasil

Untuk kumpulan hasil tanpa urutan wajib, penilai memakai **multiset**:
`[Utara, Utara, Tengah]` setara dengan susunan balik yang sama
frekuensinya, tetapi berbeda dari `[Utara, Tengah]`. Untuk urutan wajib,
susunan baris dibandingkan persis. Jumlah dan urutan kolom selalu dihitung;
label dibandingkan jika alias diminta. Integer `1` berbeda dari teks
`'1'`. Dua sel NULL cocok dalam pembanding hasil; ini bukan berarti
`NULL = NULL` benar di SQL. Karena yang diuji hasil, kueri setara dapat
lulus. Satu fixture contoh saja tidak membuktikan ekuivalensi umum.

## Latihan terbimbing (`prac-03`, tidak dinilai)

1. Lacak LEFT JOIN di atas tanpa WHERE. Tuliskan pasangan ID, termasuk
   pasangan pelengkap. Hitung anak tiap ruang dengan COUNT.
2. Prediksi ruang yang muncul bila `p.jam = 9` ditempatkan di ON,
   lalu bandingkan jika dipindah ke WHERE.
3. Tentukan dua tabel uji minimal yang membedakan solusi benar dari
   `WHERE p.catatan IS NULL`.

## Cek pemahaman

Apakah menggabungkan fakta lalu mengagregasi selalu aman untuk hitungan
induk? Apa yang harus didefinisikan sebelum memakai DISTINCT?

## Pembahasan latihan (setelah mencoba)

1. `(1,10), (1,11), (2,17), (3,NULL)`. COUNT kunci anak: 2, 1, 0.
2. ON: ruang 1 dua pasangan; ruang 2 dan 3 satu pelengkap masing-masing.
   WHERE: hanya kedua pasangan ruang 1 bertahan.
3. Buat satu induk dengan anak bercatatan NULL, dan satu induk tanpa anak.
   Kueri benar hanya memilih yang kedua. Untuk agregat, tentukan dahulu
   tingkat perincian; menghitung baris gabungan tidak sama dengan menghitung
   induk. DISTINCT boleh bila objek unik yang ingin dihitung jelas.

## Ringkasan

Rencanakan sisi kiri sesuai populasi laporan. Periksa kunci nyata sisi
kanan untuk anti-join (mencari entitas tanpa pasangan). Uji pasangan rangkap,
pasangan bernilai NULL dan induk tanpa pasangan.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| penggabungan tabel | join | Memasangkan baris menurut kondisi |
| penggabungan kiri | left join | Semua baris kiri dipertahankan |
| multiset | multiset | Kumpulan yang menyimpan frekuensi tiap nilai |
| kardinalitas relasi | relationship cardinality | Banyak pasangan yang diizinkan untuk satu entitas |
