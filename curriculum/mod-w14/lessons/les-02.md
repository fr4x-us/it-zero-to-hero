---
lesson_id: mod-w14.les-02
practice_id: mod-w14.prac-02
content_version: '1.0'
duration_minutes: 40
competencies: [comp-w14-content-01, comp-w14-data-01]
prerequisites: [mod-w14.les-01]
accessibility:
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
  diagrams: []
---
# 2. Gambar, tabel, dan masukan berlabel

## Tujuan dan manfaat

Tulis alternatif teks, susun tabel yang menjelaskan hubungan kepala dengan
data, dan tautkan label dengan kontrol. Ketiga praktik ini membantu orang
yang membaca dengan teknologi bantu, jaringan terbatas, atau tanpa gambar.

## Alternatif gambar bergantung pada tujuan

Atribut `src` menunjukkan sumber; `alt` memberi alternatif teks. Pertama
tanya apa yang hilang bila gambar tidak terlihat. Pada penanda informasi
taman, “Dua bangku di bawah pohon” menyampaikan isi yang berguna bila
gambar menggambarkan fasilitas. “gambar.png” hanya nama berkas. Jika pesan
yang sama tersedia tepat di samping gambar dan gambar hanya hiasan,
`alt=""` dapat sesuai. Lab meminta gambar informatif, sehingga atributnya
harus berisi teks yang bermakna. Model penilaian memeriksa atribut tidak
kosong. Kualitas deskripsi memerlukan pertimbangan manusia.

Untuk latihan bersama aset, `src="taman.png"` menunjuk berkas yang
harus tersedia di lokasi yang relatif terhadap dokumen. Pada tugas satu
dokumen offline, gunakan aset tersemat yang diberikan. Jika tidak ada
pratinjau, tetap periksa sumber dan alternatif teks.

## Data tabular dan asosiasi label

Gunakan `table` untuk data yang bermakna menurut baris dan kolom, bukan
untuk menata posisi kartu. `caption` menamai tabel, `tr` membungkus satu
baris, `th` menandai kepala, dan `td` berisi data. Pada header kolom sederhana
pakai `scope="col"`. `thead` dan `tbody` membedakan kelompok kepala dan isi.
Untuk tabel latihan, setiap baris perlu jumlah sel yang sesuai dengan
kepala kolomnya.

Pada formulir, `label for="nama"` menunjuk `input id="nama"`. Nilai harus
identik dan ID unik. `name` menamai data bila formulir dikirim, sedangkan
`placeholder` hanya petunjuk singkat. W14 memakai formulir statis.
Latihan tidak mengumpulkan data nyata, tidak memiliki server, dan
tidak menilai pengiriman.

## Contoh terbimbing

Susun ringkasan jadwal kebun dan satu kontrol pilihan untuk simulasi.
Tentukan dulu dua kolom, lalu beri satu label yang tetap tampak ketika
kolom input diisi.

```html
<table>
  <caption>Jadwal Kebun</caption>
  <thead>
    <tr><th scope="col">Hari</th><th scope="col">Kegiatan</th></tr>
  </thead>
  <tbody>
    <tr><td>Rabu</td><td>Menyiram</td></tr>
  </tbody>
</table>
<form>
  <label for="pilihan">Kegiatan pilihan</label>
  <input id="pilihan" name="pilihan" type="text">
  <button type="button">Coba secara lokal</button>
</form>
```

Saat menelusuri sel “Menyiram”, gunakan kepala “Kegiatan” dan nilai “Rabu”
pada baris yang sama. Saat menelusuri label, cocokkan `for` dengan `id`,
bukan `name`. Tombol bertipe `button` di sini tidak mengirim formulir dan
tidak diberi tindakan JavaScript.

## Latihan terbimbing (`prac-02`, tidak dinilai)

1. Tulis alternatif bagi gambar peta yang menunjukkan pintu di sisi barat.
   Bandingkan dengan gambar bingkai dekoratif.
2. Tambah satu baris jadwal. Jelaskan arti tiap `td` menurut posisi.
3. Pindahkan penamaan input dari `id="pilihan"` ke `id="kegiatan"`.
   Perbaiki pasangan atribut agar label masih terhubung.

## Cek pemahaman

Apakah `alt="foto"` memberi informasi yang hilang? Bila `for` sama dengan
`name` tetapi berbeda dengan `id`, apakah label menarget kontrol itu?

## Pembahasan latihan (setelah mencoba)

1. Alternatif “Pintu masuk berada di sisi barat” cocok bila arah itu
   informasi utama. Bingkai yang tidak menambah informasi memakai alt kosong.
2. Tambahkan misalnya Kamis dan Mengecek bibit dalam satu `tr`.
   Jika data ditempatkan langsung di bawah `table`, hubungan baris tidak jelas.
3. Ganti `for` menjadi `kegiatan`. `name` boleh tetap `pilihan`; petunjuk
   `placeholder` boleh ditambahkan tanpa menghilangkan label.

## Ringkasan

Jelaskan fungsi gambar melalui konteks. Bentuk tabel dari kepala dan sel
yang berada di barisnya. Pasangkan `for` dan `id` untuk setiap input.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| teks alternatif | alternative text | Pengganti informasi gambar |
| kepala kolom | column header | Nama yang menjelaskan sel di bawahnya |
| kontrol formulir | form control | Elemen untuk memasukkan nilai atau memicu tindakan |
| label | label | Nama eksplisit untuk sebuah kontrol |
