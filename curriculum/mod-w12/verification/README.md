# Verifikasi penyusun W12 (dapat diulang dari checkout PR)

Paket ini memuat generator dan skrip yang menghasilkan bukti W12 (CB-3.4,
Issue #74), termasuk revisi review putaran 1 (W12-F01–F05, W12-R01–R04)
putaran 2 (W12-N01–N05), putaran 3 (W12-N06–N09, L-5), putaran 4 (W12-N10–N13), dan putaran 5 (W12-N14, N10-R). Validator repository (`docs/validation/`) tidak diubah.
Semua hasil adalah **CPython desktop** (izin I54:K-4), **bukan** runtime
Android: O-04 dan LB-2 tetap NOT VERIFIED.

## Kebutuhan

- `python3` (3.10 atau lebih baru) dengan PyYAML, dijalankan dari akar
  repository.
- Untuk pemeriksaan lintas versi: `python3.10`, `python3.11`,
  `python3.12`, `python3.13` di PATH, atau variabel
  `W12_PYTHONS="3.10=/jalur/python3,3.11=/jalur/python3.11,..."`
  (`W11_PYTHONS` juga dibaca). Interpreter dipakai hanya bila, menurut
  dirinya sendiri, implementasinya `cpython` dan `major.minor`-nya sama
  persis dengan versi yang diminta (W12-N01); yang ditolak dicetak beserta
  alasannya. Interpreter
  lintas versi tidak memerlukan PyYAML.
- `git` dengan commit `9e506c3`, `d451957`, `cb40e2a`, `6d9a2d9`, dan `23ef701` (HEAD yang direview) dan
  `7f85a57` (baseline main) untuk `before_after.py`,
  `runner_redgreen.py`, `xver_fields.py`, dan `matrix_preservation.py`; tanpa itu langkah
  tersebut **NOT RUN**.

## Status per versi (W12-R03)

Setiap skrip lintas versi mencetak status per versi dan satu baris mesin
`@@STATUS 3.10=… 3.11=… 3.12=… 3.13=…`, lalu keluar dengan:

| Exit | Arti |
|---|---|
| 0 | Keempat versi **PASS** |
| 1 | Ada **FAIL** di versi mana pun, atau pemeriksaan tanpa versi gagal (FAIL tidak tertutup oleh PASS versi lain), atau **kesalahan konfigurasi interpreter** (W12-H04: entri `W12_PYTHONS` rusak, versi di luar 3.10–3.13, versi ganda, interpreter yang bukan CPython atau `major.minor`-nya tidak sesuai, probe yang keluar ≠ 0 atau keluarannya tidak sah, termasuk komponen versi `bool` atau negatif (W12-N10; diperiksa eksplisit tanpa `assert`, sehingga sama di `python -O`, W12-N10-R), dan entri kosong di `W12_PYTHONS` yang tidak kosong (W12-N10); dicetak `KESALAHAN KONFIGURASI` dan `@@STATUS … lain=FAIL`). `W12_PYTHONS` yang kosong atau hanya spasi berarti tidak dikonfigurasi, atau hitungan status untuk versi yang tidak dijalankan |
| 2 | Tidak ada interpreter: **NOT RUN** |
| 3 | Versi yang tersedia PASS, tetapi ≥ 1 versi **NOT RUN** (cakupan tidak lengkap; **bukan** PASS) |

Baris mesin dikenali per **token** (W12-N10): hanya baris yang token
pertamanya tepat `@@STATUS` yang sah. Baris yang token pertamanya diawali
`@@STATUS` tetapi tidak tepat sama (mis. `@@STATUS_BROKEN`, `@@STATUS:`,
`@@status`) membuat langkah FAIL, juga pada langkah tanpa versi.

Versi yang interpreternya ada tetapi tidak menjalankan pemeriksaan apa pun
dihitung FAIL. `pyver.run()` mengembalikan jenis `TIMEOUT` untuk program
yang tidak berhenti (≈ `FAIL_TIMEOUT`), sehingga skrip tidak berhenti
karena exception.

## Satu perintah

```text
python3 -B curriculum/mod-w12/verification/run_all_w12.py            # verifikasi penyusun
python3 -B curriculum/mod-w12/verification/run_all_w12.py --gates    # + gate repository (hanya baca)
```

Ringkasan akhir mencetak status setiap langkah (`PASS`, `FAIL`, `NOT RUN`,
`NOT RUN SEBAGIAN`) beserta status per versi, hasil integritas git, lalu
`HASIL` dan `EXIT` (W12-N01):

| Exit runner | HASIL | Arti |
|---|---|---|
| 0 | PASS | Semua langkah PASS di keempat versi **dan** integritas git berhasil |
| 1 | FAIL | Ada langkah FAIL (diprioritaskan di atas NOT RUN), `@@STATUS` hilang/ganda/tidak lengkap/tidak sah/bertentangan dengan exit code, atau git gagal (perintah gagal, HEAD bukan SHA 40 heksadesimal, HEAD/status berubah) |
| 2 | TIDAK LENGKAP | Tidak ada FAIL, tetapi ada NOT RUN atau NOT RUN SEBAGIAN (bukan PASS) | `run_all.py --official` (bagian `--gates`)
mensyaratkan tree bersih dan commit diketahui, jadi jalankan `--gates` pada
checkout tanpa perubahan lokal.

## Langkah per langkah

| Perintah (dari akar repository) | Yang dibuktikan | Keluaran yang diharapkan |
|---|---|---|
| `python3 -B curriculum/mod-w12/verification/w12gen/gen_w12.py` | Mode `--check` (bawaan; dijalankan dengan `python3` yang dipanggil, satu versi). Membangkitkan ulang 34 berkas di salinan sementara, menjalankan semua asersi (kunci dan setiap pengecoh dari kode atau model miskonsepsi yang dijalankan, model abjad concept s05, prasyarat list tidak kosong s12, test, contoh negatif beserta test yang harus gagal, isolasi test regresi, contoh evaluasi E01–E16, test tidak dinilai), lalu membandingkan per byte | `ASERSI LULUS: 716`, `PERBANDINGAN DENGAN BERKAS DI REPOSITORY: 34/34 identik`, exit 0 |
| `python3 -B …/xver/xver_length.py` | Batas `int()` (4300 digit); model tanpa batas panjang gagal fixture bernilai lab act-03 c02 dan proyek c03/c08; alternatif benar tetap lulus; test panjang tidak dinilai act-03 | `@@STATUS` keempat versi PASS; 796 pemeriksaan |
| `python3 -B …/xver/xver_lessons.py` | Semua blok `python` pelajaran, klaim tabel, latihan, pembahasan; **tabel dan teks penelusuran** dicocokkan dengan pemeriksaan kondisi yang dijalankan (W12-F04); banyak bilangan `range` untuk `awal < akhir`, `awal == akhir`, `awal > akhir` (W12-F05); lima keadaan berhenti `while` dan `for` yang diakhiri `return` (N03) | PASS; 364 pemeriksaan |
| `python3 -B …/xver/xver_remedial_spec.py` | Remedial, contoh spec lab/proyek, contoh terlihat spec proyek = test terlihat rubric, versi rusak di spec = rubric, aturan kutip f-string | PASS; 104 pemeriksaan |
| `python3 -B …/xver/xver_graded.py` | Solusi acuan dan bentuk setara lulus semua test bernilai dan test tidak dinilai proyek; setiap contoh negatif gagal ≥ 1 test; program teori/concept identik antarversi | PASS; `negative_examples × versi yang gagal ≥1 test: 220/220` |
| `python3 -B …/xver/semantic.py` | QC-13: setiap `kuat` didukung model miskonsepsi yang dijalankan; setiap `lemah` lab/proyek didukung program alternatif yang lulus | PASS; 380 pemeriksaan |
| `python3 -B …/xver/misconceptions.py` | Audit mandiri: model miskonsepsi tambahan, fungsi yang tidak saling bergantung (N02), dan tipe nilai kembali gagal ≥ 1 test bernilai; bentuk benar yang setara lulus | PASS; 228 model |
| `python3 -B …/xver/before_after.py` | Setiap model yang ditutup revisi lulus semua fixture **lama** (`9e506c3`; `d451957` untuk N02, termasuk model auditor; `cb40e2a` untuk N06–N08; `6d9a2d9` untuk N11: strategi "hanya penelusuran balik" pada concept s06; `23ef701` untuk N14: redaksi kunci K4.q1) dan gagal fixture **baru**; acuan lulus fixture baru | PASS; 184 pemeriksaan |
| `python3 -B …/xver/xver_fields.py` | N12/N13 red-green: evaluator F2/F3 `6d9a2d9` (dari git) vs checkout di setiap versi; 31 kasus isian ekstrem (4300/4301 digit, nol panjang, awalan, kosong, tanda, non-digit, spasi tengah, kutip berpasangan/tidak/di tengah) = harapan tangan; evaluator lama `ValueError` dan K3 F3 penuh untuk kutip tidak berpasangan. N14: `int()` pada `nilai_valid` acuan diinstrumentasi (`8O`, `0085` → 0 kali; `101`, `999`, `085` → 1 kali) dan dipanggil ⇔ cek digit dan panjang lolos | `@@STATUS` keempat versi PASS; 172 pemeriksaan |
| `python3 -B …/xver/matrix_preservation.py` | Data W09, W10, W11 (18 konsep, 6 kesetaraan masing-masing; tidak kosong) identik dengan baseline main per YAML dan per byte; matriks Codex identik | `HASIL: PASS` |
| `python3 -B …/xver/test_runner.py` | N01/H04/N10/N10-R: 78 skenario: probe tidak sah ditolak sama di `python`, `python -O`, dan `-OO`; runner (sentinel `@@STATUS` sebagai token utuh, `@@STATUS_BROKEN`, `@@status`, semua PASS, FAIL tunggal, FAIL + NOT RUN, tanpa/sebagian interpreter, baseline hilang, status mesin rusak, git gagal) identitas interpreter (PyPy/versi salah/keluaran lama ditolak), dan konfigurasi tidak sah (H04) | `78 skenario, 0 gagal` |
| `python3 -B …/xver/runner_redgreen.py` | N01/H04/N10 red-green: runner dan `pyver` lama (`d451957`, `6d9a2d9`) vs baru pada masukan palsu yang sama: konfigurasi di luar daftar dan ganda, `@@STATUS_BROKEN` dengan exit 0, entri kosong `W12_PYTHONS`, patch `true` dan `-1`; N10-R: `pyver` `23ef701` di `python -O` menerima patch `true`/`-1` (mode normal = kontrol) | `14 skenario red-green, 0 gagal` |
| `python3 -B …/xver/qc_static.py` | N04/N09: QC-01, 03, 07 (termasuk poin per test dan klaim batas spec proyek, N09), 08, 09 (nama field §3a, `reachable_values` dihitung ulang), 10, 11 (VC-1, VC-2), 12 menurut definisi resmi | `78 pemeriksaan QC statis, 0 gagal` |
| `python3 -B …/xver/qc06_overlap.py` | QC-06: jendela 3 baris kode yang sama persis (GAGAL bila ada); baris tunggal = INFO | `sama: 0` |
| `python3 -B …/xver/refs_check.py` | W12-R04: semua referensi berkas/skrip dan `review.md §N` menunjuk sesuatu yang ada | `mati: 0` |

`--write` pada generator (`gen_w12.py --write`) hanya untuk penyusun:
perintah itu menulis ke `curriculum/mod-w12/`. Spec lab dibangkitkan dari
`checks.yaml` oleh `w12gen/labspec_w12.py`. Pelajaran, `spec.md` proyek,
remedial, `module.yaml`, dan `review.md` ditulis tangan, lalu diuji oleh
skrip `xver/`.

## Jenis bukti

| Jenis | Contoh |
|---|---|
| Hasil pengujian aktual | Keluaran perintah di atas dan gate repository |
| Review statis penyusun | Penilaian QC/CA/KA, bahasa, pedagogi, durasi rumus, pemilihan batas 3/7 digit, tinjauan INFO QC-06, kesetaraan varian |
| Klaim penyusun, belum diverifikasi | Runtime Android, durasi pada pelajar, anotasi `kuat`/`lemah` sebagai penilaian semantik (didukung model yang dijalankan, tetapi bukan review independen), kelengkapan daftar model miskonsepsi (audit mandiri tidak dapat membuktikan tidak ada model lain), CA-11 |

## Jaminan kebersihan

Skrip tidak menulis berkas repository: generator `--check` bekerja di
direktori sementara, program pelajar dijalankan di direktori sementara
dengan `-I -B`, bytecode dimatikan (`sys.dont_write_bytecode`,
`.gitignore`), dan `run_all_w12.py` membandingkan `git status` sebelum dan
sesudah.
