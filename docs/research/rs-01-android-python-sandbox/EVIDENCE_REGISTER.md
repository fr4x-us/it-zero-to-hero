# Register bukti RS-01

Diakses 6 Desember 2026 (UTC). Baseline proyek `1da98590fe96abf4f966eadba61dd365bc2449b8`. Sumber eksternal adalah dokumentasi/kode upstream. Kecuali disebut sebagai hasil GitHub, bukti di bawah hanya hasil pembacaan, tanpa build, prototipe, benchmark, atau eksekusi Android.

## Baseline dan otorisasi

| Bukti | Sumber dan observasi |
|---|---|
| R01 — Reservasi dan konflik | [Issue #70](https://github.com/fr4x-us/it-zero-to-hero/issues/70), terbuka dan diterbitkan akun owner. Instruksi owner mengaktifkan RS-01. [#68](https://github.com/fr4x-us/it-zero-to-hero/issues/68) dan [PR #69](https://github.com/fr4x-us/it-zero-to-hero/pull/69) berada di jalur Claude. Preflight meninjau Issue terbuka, PR terbuka, antrean main dan prefiks lingkup. |
| R02 — Dependensi | [PR #53](https://github.com/fr4x-us/it-zero-to-hero/pull/53) merged `eb86a062dcea8d99da2227cc65b3bae674c5aa67`, [PR #55](https://github.com/fr4x-us/it-zero-to-hero/pull/55) merged `7f01f2a977db0d0e721e86047de24fd130ea6149`, [PR #65](https://github.com/fr4x-us/it-zero-to-hero/pull/65) merged ke basis RS-01 dan [#64](https://github.com/fr4x-us/it-zero-to-hero/issues/64) closed. Penerimaan tiga dependensi dinyatakan owner. MA-G01–MA-G10 PASS diwarisi dari [HANDOFF_STATE](../../HANDOFF_STATE.md), dengan batas bukti historis di dokumen itu. |
| R03 — Kontrak | [Blueprint](../../BLUEPRINT_LOCKED.md), [D-08/D-10/D-11, D-24/D-35/D-36/D-38](../../DECISIONS_LOG.md), [KA-01–KA-03 dan KA-08](../../CURRICULUM_INTERMODULE_CONTRACT.md), [Rencana O-04](../../PYTHON_OFFLINE_FEASIBILITY_PLAN.md) dan [LB-1–LB-5](../../QUALITY_GATES.md). Bukti desktop dari pekerjaan sebelumnya tidak dihitung sebagai bukti runtime. |

## Runtime dan pengemasan

| ID | Sumber primer dan versi yang dibaca | Klaim yang didukung dan batas |
|---|---|---|
| E01 | [Matriks Chaquopy 17.2](https://chaquo.com/chaquopy/doc/current/versions.html), [plugin Android](https://chaquo.com/chaquopy/doc/current/android.html), [changelog](https://chaquo.com/chaquopy/doc/current/changelog.html) | Rentang AGP/Python/API/ABI, packaging dan tambahan beberapa MB per ABI. Tidak mengukur paket ini. |
| E02 | [Lisensi Chaquopy pada 17.2.0](https://github.com/chaquo/chaquopy/blob/17.2.0/LICENSE.txt) dan [halaman lisensi](https://chaquo.com/chaquopy/license/) | SDK MIT dan status lisensi sejak 12.0.1. Lisensi library paket harus diperiksa terpisah. |
| E03 | [AndroidPlatform.java, tag 17.2.0](https://github.com/chaquo/chaquopy/blob/17.2.0/product/runtime/src/main/java/com/chaquo/python/android/AndroidPlatform.java#L96-L120) dan [FAQ 17.2](https://chaquo.com/chaquopy/doc/current/faq.html#interrupt-a-python-call) | Jalur aset/ekstraksi memakai getFilesDir dan cleanup dapat memakai getCacheDir. Ini temuan pembacaan kode. Kegagalan startup di UID terisolasi adalah hipotesis. FAQ memberi teknik interupsi kooperatif/Python tanpa membuktikan native worker berhenti dalam semua keadaan. |
| E04 | [CPython 3.13 Android](https://docs.python.org/3.13/using/android.html), [PEP 738](https://peps.python.org/pep-0738/) dan [README Android tag v3.13.16](https://github.com/python/cpython/blob/v3.13.16/Android/README.md) | Mode embed dan target ABI. Dokumen tidak menguji startup atau integrasi proyek di UID terisolasi. |
| E05 | [Lisensi CPython 3.13](https://docs.python.org/3.13/license.html) dan [PyConfig 3.13](https://docs.python.org/3.13/c-api/init_config.html#isolated-configuration) | Lisensi dan konfigurasi inisialisasi interpreter. Mode isolated CPython tidak menciptakan UID atau sandbox OS. |
| E06 | [Panduan Android 16 KB](https://developer.android.com/guide/practices/page-sizes) dan [catatan Chaquopy 17.0.0](https://chaquo.com/chaquopy/chaquopy-version-17-0-0/) | Dukungan halaman 16 KB harus divalidasi untuk native deps. Versi Python 3.13+ direkomendasikan Chaquopy untuk kompatibilitasnya. |
| E07 | [CPython 3.13, sys.addaudithook](https://docs.python.org/3.13/library/sys.html#sys.addaudithook) dan [Android platform Python](https://docs.python.org/3.13/library/intro.html#mobile-platforms) | Batas audit hook dan API POSIX mobile. Studi ini tidak membuktikan kontrol Android atau melarang paket yang belum diaudit. |

## Android dan kontrol sumber daya

| ID | Sumber primer | Klaim yang didukung dan batas |
|---|---|---|
| E08 | [Android Application Sandbox](https://source.android.com/docs/security/app-sandbox) dan [atribut isolatedProcess](https://developer.android.com/guide/topics/manifest/service-element#isolated) | Android memisahkan akses lewat UID/SELinux. Service terisolasi tidak mempunyai izin sendiri. Wewenang yang diberikan melalui IPC tetap harus diaudit. |
| E09 | [Android Context, bindIsolatedService](https://developer.android.com/reference/android/content/Context#bindIsolatedService(android.content.Intent,%20int,%20java.lang.String,%20java.util.concurrent.Executor,%20android.content.ServiceConnection)) | API 29 mendukung instance terisolasi bernama. Dokumen tersebut tidak membuktikan lifecycle TB-B atau pembersihan tepat waktu pada perangkat. |
| E10 | [Process.killProcess](https://developer.android.com/reference/android/os/Process#killProcess(int)), [Bound services](https://developer.android.com/develop/background-work/services/bound-services), [SystemClock](https://developer.android.com/reference/android/os/SystemClock) | Sinyal dibatasi kernel. Lifecycle binding dan jam monotonic menyediakan bagian desain. Kemampuan kill lintas UID dan bukti proses berakhir tepat waktu tetap terbuka. |
| E11 | [AOSP SELinux isolated_app_all.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/isolated_app_all.te) | Pembatasan akses domain isolated, termasuk kategori socket. Branch AOSP main menunjukkan kebijakan upstream, bukan snapshot tiap API/vendor. Verifikasi egress dengan izin INTERNET aplikasi dan koneksi aktif tetap wajib. |
| E12 | [Android TransactionTooLargeException](https://developer.android.com/reference/android/os/TransactionTooLargeException) | Buffer Binder saat ini 1 MB dibagi transaksi yang berjalan. Ini bukan anggaran aman untuk satu request dan dapat berubah menurut implementasi. |
| E13 | [Linux getrlimit](https://man7.org/linux/man-pages/man2/getrlimit.2.html), [Android Debug.MemoryInfo](https://developer.android.com/reference/android/os/Debug.MemoryInfo), [Android lmkd](https://source.android.com/docs/core/perf/lmkd) | Memisahkan limit CPU dan ruang alamat, pengukuran memori dan tekanan sistem. Sumber tidak menjamin penegakan 128 MB untuk service biasa. |
| E14 | [Android WebViewAssetLoader](https://developer.android.com/reference/androidx/webkit/WebViewAssetLoader), [WebSettings](https://developer.android.com/reference/android/webkit/WebSettings), [risiko native bridges](https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges) | Platform menyediakan aset lokal dan opsi kontrol akses. Pemetaan aset, WebView policy, bridge dan renderer perlu diverifikasi sebagai boundary utuh. |

## Opsi WASM dan alternatif

| ID | Sumber primer | Klaim yang didukung dan batas |
|---|---|---|
| E15 | [Pyodide stable 314.0.8, worker](https://pyodide.org/en/stable/usage/webworker.html), [interupsi](https://pyodide.org/en/stable/usage/keyboard-interrupts.html), [lisensi tag 314.0.8](https://github.com/pyodide/pyodide/blob/314.0.8/LICENSE) | Worker, interupsi dengan SharedArrayBuffer, dan MPL-2.0. Tidak ada bukti dukungan WebView target atau batas RAM/CPU end-to-end. |
| E16 | [Wasmtime, security](https://docs.wasmtime.dev/security.html), [fuel/epoch](https://docs.wasmtime.dev/examples-interrupting-wasm.html), [ResourceLimiter](https://docs.wasmtime.dev/api/wasmtime/trait.ResourceLimiter.html) | Pemisahan guest/host dan mekanisme penghentian. Pembatas resource guest tidak menjamin memori host. Ketersediaan Android dan Python WASI yang kompatibel belum disimpulkan. |
| E17 | [MicroPython, perbedaan dari CPython](https://docs.micropython.org/en/latest/genrst/) dan [lisensi](https://docs.micropython.org/en/latest/license.html) | Lisensi MIT dan perbedaan semantik terdokumentasi. Klaim footprint Android dan ketercakupan kurikulum belum diuji. |

## Bukti yang harus dihasilkan setelah izin

| Klaim | Status RS-01 | Bukti yang kurang |
|---|---|---|
| Pilihan runtime, ABI, ukuran APK dan lisensi distribusi | NOT VERIFIED | F-01/F-03/F-15 dan keputusan owner. |
| Startup di UID terisolasi, file dan penolakan egress | NOT VERIFIED | F-07–F-10 dengan bukti dari artefak dan platform target. |
| Deadline, CPU, RAM, output dan pemulihan | NOT VERIFIED | F-11–F-14, hasil lifecycle dan verifikasi batas pada perangkat. |
| Offline, paritas akademik dan determinisme | NOT VERIFIED | F-02/F-04–F-06 dan KA-01–KA-03/KA-08. |
| Eksekusi F-01–F-15 dan pengukuran LX-2 | NOT RUN | UW-10/izin eksperimen, perangkat dan hasil pengukuran sesuai EV. |

[Rencana pengambilan data](VALIDATION_PLAN.md)
