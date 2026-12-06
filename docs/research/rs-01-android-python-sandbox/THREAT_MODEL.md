# Threat model — Python pelajar dan sandbox Android

Kajian desain, 6 Desember 2026. Uji kontrol runtime **NOT RUN**. [Register sumber dan bukti](EVIDENCE_REGISTER.md)

## Aset dan batas kepercayaan

| Aset | Perlindungan |
|---|---|
| Room, nilai, attempt, XP | Kode pelajar tidak boleh membaca atau mengubah, langsung maupun melalui proses aplikasi. |
| Kata sandi, kunci, backup, snapshot dan file pengguna | Proses pelajar tidak mendapat akses langsung, URI grant, atau descriptor yang membuka data tersebut. |
| Draf dan hasil | Draf dipertahankan saat pekerjaan gagal. Hasil diikat ke attempt dan test yang tepat. |
| Oracle dan fixture tersembunyi | Expected output, kunci dan rubrik disimpan di penilai. Interpreter hanya menerima input test aktif. HF-A membatasi tampilan hasil. D-34 menerima risiko ekstraksi bahan penilai dari APK offline. |
| Ketersediaan aplikasi dan perangkat | Eksekusi berhenti dalam batas, tidak memicu ANR aplikasi utama dan tidak memakai jaringan. |

Input, kode dan output pelajar diasumsikan tak tepercaya. Runtime, compiler, dependensi native, Android/SELinux dan proses aplikasi menjadi basis yang dipercaya. Perangkat yang sudah di-root, kompromi kernel/vendor dan APK yang dimodifikasi berada di luar jaminan. Aplikasi tidak mengandalkan root, shell, atau izin istimewa. Alat observasi uji boleh mengamati dari luar, tanpa memberi mekanisme penghentian tambahan ke aplikasi yang diuji. [Sandbox AOSP](https://source.android.com/docs/security/app-sandbox) · [D-34/D-36](../../DECISIONS_LOG.md)

## Arus data yang diusulkan

1. Aplikasi memegang Room dan draf. Bind per pekerjaan ke service non-ekspor dengan identitas terisolasi dan instance unik. Proses terpisah dalam UID aplikasi biasa tidak memberi boundary izin.
2. Berikan kode dan input aktif, jenis operasi serta identitas pekerjaan dengan batas ukuran. Pustaka dan aset runtime berasal dari paket yang dipin. Jika bootstrap memerlukan akses baca-saja, berikan kapabilitas terbatas ke aset runtime tertentu. Kebutuhan ruang tulis privat belum teruji. Jangan memberikan direktori aplikasi, akses penyimpanan bersama, atau descriptor data akademik.
3. Kembalikan data hasil dengan skema dan ukuran terbatas. Tidak ada deserialisasi objek arbitrer, API generik untuk membuka file atau meneruskan Intent, broker jaringan, URI lookup, bridge Java generik, atau callback yang dapat meminta wewenang aplikasi utama.
4. Aplikasi memeriksa identitas pekerjaan, ukuran, urutan, dan tenggat sebelum memperbarui hasil. Tutup penerimaan hasil pada timeout dan konfirmasi terminasi instance. Hasil terlambat atau duplikat tidak boleh masuk ke attempt lain. [E08–E13](EVIDENCE_REGISTER.md#android-dan-kontrol-sumber-daya)

## Skenario dan bukti penolakan

| ID | Risiko | Kontrol dan bukti yang diperlukan |
|---|---|---|
| T-01 | Baca/tulis Room, backup, file internal atau data bersama. | UID terisolasi dan grant minimum. F-08 membuktikan penolakan baca/tulis/muat metadata sensitif, dengan canary sintetis dan pemeriksaan sebelum/sesudah. |
| T-02 | Egress langsung atau melalui kewenangan aplikasi. | F-09 berjalan di jaringan aktif dengan izin INTERNET pada aplikasi sesuai D-08. Cakup DNS, IPv4/IPv6, TCP, UDP dan HTTP sesuai fasilitas yang tersedia. Gunakan tujuan uji terkendali dengan log dan kontrol positif. Mode pesawat hanya membuktikan F-02. |
| T-03 | IPC atau WebView menjadi perantara berizin. | Allowlist metode, bentuk payload dan origin. Uji penolakan operasi di luar kontrak, permintaan descriptor/URI, serta jaringan tidak langsung. Service peer tidak bisa meminta aplikasi membuka file atau meneruskan request. |
| T-04 | Kode menggunakan modul sistem/native dan akses OS. | KA-01 mengatur pembelajaran. F-10 tetap menguji boundary OS dengan fixture keamanan terkontrol. Audit hook CPython bukan batas keamanan. |
| T-05 | Loop, panggilan native, deadlock atau service tidak responsif. | F-11 mengamati waktu eksekusi, keputusan timeout, kematian instance, CPU sesudahnya dan respons UI. Unbind/exception saja tidak cukup. |
| T-06 | Alokasi besar, banyak thread atau instance berulang. | Satu instance aktif dan tanpa retry tak terbatas. F-12 mengamati puncak heap/native/resident yang tersedia, proses yang berhenti, serta aplikasi dan draf yang bertahan. |
| T-07 | Banjir output, Binder penuh atau informasi test bocor lewat error. | Batas sebelum buffer/alokasi dan per pesan. F-13 mencakup byte UTF-8, stdout/stderr, traceback, hasil fungsi, logcat dan hasil UI. |
| T-08 | Hasil terlambat/duplikat atau state bocor antar test. | ID evaluasi/test/instance dan finalisasi idempoten. F-06 mengulang skor dan mengamati urutan deterministik, state segar serta penolakan hasil usang. |
| T-09 | Crash atau process death merusak draf/skor. | Autosave dan transaksi hasil terpisah. F-14 mematikan proses pada titik berbeda dan memeriksa draf, riwayat serta skor terbaik. |
| T-10 | Pembaruan interpreter, wheel atau WebView mengubah boundary atau semantik. | Pin dan audit dependensi serta lisensi. Jalankan ulang pengujian yang terdampak, cek native/library, ABI dan 16 KB serta akses setelah update. |
| T-11 | Pelajar menyimpulkan oracle melalui ekstraksi APK dan hasil berulang. | Pisahkan antarmuka dan data penilai, terapkan HF-A dan minimalkan log. Risiko residual distribusi offline tetap seperti D-34. |

## Risiko residual

- Kebijakan AOSP membimbing desain. Variasi OS/vendor dan beban memori tetap harus diuji pada perangkat target.
- Termination yang bergantung pada kerja sama kode pelajar tidak cukup. Bila tidak bisa dibuktikan pada aplikasi biasa, hentikan kandidat dan laporkan.
- WebAssembly membatasi guest sesuai kemampuan host yang diberikan. Worker atau filesystem virtual tidak membuktikan penolakan jaringan atau data.
- TB-A meningkatkan risiko state lintas test. LX-7 tetap berlaku. Perubahan mode tidak memberi dispensasi untuk isolasi, terminasi atau batas sumber daya.
- Bukti kelak memakai payload sintetis dan metadata minimum. Jangan mencatat input tersembunyi, oracle, kata sandi atau data pengguna.

[Rencana validasi](VALIDATION_PLAN.md) · [Sumber Android dan kontrol sumber daya](EVIDENCE_REGISTER.md#android-dan-kontrol-sumber-daya)
