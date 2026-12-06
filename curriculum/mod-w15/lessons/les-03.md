---
lesson_id: mod-w15.les-03
practice_id: mod-w15.prac-03
content_version: '1.0'
duration_minutes: 40
competencies: [comp-w15-merge-01, comp-w15-conflict-01]
prerequisites: [mod-w15.les-01, mod-w15.les-02]
accessibility:
  diagrams:
  - id: w15-merge-cases
    alt: Jalur lurus mengizinkan perpindahan ujung tanpa commit baru. Jalur bercabang dapat menghasilkan commit dengan dua induk.
    long_description: Pada kasus lurus C1 mendahului C2. Pada kasus bercabang, C2 dan C3 memiliki leluhur bersama C1 dan berakhir di M.
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
---
# 3. Gabungkan perubahan dari dua jalur

## Tujuan dan manfaat

Tentukan branch penerima dan sumber. Pilih penjelasan yang tepat untuk
fast-forward dan penggabungan tiga arah. Periksa leluhur dan snapshot
sebelum berasumsi bahwa dua edit pasti berkonflik.

## Arah merge dan graf

Pada `git merge fitur`, fitur adalah sumber dan branch aktif adalah
penerima. Gunakan switch untuk mengaktifkan penerima dan pastikan
working tree serta staging bersih sebelum menjalankan merge.

```text
Jalur lurus:        C1 ---- C2
                    main    fitur
Sesudah merge:             main + fitur di C2

Jalur bercabang:          C2 ---- M
                         /       /
                       C1 ---- C3
M berinduk C2 (penerima lama) dan C3 (sumber).
```

Jika ujung penerima adalah leluhur ujung sumber, fast-forward
menggeser penunjuk penerima ke ujung sumber. Tidak terbentuk commit
baru. Jika sumber sudah merupakan leluhur penerima, tidak ada
perubahan yang perlu dibawa. Bila kedua jalur memiliki commit baru
sejak basis bersama, merge tiga arah membandingkan keadaan basis,
penerima, dan sumber. Jika tidak ada konflik, GS-A mencatat commit
gabung dengan dua induk.

## Contoh terbimbing

Simulasi tim pameran mulai dari basis C1 dengan dua berkas.
Jalur main mengubah `RUANG.txt` dan jalur tema mengubah
`JUDUL.txt`. Prediksi hasil gabungan ketika main aktif.

| Berkas | Basis C1 | Main C2 | Tema C3 | Pilihan gabung |
|---|---|---|---|---|
| RUANG.txt | Utara | Selatan | Utara | Selatan, hanya main berubah |
| JUDUL.txt | Pameran | Pameran | Pameran Karya | Pameran Karya, hanya tema berubah |

Kedua perubahan dipertahankan. Model membuat M dengan induk C2 dan
C3. Empat commit dapat dicapai dari M, tetapi hanya M yang baru
terbentuk dalam langkah merge itu. Ujung tema tetap C3.

| Hubungan isi berkas terhadap basis | Hasil model GS-A |
|---|---|
| Kedua sisi sama | Gunakan isi yang sama |
| Hanya satu sisi berbeda | Gunakan sisi yang berubah |
| Kedua sisi berbeda dari basis dan satu sama lain | Konflik pada berkas |

GS-A membandingkan isi pada tingkat berkas. Git asli dapat
mencocokkan perubahan pada tingkat baris, sehingga dua edit di
berkas yang sama tidak selalu menimbulkan konflik di Git asli.
Jangan memakai hasil model untuk menyimpulkan seluruh perilaku Git.

## Latihan terbimbing (`prac-03`, tidak dinilai)

1. Main P1 dan tema P2 dengan P1 sebagai induk P2. Main aktif.
   Prediksi ujung kedua branch dan jumlah commit baru setelah merge.
2. Main menambah catatan jam, tema menambah daftar alat di berkas lain.
   Jelaskan mengapa model dapat menggabungkannya.
3. Kedua sisi mengubah isi menjadi “Kamis” dari basis “Rabu”.
   Apakah model membuat konflik pada berkas itu?

## Cek pemahaman

Sebelum merge, informasi apa yang lebih berguna: nama branch, atau
hubungan commit ujung serta isi pada basis?

## Pembahasan latihan (setelah mencoba)

1. Kedua branch menunjuk P2. Tidak terbentuk commit baru.
2. Tiap berkas berubah di satu sisi saja. Model memilih perubahan tiap
   berkas dan membuat commit gabung bila graf benar-benar bercabang.
3. Kedua sisi sama, sehingga tidak konflik pada berkas itu meskipun
   keduanya berubah dari basis.

## Ringkasan

Tentukan arah penerima dan sumber. Gunakan graf untuk membedakan
fast-forward dari tiga arah dan gunakan basis bersama untuk mencari
penyebab konflik.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| penggabungan cabang (merge) | merge | Membawa riwayat sumber ke branch aktif |
| maju langsung | fast-forward | Menggeser ujung ke commit keturunannya tanpa commit baru |
| basis gabung | merge base | Leluhur bersama untuk membandingkan tiga keadaan |
| konflik | conflict | Perubahan yang model tidak mampu gabungkan otomatis |
