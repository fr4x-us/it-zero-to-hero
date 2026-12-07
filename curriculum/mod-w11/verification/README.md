# Verifikasi penyusun W11 (dapat diulang dari checkout PR)

Paket ini memuat generator dan skrip yang menghasilkan bukti tambahan W11
(review W11-F03). Validator repository (`docs/validation/`) tidak diubah.
Semua hasil adalah **CPython desktop** (izin I54:K-4), **bukan** runtime
Android: O-04 dan LB-2 tetap NOT VERIFIED.

## Kebutuhan

- `python3` (3.10 atau lebih baru) dengan PyYAML, dijalankan dari akar
  repository.
- Untuk pemeriksaan lintas versi: `python3.10`, `python3.11`,
  `python3.12`, `python3.13` di PATH, atau variabel
  `W11_PYTHONS="3.10=/jalur/python3,3.11=/jalur/python3.11,..."`.
  Interpreter lintas versi tidak memerlukan PyYAML. Versi yang tidak
  ditemukan dilaporkan **NOT RUN** (bukan PASS); tanpa satu interpreter
  pun skrip keluar dengan kode 2.
- `git`, untuk bukti "sebelum" terhadap commit dasar revisi `ab9ef42`
  (tanpa git, bagian itu NOT RUN).

## Satu perintah

```text
python3 -B curriculum/mod-w11/verification/run_all_w11.py            # verifikasi penyusun
python3 -B curriculum/mod-w11/verification/run_all_w11.py --gates    # + gate repository (hanya baca)
```

Ringkasan akhir mencetak `PASS`, `FAIL`, atau `NOT RUN` per langkah, dan
`HASIL: PASS` bila semuanya lulus. `run_all.py --official` (bagian
`--gates`) mensyaratkan tree bersih dan commit diketahui, jadi jalankan
`--gates` pada checkout tanpa perubahan lokal.

## Langkah per langkah

| Perintah (dari akar repository) | Yang dibuktikan | Keluaran yang diharapkan |
|---|---|---|
| `python3 -B curriculum/mod-w11/verification/w11gen/gen_w11.py` | Mode `--check` (bawaan). Membangkitkan ulang 34 berkas (teori, concept, `checks.yaml`, `spec.md` lab, `rubric.yaml`) di salinan sementara, menjalankan semua asersi (kunci, pengecoh, test, contoh negatif, contoh evaluasi E01–E15, test panjang tidak dinilai), lalu membandingkan per byte dengan repository | `ASERSI LULUS: 1721`, `PERBANDINGAN DENGAN BERKAS DI REPOSITORY: 34/34 identik`, exit 0 |
| `python3 -B …/xver/f05_length.py` | W11-F05: batas `int()` (4300 digit), test panjang tidak dinilai lab act-03 dan proyek, model tanpa `len` (identik dengan solusi acuan 1.0 di `ab9ef42`; gagal fixture bernilai act-03 c01 dan proyek c05), alternatif benar tetap diterima, program 1.0 s19/s06 dari git | `TOTAL 640 pemeriksaan, 0 gagal` (4 versi) |
| `python3 -B …/xver/f02_semantic.py` | W11-F02: program alternatif tanpa konstruksi konsep lulus fixture yang diturunkan ke `lemah`; model miskonsepsi berbeda dari kunci untuk setiap `kuat` teori yang dipertahankan | `TOTAL 192 pemeriksaan, 0 gagal` |
| `python3 -B …/xver/xver_lessons.py` | Semua blok `python` pelajaran, klaim tabel, latihan, pembahasan, kesetaraan logika, batas panjang | `TOTAL 616 pemeriksaan, 0 gagal` |
| `python3 -B …/xver/xver_remedial_spec.py` | Remedial, contoh spec lab/proyek, F2/F3, program bernilai teori/concept, aturan kutip f-string per versi | `TOTAL gagal 0` |
| `python3 -B …/xver/xver_graded.py` | Solusi acuan = `expected_stdout`; setiap contoh negatif gagal ≥ 1 test bernilai | `negative_examples × versi yang gagal ≥1 test: 144/144`, `TOTAL gagal: 0` |
| `python3 -B …/xver/qc06_overlap.py` | QC-06: span kode materi tidak dinilai yang sama persis dengan butir bernilai; hanya pola wajib yang diterima | `sama persis …: 10; di luar daftar diterima: 0`, exit 0 |

`--write` pada generator (`gen_w11.py --write`) hanya untuk penyusun:
perintah itu menulis ke `curriculum/mod-w11/`. Spec lab dibangkitkan dari
`checks.yaml` oleh `w11gen/labspec_w11.py`. Pelajaran, `spec.md` proyek,
remedial, `module.yaml`, dan `review.md` ditulis tangan, lalu diuji oleh
skrip `xver/`.

## Jenis bukti

| Jenis | Contoh |
|---|---|
| Hasil pengujian aktual | Keluaran perintah di atas dan gate repository |
| Review statis penyusun | Penilaian QC/CA/KA, bahasa, pedagogi, durasi rumus, pemilihan batas 3/7 digit |
| Klaim penyusun, belum diverifikasi | Runtime Android, durasi pada pelajar, daftar pola tumpang-tindih yang diterima di `qc06_overlap.py`, CA-11 |

## Jaminan kebersihan

Skrip tidak menulis berkas repository: generator `--check` bekerja di
direktori sementara, program pelajar dijalankan di direktori sementara
dengan `-I -B`, bytecode dimatikan (`sys.dont_write_bytecode`,
`.gitignore`), dan `run_all_w11.py` membandingkan `git status` sebelum dan
sesudah.
