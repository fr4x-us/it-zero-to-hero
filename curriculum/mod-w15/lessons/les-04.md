---
lesson_id: mod-w15.les-04
practice_id: mod-w15.prac-04
content_version: '1.0'
duration_minutes: 35
competencies: [comp-w15-conflict-01, comp-w15-check-01]
prerequisites: [mod-w15.les-02, mod-w15.les-03]
accessibility:
  diagrams: []
  tables_with_core_data: true
  english_terms: Diperkenalkan dalam konteks dan glosarium
---
# 4. Selesaikan konflik dan periksa hasil tercatat

## Tujuan dan manfaat

Sunting berkas dengan konflik, lakukan staging terhadap resolusinya
dan rekam commit gabung. Ukur keberhasilan melalui snapshot dan graf.
Bedakan repositori lokal, remote, dan pull request secara konseptual.

## Membaca bagian yang bertabrakan

Misalkan basis `JADWAL.txt` adalah “Hari: Selasa”. Main mengubahnya
menjadi Rabu, sedangkan branch agenda mengubahnya menjadi Jumat.
Dengan main aktif, merge melaporkan konflik. Ujung main tetap pada
commit sebelum merge dan working tree menandai dua versi.

| Baris | Isi pada working tree |
|---|---|
| 1 | `<<<<<<< HEAD` |
| 2 | `Hari: Rabu` |
| 3 | `=======` |
| 4 | `Hari: Jumat` |
| 5 | `>>>>>>> agenda` |

Blok pertama berasal dari penerima aktif, blok kedua dari sumber
yang diminta. Tanda merupakan batas antarversi. Resolusi dapat memilih
satu sisi atau menuliskan gabungan baru sesuai kebutuhan. Untuk
skenario ini tim sepakat “Hari: Jumat; latihan Rabu”. Urutan tindakan
menjadi penting.

| Aksi | Keadaan yang perlu diamati |
|---|---|
| Sunting JADWAL.txt | Isi disepakati, semua penanda dibuang dari working tree |
| git add JADWAL.txt | Isi resolusi masuk staging dan ditandai siap pada model |
| git commit -m "Selesaikan jadwal" | Main maju ke satu commit dengan dua induk |
| Periksa log dan snapshot | Sumber terjangkau dari main, hasil tercatat benar |

Tanpa add, penulisan di working tree belum menyelesaikan konflik pada
model. Menyiapkan berkas yang masih berpenanda juga ditolak ketika
commit resolusi dicoba. Urutan latihan memeriksa resolusi yang masuk
snapshot, bukan sekadar draf yang terlihat bersih. Jika evaluator
gagal sebagai infrastruktur, itu `EVALUATION_ERROR`. Jawaban yang
tidak lengkap diuji terhadap pemeriksaan terkait.

## GitHub dan remote sebagai konsep offline

Git menyimpan riwayat. Remote adalah rujukan ke repositori lain.
Push mengirim perubahan ref dan objek ke remote sesuai izin. Pull
mengambil perubahan dari remote lalu mengintegrasikannya sesuai
konfigurasi. Pull request (PR) adalah usulan pada layanan kolaborasi
seperti GitHub untuk meninjau perubahan. Membuka PR belum
menggabungkan branch. Semua konsep remote pada W15 disimulasikan
dengan cerita dan graf. Model latihan tidak menjangkau jaringan dan
tidak menerima perintah push/pull.

## Latihan terbimbing (`prac-04`, tidak dinilai)

1. Draf resolusi sudah bersih tetapi staging belum diperbarui.
   Sebutkan tindakan yang masih diperlukan dan prediksi dua induknya.
2. Sebuah PR fiktif sudah siap review. Apakah cabang target dalam
   cerita pasti sudah bergerak? Jelaskan.
3. Hapus penanda dan pertahankan versi yang keliru. Bukti apa yang
   menangkapnya meski tidak ada penanda yang tersisa?

## Cek pemahaman

Mengapa memeriksa ketiadaan penanda saja tidak cukup untuk memastikan
bahwa keadaan yang direkam sesuai kesepakatan?

## Pembahasan latihan (setelah mencoba)

1. Lakukan add lalu commit resolusi. Induknya ujung penerima sebelum
   merge dan ujung sumber yang sedang digabung.
2. Tidak. PR adalah usulan dan ruang review. Penggabungan merupakan
   tindakan terpisah.
3. Baca isi berkas pada commit ujung dan bandingkan dengan teks yang
   ditetapkan. Periksa graf agar perubahan branch sumber juga terjangkau.

## Ringkasan

Edit, add, commit, lalu periksa graf dan snapshot akhir. Sumber
pemeriksaan adalah keadaan simulasi yang dapat direproduksi. Layar
Android, jaringan, dan integrasi simulator pada perangkat belum diuji.

## Glosarium

| Istilah | Inggris | Arti |
|---|---|---|
| penanda konflik | conflict marker | Batas yang membedakan dua versi bertentangan |
| remote | remote | Rujukan pada repositori lain |
| kirim perubahan | push | Mengirim perubahan dan referensi ke remote |
| tarik dan integrasikan | pull | Mengambil perubahan dari remote lalu mengintegrasikan |
| usulan perubahan | pull request | Permintaan peninjauan sebelum penggabungan |
