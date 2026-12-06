---
lesson_id: mod-w14.les-03
practice_id: mod-w14.prac-03
content_version: '1.0'
duration_minutes: 40
competencies: [comp-w14-style-01, comp-w14-verify-01]
prerequisites: [mod-w14.les-01, mod-w14.les-02]
accessibility:
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
  diagrams: []
---
# 3. Selektor, deklarasi, dan ruang pada kotak

## Tujuan dan manfaat

Hubungkan HTML dengan gaya internal. Pilih elemen yang dituju, bedakan
ruang di dalam dan di luar batas kotak, lalu diagnosis gaya yang tidak
memengaruhi elemen yang diharapkan. Satu aturan kelas memungkinkan ciri
yang sama diterapkan ke beberapa bagian.

## Cara membaca satu aturan

`.catatan { padding: 12px; }` terdiri dari selektor `.catatan` dan deklarasi
`padding: 12px`. Dalam deklarasi, `padding` adalah properti dan `12px`
adalah nilainya. Titik pada selektor menandai kelas. Di HTML, nilai
atributnya ditulis `class="catatan"`. Selektor `p` mencocokkan elemen
paragraf; `#jadwal` mencocokkan ID `jadwal` yang seharusnya unik. Kelas
bisa dipakai berulang dan satu elemen dapat memiliki beberapa kelas
yang dipisah spasi.

Dalam W14 tempel gaya internal melalui `style` di `head`. Bila dua
aturan kelas yang identik menuliskan properti yang sama tanpa aturan
lain, deklarasi terakhir berlaku untuk properti itu. Contoh terbatas ini
menjaga asal, kepentingan, dan kekhususan selektor tetap sama. Pewarisan
adalah mekanisme berbeda, misalnya isi dapat mewarisi warna teks dari induk
jika tidak punya aturan warna sendiri. Jarak kotak umumnya diatur pada
elemen bersangkutan. W14 cukup memakai aturan sederhana yang eksplisit.

| Lapisan dari dalam ke luar | Makna |
|---|---|
| Content | Ruang untuk isi |
| Padding | Ruang antara isi dan batas |
| Border | Garis atau batas yang mengelilingi padding |
| Margin | Ruang di luar batas |

Dengan `box-sizing: content-box`, lebar isi 160 px, padding 12 px
masing-masing sisi, dan border 2 px masing-masing sisi memberi lebar
hingga tepi border 188 px. Margin kiri dan kanan 8 px menambah pemakaian
horizontal menjadi 204 px dalam contoh tanpa aturan lain. Dengan
`border-box` dan lebar 160 px, padding serta border masuk ke lebar
yang dilaporkan. Model ini membantu menghindari tebak ukuran dari gambar.

## Contoh terbimbing

Berikan dua catatan berpagar, dengan ruang di dalam dan di luar yang
mudah dibedakan. Bandingkan paragraf biasa yang tidak memiliki kelas.

```html
<head>
  <title>Contoh Catatan</title>
  <style>
    .catatan {
      padding: 12px;
      border: 2px solid #243449;
      margin: 8px;
    }
  </style>
</head>
<body>
  <p class="catatan">Bawa kartu peserta.</p>
  <p class="catatan">Mulai pukul sembilan.</p>
  <p>Rincian dapat berubah.</p>
</body>
```

Telusuri pasangan selektor dan atribut dari sumber. `.catatan` cocok
dengan dua paragraf pertama; menggantinya menjadi `catatan` mencari nama
tag, sehingga tidak cocok dengan paragraf tersebut. Bila teks terlalu
dekat ke garis, ubah ruang di dalam. Bila jarak antarbatas kurang,
pertimbangkan margin atau `gap` pada wadah flex sesuai kebutuhan.

## Latihan terbimbing (`prac-03`, tidak dinilai)

1. Tulis aturan kelas baru untuk dua pengingat. Gunakan padding 10 px,
   border 1 px solid, dan margin 6 px. Terangkan bagian yang terpengaruh.
2. Untuk kotak `content-box` berisi 100 px, hitung lebar hingga tepi border
   dari spesifikasi sebelumnya.
3. Tulis ulang satu pemakaian kelas yang salah, yaitu
   `class=".pengingat"`. Lacak apakah aturan `.pengingat` kini cocok.

## Cek pemahaman

Properti mana yang menambah jarak isi ke tepi? Mengapa CSS yang benar
secara sintaks bisa gagal mengubah paragraf tertentu?

## Pembahasan latihan (setelah mencoba)

1. Gunakan `.pengingat { padding: 10px; border: 1px solid; margin: 6px; }`
   dan `class="pengingat"` pada dua elemen. Jarak dalam berubah bersama.
2. 100 + 2 × 10 + 2 × 1 = 122 px hingga tepi border.
3. Nilai kelasnya `pengingat` tanpa titik. Titik hanya bagian selektor.
   Periksa pula apakah blok `style` berada di dokumen yang sedang diperiksa.

## Ringkasan

Cocokkan selektor dengan target. Pisahkan ruang di dalam batas, garis
batas, dan jarak di luar. Periksa properti pada aturan yang benar sebelum
menyimpulkan dari tampilan.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| selektor | selector | Pola yang mencocokkan elemen |
| deklarasi | declaration | Pasangan properti dan nilai |
| kelas | class | Nama yang dapat dipakai oleh beberapa elemen |
| model kotak | box model | Isi, padding, border dan margin |
