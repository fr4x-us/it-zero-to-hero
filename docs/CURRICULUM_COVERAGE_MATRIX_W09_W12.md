# IT ZERO → HERO — Matriks Cakupan Kompetensi W9–W12 (D-39, QC-13)

Status: kerangka dibuat INT-02 (Issue #54, 2026-12-06). **W9 diisi CB-3.1**
(Issue #56, 2026-12-06; anotasi penulis, belum review independen atau
penerimaan owner). W10–W12 belum diproduksi; dokumen ini **tidak**
mengklaim cakupan untuk modul itu.

Pemilik eksklusif: **Claude** (CB-3; keputusan owner I54:K-5). Dokumen ini
dipegang berurutan oleh subtugas CB-3.1–CB-3.4 (W9 → W12) dan tidak pernah diubah agen lain
(MULTI_AGENT_PROTOCOL §12). Matriks W1–W8 tetap di
[CURRICULUM_COVERAGE_MATRIX_W01_W08.md](CURRICULUM_COVERAGE_MATRIX_W01_W08.md).

## 1. Kontrak

- Dasar: D-39 HYBRID COMPETENCY COVERAGE, QC-13 a/b
  ([CURRICULUM_TEMPLATES_CB0.md](CURRICULUM_TEMPLATES_CB0.md) §3b), VA-1/VA-2,
  kontrak antarmodul [CURRICULUM_INTERMODULE_CONTRACT.md](CURRICULUM_INTERMODULE_CONTRACT.md) §13.
- **Bukti jalur** (matematis) dihitung validator dari data di bawah:
  (a) satu lokasi wajib yang menilai konsep pada semua varian yang dapat
  dipilih (concept vA+vB, teori vA+vB, lab vA+vB, atau proyek `*`), atau
  (b) bukti berkorelasi VA-2 dalam satu komponen (gabungan varian A dan B).
- **Bukti semantik** ("lokasi benar-benar menilai konsep") adalah **anotasi
  penulis**, ditandai eksplisit `semantic: kuat|lemah` (lokasi lain) dan
  `concept_semantic: kuat|lemah` (slot concept), dan dicatat terpisah dari
  bukti jalur. **Fail closed** (INT02-F03): bukti tanpa anotasi semantik
  eksplisit tidak dihitung dan membuat validasi FAIL; konsep yang hanya
  terbukti dengan bukti `lemah` berstatus OPEN, bukan PASS.
- Anotasi penulis **bukan** review semantik independen. Data cakupan tidak
  boleh memuat `independent_review` selain `NOT_RUN`; hasil review independen
  dicatat reviewer di PR dan penerimaan owner, bukan di blok data ini.
- Ditolak validator: slot tidak dikenal, baris konsep atau register ganda,
  rentang lokasi terbalik (`c05–c03`), lokasi tanpa poin atau tanpa kunci,
  anotasi elemen pada format yang dinilai otomatis (TF-1/TF-3/TF-4/TF-5,
  CE-S1/CE-S5), dan elemen yang tidak ada di butir.
- Konsep yang hanya disebut di stem, pengecoh pilihan tunggal, baris CE-S5
  yang benar, umpan balik, pelajaran, atau remedial **tidak** dihitung.
- Status modul dari validator: `NOT_PRODUCED`, `PARTIAL`, `FAIL`, `PASS`
  (kontrak §13). Hanya `PASS` yang boleh disebut lolos validator; itu tetap
  bukan review independen atau penerimaan owner.

## 2. Cara mengisi (agen pemilik)

1. Isi blok `DATA-CAKUPAN` untuk modul yang sedang diproduksi saja: satu baris
   per konsep wajib, urutan sama dengan `required_concepts` setiap slot
   concept, dan satu entri register kesetaraan per slot s01–s06.
2. Jalankan `python3 docs/validation/build_matrix_w09_w16.py --write --matrix W09_W12 --agent Claude`
   (hanya pemilik; skrip menolak matriks atau agen lain dan tidak pernah menulis
   matriks agen lain, walau ringkasannya basi), lalu
   `python3 docs/validation/build_matrix_w09_w16.py` (mode check membaca kedua
   matriks) dan `python3 docs/validation/check_w09_w16.py --require NN` (harus `PASS`).
   Opsi `--agent` adalah pengaman prosedural terhadap salah tulis, bukan
   pembatasan teknis (MA-R7); kepatuhan tetap diperiksa MA-B4 di PR.
3. Jangan mengisi data untuk modul yang belum diproduksi (validator menolak
   klaim palsu).

Skema satu baris konsep:

```yaml
- slot: s01                      # slot concept
  concept: "teks persis dari required_concepts"
  class: inti                    # inti | pendukung
  concept_variants: AB           # AB | A | B | '' (tidak dinilai langsung di slot concept)
  concept_semantic: kuat         # wajib bila concept_variants tidak kosong: kuat | lemah (anotasi penulis)
  concept_elements: {A: [b], B: [c]}   # wajib untuk CE-S2/CE-S3/CE-S4 (ID opsi/item/pasangan kiri); dilarang untuk CE-S1/CE-S5
  alternatives:                  # lokasi wajib lain; `semantic` WAJIB eksplisit
    - {component: theory, location: s05, variants: AB, semantic: kuat}
    - {component: lab, location: act-02.c03–c05, variants: AB, semantic: kuat}
    - {component: project, location: K1.c04, variants: '*', semantic: kuat}
    # teori TF-2: tambahkan elements: {A: [id opsi], B: [id opsi]}
  note: ""
```

Skema register kesetaraan per slot:

```yaml
- {slot: s01, competency_core: "...", vA: "perilaku bernilai vA", vB: "perilaku bernilai vB", comparison: "perbandingan tuntutan kognitif", status: PASS}
```

## 3. Data cakupan (diisi agen pemilik)

<!-- DATA-CAKUPAN:MULAI -->
```yaml
W09:
  concepts:
    # s01 CE-S3 (LO1) — urutan eksekusi program
    - slot: s01
      concept: "kode disimpan sebagai program sebelum dijalankan"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [A], B: [A]}
      alternatives:
        - {component: theory, location: s02, variants: AB, semantic: lemah, elements: {A: [b], B: [c]}}
      note: "Item A diurutkan pertama (sebelum baris dijalankan) di kedua varian; teori s02 hanya menyentuh berkas .py / program yang dijalankan ulang, maka lemah"
    - slot: s01
      concept: "interpreter menjalankan baris berurutan dari atas"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [B, C], B: [B, C]}
      alternatives:
        - {component: theory, location: s01, variants: AB, semantic: kuat}
        - {component: theory, location: s02, variants: AB, semantic: kuat, elements: {A: [c], B: [d]}}
        - {component: theory, location: s03, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: lemah}
      note: "s03: keluaran sebelum NameError menuntut eksekusi berurutan; lab act-03 menuntutnya hanya tidak langsung (awakutu)"
    - slot: s01
      concept: "program selesai setelah baris terakhir dijalankan"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [D], B: [D]}
      alternatives:
        - {component: theory, location: s03, variants: AB, semantic: lemah}
      note: "s03 menilai berhenti lebih awal karena error (kebalikan dari selesai normal), maka lemah"
    # s02 CE-S4 (LO2) — print, string literal, komentar
    - slot: s02
      concept: "komentar diabaikan interpreter"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L1], B: [L3]}
      alternatives:
        - {component: theory, location: s04, variants: AB, semantic: kuat}
      note: ""
    - slot: s02
      concept: "string literal dicetak apa adanya"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L2], B: [L4]}
      alternatives:
        - {component: theory, location: s06, variants: AB, semantic: kuat}
      note: ""
    - slot: s02
      concept: "ekspresi dihitung sebelum dicetak"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L3], B: [L2]}
      alternatives:
        - {component: theory, location: s06, variants: AB, semantic: kuat}
        - {component: theory, location: s05, variants: AB, semantic: kuat}
      note: ""
    - slot: s02
      concept: "beberapa argumen print dipisah satu spasi"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L4], B: [L1]}
      alternatives:
        - {component: theory, location: s05, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c01–c03, variants: AB, semantic: kuat}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: kuat}
      note: "Keluaran lab dan proyek berformat label + satu spasi + bilangan; dibandingkan persis (KA-02.3)"
    # s03 CE-S5 (LO3) — operator dan prioritas
    - slot: s03
      concept: "% menghasilkan sisa pembagian"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s08, variants: AB, semantic: kuat}
        - {component: theory, location: s10, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c01–c03, variants: AB, semantic: lemah}
      note: "W09-F02: baris salah kedua varian memuat % (3 + 14 % 8; 20 - 14 % 4); koreksi kunci menuntut nilai sisa (6; 2) dan menolak pengecoh / dan //. Lab act-01 lemah: sisa dapat dihitung tanpa % (a - (a // b) * b)"
    - slot: s03
      concept: "prioritas operator: ** lalu * / // %, lalu + -"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s09, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: lemah}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: lemah}
      note: "W09-F02: baris salah kedua varian adalah salah prioritas (% dikira setelah + / -); koreksi kunci menuntut % lebih dulu. Lab act-02 dan proyek dapat diselesaikan dengan variabel antara tanpa ekspresi berprioritas, maka lemah"
    # s04 CE-S1 (LO4) — pemberian nilai
    - slot: s04
      concept: "pemberian nilai menyimpan nilai ke variabel"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s11, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: lemah}
      note: "W09-F03: kunci kedua varian menyatakan hasil disimpan ke variabel (stok; n); pengecoh a (= sebagai perbandingan) ditolak"
    - slot: s04
      concept: "ruas kanan dihitung lebih dulu dengan nilai lama"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s12, variants: AB, semantic: kuat}
      note: "W09-F03: kunci kedua varian menyatakan ruas kanan dihitung dulu dengan nilai lama (40; 6); pengecoh d (ganti dulu, hitung kemudian) ditolak. Penelusuran s12 juga hanya benar bila ruas kanan memakai nilai lama"
    - slot: s04
      concept: "nilai lama diganti nilai baru"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s12, variants: AB, semantic: kuat}
      note: "W09-F03: kunci kedua varian menyatakan nilai baru menggantikan nilai lama (25 menggantikan 40; 18 menggantikan 6); pengecoh c (dua nilai tersimpan) ditolak. Menggantikan anotasi A-05 karena butir ditulis ulang (TPL-17 2.0)"
    # s05 CE-S2 (LO5) — input dan konversi
    - slot: s05
      concept: "input() menghasilkan teks"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [a], B: [b]}
      alternatives:
        - {component: theory, location: s14, variants: AB, semantic: kuat}
      note: ""
    - slot: s05
      concept: "int()/float() mengubah teks menjadi bilangan"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [c], B: [e]}
      alternatives:
        - {component: theory, location: s15, variants: AB, semantic: kuat, elements: {A: [a, c], B: [a, d]}}
        - {component: theory, location: s16, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: kuat}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: kuat}
      note: "Tanpa konversi, lab act-02 dan proyek gagal (penyambungan teks atau TypeError)"
    - slot: s05
      concept: "konversi gagal dengan ValueError bila teks bukan bilangan yang sah"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [d], B: [c]}
      alternatives:
        - {component: theory, location: s17, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c02–c03, variants: AB, semantic: lemah}
        - {component: project, location: K4.q1, variants: '*', semantic: kuat}
      note: "Lab act-03 c02–c03 dapat diselesaikan dari domain masukan tanpa memahami ValueError, maka lemah (audit ulang A-06)"
    # s06 CE-S2 (LO6) — jenis error
    - slot: s06
      concept: "SyntaxError = penulisan melanggar aturan bahasa"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [a], B: [b]}
      alternatives:
        - {component: theory, location: s20, variants: AB, semantic: kuat, elements: {A: [b, c, e], B: [a, d, e]}}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: lemah}
      note: "W09-F04: lab act-03 menilai keluaran program yang sudah diperbaiki, bukan identifikasi jenis error; lulus test tidak membuktikan pelajar mengenali SyntaxError, maka lemah. Bukti kuat: concept AB dan teori s20 AB (memilih program yang SyntaxError)"
    - slot: s06
      concept: "NameError = nama belum diberi nilai atau salah eja"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [c], B: [d]}
      alternatives:
        - {component: theory, location: s03, variants: AB, semantic: kuat}
        - {component: theory, location: s18, variants: A, semantic: kuat}
        - {component: theory, location: s19, variants: A, semantic: kuat}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: lemah}
      note: "W09-F04: lab act-03 lemah (keluaran benar tidak membuktikan identifikasi NameError). Bukti kuat: concept AB, teori s03 AB (keluaran sebelum NameError dari nama salah eja; opsi menyebut NameError secara eksplisit), s18 vA dan s19 vA (arti dan baris NameError)"
    - slot: s06
      concept: "ValueError = teks tidak dapat dikonversi"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [e], B: [a]}
      alternatives:
        - {component: theory, location: s17, variants: AB, semantic: kuat}
        - {component: theory, location: s18, variants: B, semantic: kuat}
        - {component: theory, location: s19, variants: B, semantic: kuat}
      note: ""
  equivalence:
    - {slot: s01, competency_core: "Mengurutkan tahap menyimpan, menjalankan baris berurutan, dan selesai", vA: "Program dua print (A lalu B); urutkan 4 kejadian dari tampilan acak C,A,D,B", vB: "Program pemberian nilai lalu print; urutkan 4 kejadian dari tampilan acak B,D,A,C", comparison: "Empat item dengan struktur identik (simpan → baris 1 → baris 2 → selesai); vB menambah satu langkah pemberian nilai yang tidak menambah tahap; kredit sama", status: PASS}
    - {slot: s02, competency_core: "Memasangkan baris kode dengan efeknya (komentar, string literal, ekspresi, print dua argumen)", vA: "4 baris kiri berurutan komentar/string/ekspresi/dua argumen; 5 efek termasuk pengecoh SyntaxError", vB: "4 jenis baris yang sama dalam urutan diacak; 5 efek termasuk pengecoh SyntaxError", comparison: "Jenis baris dan jumlah pengecoh sama; hanya bilangan dan urutan berbeda", status: PASS}
    - {slot: s03, competency_core: "Menemukan pernyataan aritmetika yang salah karena % dan prioritas, lalu memilih koreksi yang menghitung sisa dengan prioritas benar", vA: "Baris salah 3 + 14 % 8 = 1 (dikira (3 + 14) % 8); kunci 9 (14 % 8 = 6 dulu); pengecoh / (4.75), // (4), float (9.0); baris benar lain //, %, (..) %, /", vB: "Baris salah 20 - 14 % 4 = 2 (dikira (20 - 14) % 4); kunci 18 (14 % 4 = 2 dulu); pengecoh / (16.5), // (17), float (18.0); baris benar lain //, %, (..) %, /", comparison: "W09-F02 (TPL-17 2.0): kedua varian kini menilai KEDUA konsep wajib dalam satu baris salah dengan struktur identik (operator + vs -, satu baris kurung pembanding, tiga pengecoh dengan miskonsepsi yang sama); 5 baris, baris salah 3, 4 koreksi, P = 4, D2", status: PASS}
    - {slot: s04, competency_core: "Menjelaskan pemberian nilai yang memakai variabel itu sendiri: ruas kanan dihitung dengan nilai lama, hasil disimpan, nilai lama diganti", vA: "stok = 40; stok = stok - 15 → 25; kunci b menyatakan ketiga langkah", vB: "n = 6; n = n * 3 → 18; kunci c menyatakan ketiga langkah", comparison: "W09-F03 (TPL-17 2.0): kunci kedua varian memuat ketiga konsep wajib; tiga pengecoh identik (= sebagai perbandingan; dua nilai tersimpan; ganti dulu baru hitung); operasi - vs *, satu langkah; CE-S1, 3 poin", status: PASS}
    - {slot: s05, competency_core: "Memilih pernyataan benar tentang input() dan konversi tipe", vA: "Benar: input teks, int() mengonversi \"21\", int() gagal pada 2.5", vB: "Benar: input teks, float() mengonversi \"12.5\", float() gagal pada koma", comparison: "Tiga pernyataan benar dan dua pengecoh di kedua varian; pasangan int/float simetris", status: PASS}
    - {slot: s06, competency_core: "Mencocokkan jenis error dengan penyebab khas", vA: "Benar: Syntax (kurung/kutip), Name (belum diberi nilai/salah eja), Value (teks tak dapat diubah)", vB: "Benar: Value (int(\"tiga\")), Syntax (kurung), Name (salah eja)", comparison: "Tiga pasangan benar dan dua pasangan salah di kedua varian; vB memakai contoh kode konkret, vA deskripsi umum; tuntutan pemetaan sama", status: PASS}
W10: {concepts: [], equivalence: []}
W11: {concepts: [], equivalence: []}
W12: {concepts: [], equivalence: []}
```
<!-- DATA-CAKUPAN:SELESAI -->

## 4. Ringkasan (dihitung otomatis; jangan disunting tangan)

<!-- RINGKASAN-OTOMATIS:MULAI -->
| Modul | Tugas | Status validator | Konsep wajib (data) | PASS | OPEN | GAP | Kesetaraan PASS/OPEN | Klaim cakupan |
|---|---|---|---|---|---|---|---|---|
| W9 | CB-3.1 | PASS | 18 | 18 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
| W10 | CB-3.2 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
| W11 | CB-3.3 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
| W12 | CB-3.4 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
<!-- RINGKASAN-OTOMATIS:SELESAI -->
