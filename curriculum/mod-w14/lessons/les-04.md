---
lesson_id: mod-w14.les-04
practice_id: mod-w14.prac-04
content_version: '1.0'
duration_minutes: 35
competencies: [comp-w14-layout-01, comp-w14-verify-01]
prerequisites: [mod-w14.les-03]
accessibility:
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
  diagrams: []
---
# 4. Tata letak flex dan bukti penilaian

## Tujuan dan manfaat

Pilih wadah yang mengelompokkan kartu, lalu buat jarak dan pembungkusan
agar isi mudah diikuti. Bedakan deklarasi, perubahan pada sumber HTML,
dan tampilan yang dihasilkan perangkat. Terjemahkan kebutuhan menjadi
pemeriksaan yang bisa diulang.

## Wadah dan item langsung

Pada struktur `section → div.daftar → article`, titik panah berarti anak
langsung. Jika `.daftar` memiliki `display: flex`, artikel yang langsung
berada di dalamnya merupakan item flex. Paragraf di dalam artikel tetap
bagian isi artikel. Bila setiap artikel dibungkus lagi oleh `div`,
pembungkuslah yang menjadi item langsung.

| Pilihan | Akibat yang dimaksud |
|---|---|
| `display: flex` pada wadah | Aktifkan konteks flex untuk anak langsung |
| `flex-direction: row` | Susun menurut sumbu utama baris |
| `flex-wrap: wrap` | Izinkan item turun ke baris baru bila tidak muat |
| `gap: 12px` | Beri jarak antaritem atau antarlajur flex |

Lebar item dan ruang tersedia memengaruhi kapan pembungkusan terjadi.
`wrap` memberi izin, dan jumlah baris masih bergantung pada ukuran.
Pertahankan urutan sumber agar navigasi pembaca tetap masuk akal; pada
W14 hindari pengurutan visual yang berbeda dari urutan pembacaan.

## Contoh terbimbing

Buat dua kartu pameran. Aktifkan flex pada satu wadah. Gunakan `gap` agar
jarak tidak perlu ditulis pada tiap artikel. Blok berikut adalah potongan
demonstrasi; dokumen lengkap meletakkan `style` di `head`.

```html
<style>
  .pita { display: flex; flex-wrap: wrap; gap: 12px; }
  .panel { padding: 8px; border: 1px solid; }
</style>
<div class="pita">
  <article class="panel"><h2>Arsip Surat</h2><p>Tiga koleksi.</p></article>
  <article class="panel"><h2>Arsip Foto</h2><p>Dua koleksi.</p></article>
</div>
```

Telusuri 1) wadah yang cocok dengan `.pita`, 2) kedua anak langsung,
3) deklarasi flex, wrap, dan gap, kemudian 4) ruang dalam milik `.panel`.
Jika `display: flex` dipindah ke `.panel`, isi tiap panel dapat berubah
tanpa menata dua artikel sebagai daftar item flex.

## HV-A: apa yang dinilai

Pemeriksa struktur mengurai dokumen, menelusuri elemen dan keturunan,
membaca atribut dan deklarasi pada selektor yang diminta. Ini membuat
hasil penilaian berulang tanpa perlu bergantung pada layar. Contoh
pemeriksaan adalah “tepat satu `h1`”, “lang terisi”, “tiga tautan
di dalam nav”, atau “selektor .pita memiliki display: flex”. Format
indentasi atau susunan deklarasi boleh berubah bila properti tetap cocok.

Pratinjau offline berguna untuk menemukan teks sulit dipahami atau
tata letak janggal; pratinjau **tidak dinilai**. Jumlah piksel, tata letak
terhitung, kualitas teks alternatif, dan perilaku WebView tidak dapat
disimpulkan hanya dari pemeriksaan deklarasi. Dokumen latihan bersifat
statis, memakai sumber lokal/tersemat, tanpa JavaScript, URL jaringan
atau pengiriman formulir. Jika evaluasi gagal karena infrastruktur,
hasilnya `EVALUATION_ERROR` dan submission yang sama dapat dinilai ulang.

## Latihan terbimbing (`prac-04`, tidak dinilai)

1. Ganti nama wadah menjadi `etalase` dan perbarui CSS. Nyatakan apa yang
   gagal bila hanya salah satu nama yang berubah.
2. Bayangkan satu artikel berada di luar wadah. Tulis kondisi struktur
   yang menangkapnya walaupun jumlah artikel dokumen tetap dua.
3. Bedakan bukti untuk “gap dideklarasikan sebesar 12 px” dan “teks
   mudah dibaca pada layar yang sempit”.

## Cek pemahaman

Apakah `display: flex` pada artikel memperbaiki susunan dua artikel
bersaudara? Apakah pratinjau yang tampak rapi membuktikan syarat atribut
dan hubungan induk-anak sudah dipenuhi?

## Pembahasan latihan (setelah mencoba)

1. Gunakan `class="etalase"` dan selektor `.etalase`. Jika salah satunya
   tertinggal, pasangan kelas dan selektor putus.
2. Periksa keturunan `article` di dalam wadah, bukan sekadar total
   artikel. Untuk soal yang meminta anak langsung, telusuri satu
   tingkat, bukan semua keturunan.
3. Baca deklarasi pada selektor untuk syarat pertama. Untuk syarat
   kedua, lakukan pemeriksaan pengalaman membaca secara terpisah.
   Pratinjau bersifat opsional dan tidak menambah nilai.

## Ringkasan

Letakkan flex di wadah, beri jarak antaritem dengan gap, dan uji hal yang
dapat ditelusuri pada sumber. Pisahkan pemeriksaan terukur dari catatan
pratinjau atau pembacaan manusia.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| wadah flex | flex container | Elemen yang memberi konteks flex kepada anak langsung |
| item flex | flex item | Anak langsung yang ikut ditata oleh wadah flex |
| pembungkusan | wrapping | Pemindahan item ke jalur baru bila ruang terbatas |
| keturunan | descendant | Elemen di bawah suatu elemen pada kedalaman berapa pun |
