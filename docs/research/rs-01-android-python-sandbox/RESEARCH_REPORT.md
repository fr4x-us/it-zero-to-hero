# RS-01 — Kelayakan runtime Python offline di Android

Kajian dokumentasi, 6 Desember 2026. Reservasi [#70](https://github.com/fr4x-us/it-zero-to-hero/issues/70). Basis `main` `1da98590fe96abf4f966eadba61dd365bc2449b8`. O-04 **OPEN / NOT VERIFIED**. LB-2 dan runtime Android **NOT VERIFIED**. Uji Android **NOT RUN**.

## Kesimpulan teknis

**Rekomendasi:** pertahankan Chaquopy 17.2.0 dengan Python 3.13 sebagai kandidat pertama untuk membuktikan kelayakan, dengan CPython tertanam sebagai pembanding yang sudah direncanakan. Dua bukti harus tersedia sebelum menginvestasikan waktu pada integrasi penilai penuh: interpreter dapat mulai dengan UID terisolasi serta akses seminimal mungkin, dan proses yang menjalankan kode dapat dihentikan serta terbukti berhenti pada tenggat. Jika salah satu gagal, hentikan kandidat itu sampai ada jalur yang tetap memenuhi isolasi dan timeout. [Perbandingan runtime](RUNTIME_COMPARISON.md) · [Rencana validasi](VALIDATION_PLAN.md)

- **Fakta baru dari kode sumber:** Chaquopy `AndroidPlatform` pada tag 17.2.0 memakai `Context.getFilesDir()` untuk jalur ekstraksi dan pembacaan aset. Itu menjadikan startup standar di `isolatedProcess` risiko konkret. Hasil di perangkat masih terbuka. Akses ke direktori data utama tidak boleh diberikan untuk memudahkan bootstrap. [E03](EVIDENCE_REGISTER.md#runtime-dan-pengemasan)
- **Fakta platform:** `bindIsolatedService` tersedia sejak API 29 dan dapat membuat instance terpisah berdasarkan nama yang diberikan. Hal itu mendukung rancangan TB-B. Dokumentasi sinyal proses dan service lifecycle tetap menyisakan pertanyaan tentang siapa yang berwenang menghentikan UID terisolasi dan kapan proses sungguh berakhir. Sukses mengikat service, putus koneksi, dan berhentinya konsumsi CPU adalah observasi yang berbeda. [E08–E11](EVIDENCE_REGISTER.md#android-dan-kontrol-sumber-daya)
- **Asumsi yang harus diuji:** bundling interpreter, stdlib dan fixture offline dengan ABI yang dipilih cukup untuk W9–W12. Versi aktual, kebutuhan ruang, hasil I/O, tipe nilai kembali fungsi, perilaku di perangkat, dan keberadaan wheel native yang sesuai baru dapat dipastikan pada artefak yang dibangun dan diuji. [KA-01–KA-03](../../CURRICULUM_INTERMODULE_CONTRACT.md#1-matriks-ka-01ka-10)

## Batas kebijakan yang diterapkan

D-08 mengizinkan `INTERNET` untuk fitur opsional aplikasi dan melarang jaringan bagi lab Python. D-10 menyetujui rencana kelayakan F-01–F-15 dan ambangnya, dengan izin eksekusi terpisah. D-11 menunda implementasi. D-24, D-35, D-36 dan D-38 mengikat bentuk penilaian, isolasi per test, umpan balik tes tersembunyi, dan asal keputusan batas agregat. I54:K-4 membolehkan bukti desktop untuk fixture. Roadmap memisahkan UW-10/UW-12 untuk kelayakan dari UW-02 untuk implementasi. [Keputusan owner](../../DECISIONS_LOG.md) · [Rencana O-04](../../PYTHON_OFFLINE_FEASIBILITY_PLAN.md#9-keputusan-owner-d-10-dan-d-08-2026-11-23) · [Roadmap](../../PLANNING_ROADMAP.md#7-gerbang-otorisasi-owner-jalur-g--setelah-planning-clear)

### Arsitektur kandidat

| Komponen | Tanggung jawab yang diusulkan |
|---|---|
| Aplikasi Kotlin/Compose | Editor, autosave, penyimpanan Room, pemilihan fixture, penilaian, dan penyajian umpan balik. Kode pelajar berjalan di luar proses ini. |
| Pengawas di proses aplikasi | Mulai satu instance terisolasi per test, kendalikan tenggat monotonic dan batas transfer, korelasikan hasil ke pekerjaan aktif, dan konfirmasi terminasi sebelum test berikutnya. Korelasikan pekerjaan lewat identitas sesi/percobaan, bukan PID saja. |
| Layanan terisolasi | Interpreter dan dependensi offline, satu pekerjaan pada satu waktu, tanpa akses ke database, backup, jaringan, atau API yang mewakili wewenang aplikasi utama. Aset runtime yang tetap dan data pekerjaan yang terbatas adalah satu-satunya masukan yang diperlukan. |
| Penilai | Membandingkan hasil terhadap oracle fixture di proses aplikasi. Jalur input/output dan pemanggilan fungsi mengikuti KA-02/03. Tetapkan hasil hanya untuk pekerjaan aktif, catat mode/versi, dan terapkan HF-A untuk test tersembunyi. |

### Pengakhiran dan batas sumber daya

1. **Pisahkan tenggat eksekusi dari tenggat evaluasi.** Timer monotonic eksternal melindungi batas `t_ms` setiap test dan `Σ tᵢ ≤ 3.000 ms` kode pelajar per latihan. Startup, Binder dan perbandingan masuk pengukuran LX-2, dengan batas yang belum ditetapkan. Test TB-B berjalan berurutan. Abaikan hasil terlambat secara atomik dan jangan menjalankan test baru bila penghentian instance lama belum terkonfirmasi.
2. **Uji pengakhiran sebagai kemampuan keamanan.** Penghentian kooperatif atau pembatalan coroutine dapat membantu kasus normal. Keduanya tidak membuktikan loop Python, kode native, atau thread yang macet berhenti. Pelepasan binding dan penghentian oleh service sendiri adalah kandidat dengan keterbatasan. Pembuktian harus menguji hang, kegagalan IPC dan hilangnya konsumsi CPU. Aplikasi biasa tidak boleh mengasumsikan izin untuk mengirim sinyal lintas UID atau memakai kendali proses berprivilege.
3. **CPU dan RAM diukur terpisah.** Waktu proses membantu diagnosis konsumsi CPU. Tenggat wall-clock monotonic tetap diperlukan untuk tidur, deadlock dan panggilan yang menunggu. Target RAM 128 MB berlaku per proses Python. Gunakan PSS/RSS dan puncak yang dapat diobservasi pada uji perangkat, catat sampling, metrik dan baseline. Batas alokasi interpreter hanya mencakup sebagian memori. `RLIMIT_AS` adalah batas ruang alamat dan `RLIMIT_CPU` mengukur waktu CPU. Ketersediaan dan kecocokannya pada UID terisolasi Android belum terbukti. LMK perangkat juga tidak memberi jaminan batas per proses.
4. **Batasi keluaran sebelum pertumbuhan buffer dan pengiriman.** Hitung UTF-8 dalam aliran, potong penyimpanan pada ambang proyek 64 KB per eksekusi, dan terapkan `FAIL_OUTPUT_LIMIT` sesuai LX-1. Simpan stdout dan stderr secara terpisah untuk menjaga KA-02.4, sambil membatasi keduanya di transport. Uji satuan byte ambang secara eksplisit sebelum menetapkan endpoint pengujian. Gunakan batas per pesan dan keseluruhan agar stdout, stderr, traceback, dan hasil fungsi tak dapat memenuhi buffer Binder atau log. Batas salinan agregat LX-2(b) hanya mengurangi salinan tampilan/riwayat.
5. **Bedakan hasil akademik dan kegagalan sistem.** Timeout kode pelajar mengikuti `FAIL_TIMEOUT`. Gagal startup, kematian service sebelum pekerjaan siap, atau kegagalan terminasi diklasifikasi lewat aturan infrastruktur proyek. Pada EVALUATION_ERROR, batalkan seluruh evaluasi aktivitas tanpa skor parsial. Evaluasi ulang submission yang sama dari awal sesuai IE-2. Jangan buat attempt baru atau menimpa skor terbaik. Draf tersimpan sebelum eksekusi dan riwayat menyimpan mode, versi konten serta runtime. HF-A hanya mengizinkan kode hasil dan deskripsi penyusun untuk test tersembunyi.

[Rujukan batas platform E10–E14](EVIDENCE_REGISTER.md#android-dan-kontrol-sumber-daya) · [D-24/D-35 dan LX-1–LX-9](../../CU6_LAB_SCORING_DECISION_SHEET.md#142-waktu-dan-proses) · [Threat model](THREAT_MODEL.md)

## Keputusan ketika bukti gagal

| Hasil calon uji | Tindakan yang diusulkan |
|---|---|
| Chaquopy gagal bootstrap karena tata letak aset/UID, atau dependensi native tidak cocok | Evaluasi CPython tertanam dengan packaging yang membatasi aset yang diberikan. Jangan memberikan akses data aplikasi kepada UID pelajar. |
| Kedua runtime native gagal isolasi jaringan/data atau terminasi | Hentikan kelayakan Python bernilai dan laporkan temuan ke owner. Kajian WASM dapat menjadi opsi terpisah bila batas host/import, kompatibilitas dan penghentian tetap dapat dibuktikan. |
| TB-B terisolasi aman tetapi terlalu mahal pada startup atau agregat | Coba pengurangan aset dan biaya startup yang masih mempertahankan instance baru. TB-A hanya melalui LX-7, kaji semua aktivitas terdampak serta perbedaan hasil, dan catat persetujuan owner. TB-A tidak mengatasi kegagalan boundary keamanan. |
| Ukuran atau lisensi kandidat gagal | Tinjau paket yang tidak dibutuhkan, ABI dan komponen native, kemudian ulangi bukti kelayakan pada paket baru. Perubahan ambang atau cakupan perangkat memerlukan keputusan owner. |
| Data uji anggaran atau perangkat belum tersedia | Tandai bukti terkait `NOT RUN`. Jangan menetapkan angka LX-2 atau keputusan runtime dari dokumentasi pustaka. |

## Peta dokumen

- [Perbandingan runtime](RUNTIME_COMPARISON.md) memuat kriteria pemilihan, lisensi, kompatibilitas, dan biaya.
- [Threat model](THREAT_MODEL.md) memuat aset, boundary, skenario risiko dan bukti penolakan.
- [Rencana validasi](VALIDATION_PLAN.md) memetakan F-01–F-15, LB-1–LB-5, TB-B dan LX-2.
- [Register bukti](EVIDENCE_REGISTER.md) memisahkan sumber, inferensi, dan hasil uji yang masih kosong.
