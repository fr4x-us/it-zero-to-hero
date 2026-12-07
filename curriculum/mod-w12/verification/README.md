# Verifikasi penyusun W12 (dapat diulang dari checkout PR)

Paket ini memuat generator dan skrip yang menghasilkan bukti W12 (CB-3.4,
Issue #74). Validator repository (`docs/validation/`) tidak diubah. Semua
hasil adalah **CPython desktop** (izin I54:K-4), **bukan** runtime Android:
O-04 dan LB-2 tetap NOT VERIFIED.

## Kebutuhan

- `python3` (3.10 atau lebih baru) dengan PyYAML, dijalankan dari akar
  repository.
- Untuk pemeriksaan lintas versi: `python3.10`, `python3.11`,
  `python3.12`, `python3.13` di PATH, atau variabel
  `W12_PYTHONS="3.10=/jalur/python3,3.11=/jalur/python3.11,..."`
  (`W11_PYTHONS` juga dibaca). Interpreter lintas versi tidak memerlukan
  PyYAML. Versi yang tidak ditemukan dilaporkan **NOT RUN** (bukan PASS);
  tanpa satu interpreter pun skrip keluar dengan kode 2.

## Satu perintah

```text
python3 -B curriculum/mod-w12/verification/run_all_w12.py            # verifikasi penyusun
python3 -B curriculum/mod-w12/verification/run_all_w12.py --gates    # + gate repository (hanya baca)
```

Ringkasan akhir mencetak `PASS`, `FAIL`, atau `NOT RUN` per langkah, dan
`HASIL: PASS` bila semuanya lulus. `run_all.py --official` (bagian
`--gates`) mensyaratkan tree bersih dan commit diketahui, jadi jalankan
`--gates` pada checkout tanpa perubahan lokal.

## Langkah per langkah

| Perintah (dari akar repository) | Yang dibuktikan | Keluaran yang diharapkan |
|---|---|---|
| `python3 -B curriculum/mod-w12/verification/w12gen/gen_w12.py` | Mode `--check` (bawaan). Membangkitkan ulang 34 berkas (blueprint, teori, concept, `checks.yaml` dan `spec.md` lab, `rubric.yaml`) di salinan sementara, menjalankan semua asersi (kunci dan setiap pengecoh dari kode atau model miskonsepsi yang dijalankan, test, contoh negatif, contoh evaluasi E01–E16, test panjang tidak dinilai), lalu membandingkan per byte dengan repository | `ASERSI LULUS: 539`, `PERBANDINGAN DENGAN BERKAS DI REPOSITORY: 34/34 identik`, exit 0 |
| `python3 -B …/xver/xver_length.py` | Batas `int()` (4300 digit); model "tanpa pemeriksaan panjang" gagal fixture bernilai lab act-03 c02 (kedua varian) dan proyek c02/c06 tetapi lulus test lain; empat alternatif benar per unit tetap lulus; test panjang tidak dinilai act-03; `nilai_valid` pada teks sangat panjang, kosong, bertanda, berspasi | `TOTAL 716 pemeriksaan, 0 gagal` (4 versi) |
| `python3 -B …/xver/xver_lessons.py` | Semua blok `python` pelajaran (keluaran tertulis; `SENGAJA-SALAH`: jenis + baris, atau batas waktu), klaim tabel, latihan, pembahasan | `TOTAL 304 pemeriksaan, 0 gagal` |
| `python3 -B …/xver/xver_remedial_spec.py` | Blok dan jawaban remedial, contoh spec lab/proyek (versi rusak di spec identik dengan `rubric.yaml`), aturan kutip f-string per versi | `TOTAL gagal 0` (22 kasus per versi) |
| `python3 -B …/xver/xver_graded.py` | Solusi acuan lulus semua test (I/O: stdout; fungsi: nilai kembali dan tipe, KA-03.2); bentuk setara proyek lulus; setiap contoh negatif gagal ≥ 1 test; program teori/concept identik antarversi; TF-3 ∈ `accepted_answers`; F2/F3 | `negative_examples × versi yang gagal ≥1 test: 152/152`, `TOTAL gagal: 0` |
| `python3 -B …/xver/semantic.py` | QC-13: setiap lokasi `kuat` didukung model miskonsepsi yang dijalankan dan berbeda dari kunci; setiap lokasi lab/proyek `lemah` didukung program alternatif tanpa konstruksi konsep yang tetap lulus | `TOTAL 316 pemeriksaan, 0 gagal` |
| `python3 -B …/xver/qc06_overlap.py` | QC-06: jendela 3 baris kode yang sama persis antara materi tidak dinilai dan butir bernilai (GAGAL bila ada); baris tunggal yang sama dilaporkan sebagai INFO | `sama: 0; di luar daftar diterima: 0`, exit 0 |

`--write` pada generator (`gen_w12.py --write`) hanya untuk penyusun:
perintah itu menulis ke `curriculum/mod-w12/`. Spec lab dibangkitkan dari
`checks.yaml` oleh `w12gen/labspec_w12.py`. Pelajaran, `spec.md` proyek,
remedial, `module.yaml`, dan `review.md` ditulis tangan, lalu diuji oleh
skrip `xver/`.

## Jenis bukti

| Jenis | Contoh |
|---|---|
| Hasil pengujian aktual | Keluaran perintah di atas dan gate repository |
| Review statis penyusun | Penilaian QC/CA/KA, bahasa, pedagogi, durasi rumus, pemilihan batas 3/7 digit, tinjauan INFO QC-06 |
| Klaim penyusun, belum diverifikasi | Runtime Android, durasi pada pelajar, anotasi `kuat`/`lemah` sebagai penilaian semantik (didukung model, tetapi bukan review independen), CA-11 |

## Jaminan kebersihan

Skrip tidak menulis berkas repository: generator `--check` bekerja di
direktori sementara, program pelajar dijalankan di direktori sementara
dengan `-I -B`, bytecode dimatikan (`sys.dont_write_bytecode`,
`.gitignore`), dan `run_all_w12.py` membandingkan `git status` sebelum dan
sesudah.
