# Perbandingan runtime Python offline

Sumber diperiksa 6 Desember 2026. Ukuran APK, startup, kompatibilitas perangkat dan biaya operasional belum diukur. [Register bukti](EVIDENCE_REGISTER.md)

## Kandidat

| Kandidat | Fakta primer | Penilaian |
|---|---|---|
| **Chaquopy 17.2.0 + Python 3.13** | SDK MIT. Seri 17.2 mendukung Python 3.10–3.15, AGP 7.3–9.5, minSdk 24, ABI arm64-v8a/x86_64. ABI 32-bit hanya untuk Python 3.11 ke bawah. Runtime dan wheel yang kompatibel dipaketkan saat build. Vendor merekomendasikan Python 3.13+ untuk perangkat 16 KB. | Kandidat pertama. Integrasi Java/Kotlin sesuai rentang AGP 9.3.1 dan minSdk 29. Kode sumber pemuatan aset menggunakan getFilesDir dan getCacheDir. Startup dengan UID terisolasi dan biaya instance TB-B harus dibuktikan. |
| **CPython tertanam, seri 3.13** | Android memakai libpython dan embedding API. PEP 738 mencakup aarch64 dan x86_64 Android. Lisensi PSF dan lisensi komponen bawaan berlaku. Kompatibilitas modul POSIX tidak sama dengan Linux desktop. | Pembanding jika packaging Chaquopy menghalangi isolasi. Kontrol atas konfigurasi interpreter dan packaging lebih besar. Biaya JNI, NDK, linker, pembaruan security dan regresi lebih tinggi. Isolated configuration CPython mengatur startup interpreter. Boundary OS tetap diperlukan. |
| **Pyodide, WASM di WebView/worker** | Dokumentasi stabil yang ditinjau berlabel 314.0.8. Lisensi Pyodide MPL-2.0 dan komponen bawaan memiliki lisensi masing-masing. Interupsi yang didokumentasikan memakai worker, SharedArrayBuffer dan konfigurasi keamanan origin. | Opsi bersyarat untuk engine internal dengan UI tetap Compose. Bundel JS/WASM/stdlib lokal. Uji kapabilitas host, origin, file, jaringan, worker, WebView dan mekanisme penghentian. Belum ada angka RAM renderer atau ukuran aset. |
| **WASM/WASI embedded** | Wasmtime mendokumentasikan batas import/host, fuel, epoch interruption serta ResourceLimiter. Pembatas guest tidak meliputi seluruh alokasi host. | Jalur riset lanjutan. Perlu engine yang kompatibel dengan ABI Android, distribusi Python WASI dan paritas I/O. Paket Pyodide untuk Emscripten/browser tidak siap dipakai sebagai artefak WASI. Fuel/epoch perlu bukti untuk host call yang terblokir. |
| **MicroPython** | Lisensi MIT. Upstream mendokumentasikan perbedaan dengan CPython. | Prioritas rendah. Penghematan ukuran APK Android masih hipotesis. String, float, exception, semantik dan hasil fungsi harus setara. Perubahan kontrak kurikulum memerlukan keputusan owner. |
| **Kerangka aplikasi berpusat Python atau eksekusi server** | CPython mendokumentasikan kerangka pembungkus Android. Eksekusi jarak jauh membutuhkan layanan/jaringan. | Jalur utama proyek tetap Kotlin/Compose native dan lab offline, sehingga opsi tersebut tidak diusulkan untuk produk inti. |

[Sumber runtime E01–E07](EVIDENCE_REGISTER.md#runtime-dan-pengemasan) · [Sumber WASM E15–E17](EVIDENCE_REGISTER.md#opsi-wasm-dan-alternatif)

## Packaging, lisensi dan biaya

- **ABI dan ukuran:** gunakan APK kontrol dan APK runtime untuk tiap ABI pada konfigurasi sama. Laporkan ukuran APK, delta interpreter/stdlib/native, ruang instalasi, dan varian universal bila dipertimbangkan. Ukuran unduh Play, APK terkompresi, ruang instalasi, dan konsumsi RAM adalah metrik berbeda. Ambang D-10 adalah ≤100 MB per ABI. Dokumentasi Chaquopy hanya memperkirakan tambahan beberapa MB per ABI sebelum paket native.
- **Halaman 16 KB:** cek ELF dan ZIP untuk setiap library di paket serta lakukan pengujian pada OS dengan 16 KB. Dukungan plugin tidak otomatis meliputi wheel native atau wrapper. Catat ABI, API, varian distribusi, dan versi WebView bila dipakai.
- **First-run offline:** dependensi dipaketkan saat build, versi dan hash dipin, manifest komponen serta notice tercatat. Uji instalasi baru dalam mode pesawat tanpa cache. Tidak ada pengambilan pip, paket JS atau CDN saat lab digunakan.
- **Lisensi dan biaya:** SDK Chaquopy sejak 12.0.1 bebas biaya lisensi SDK lama. CPython dan MicroPython berlisensi terbuka. Kewajiban distribusi tetap diaudit per komponen, termasuk file tercakup MPL yang dimodifikasi, notice, wheel dan dependensi native. Pisahkan biaya audit/pembaruan, CI, perangkat serta layanan pengujian dari lisensi. Belum ada biaya yang dikeluarkan atau harga yang diadopsi.

## Aturan pemilihan

Prioritaskan bukti startup di UID terisolasi, penolakan egress/data, dan kemampuan penghentian. Uji juga dampak startup per test TB-B terhadap LX-2. Setelah bukti awal, jalankan F-01–F-15 pada kedua target dan uji paritas dengan KA-01–KA-03/KA-08. Ukuran, lisensi dan cakupan tiap ABI harus terdokumentasi sebelum usulan pemilihan dikirim ke owner. Jika opsi native gagal pada boundary keamanan, lanjutkan hanya dengan persetujuan owner atas jalur riset tersendiri yang memenuhi batas yang sama. [Rencana O-04](../../PYTHON_OFFLINE_FEASIBILITY_PLAN.md) · [Rencana validasi](VALIDATION_PLAN.md)
