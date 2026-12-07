# IT ZERO → HERO — Matriks Cakupan Kompetensi W9–W12 (D-39, QC-13)

Status: kerangka dibuat INT-02 (Issue #54, 2026-12-06). **W9 diisi CB-3.1**
(Issue #56; diterima owner, PR #59 merge `438a1db`). **W10 diisi CB-3.2**
(Issue #66 ditutup; PR #67 merge `7191d58`). **W11 diisi CB-3.3**
(Issue #68 ditutup; PR #69 merge `6e934f9`; koreksi FIX-01 PR #73 merge
`7f85a57`). **W12 diisi CB-3.4** (Issue #74, 2026-12-07; direvisi atas review
independen putaran 1 (W12-F01–F05, R01–R04), putaran 2 (W12-N01–N05),
putaran 3 (W12-N06–N09, L-5: fixture proyek tambahan, tanpa perubahan data konsep), dan
putaran 4 (W12-N10–N13: concept s06 dan anotasi semantiknya diperbarui);
anotasi penulis, belum penerimaan owner). Data W09, W10, dan W11 tidak
diubah oleh CB-3.4.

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
W10:
  concepts:
    # s01 CE-S4 (LO1) — tipe dari bentuk penulisan
    - slot: s01
      concept: "bilangan tanpa titik desimal bertipe int"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L3], B: [L4]}
      alternatives:
        - {component: theory, location: s02, variants: AB, semantic: lemah}
      note: "vA 42, vB -7 (tanda minus tetap int). Teori s02 menilai tipe hasil operasi (pengecoh int), bukan literal, maka lemah"
    - slot: s01
      concept: "bilangan dengan titik desimal bertipe float"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L4], B: [L3]}
      alternatives:
        - {component: theory, location: s01, variants: B, semantic: kuat}
        - {component: theory, location: s02, variants: AB, semantic: kuat}
      note: "Teori s01 vB (25.0 bertipe float); s02 AB (hasil / dan int×float bertipe float)"
    - slot: s01
      concept: "nilai di antara tanda kutip bertipe str"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L1], B: [L1]}
      alternatives:
        - {component: theory, location: s01, variants: A, semantic: kuat}
        - {component: theory, location: s03, variants: B, semantic: kuat, elements: {B: [b, c, d]}}
      note: "vA \"42\", vB \"True\": keduanya teks yang menyerupai tipe lain"
    - slot: s01
      concept: "True dan False bertipe bool"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L2], B: [L2]}
      alternatives:
        - {component: theory, location: s03, variants: A, semantic: kuat, elements: {A: [a, c, e]}}
      note: "Teori s03 vA memilih nilai bertipe bool (True, False, hasil in) dan menolak \"True\" dan 1"
    # s02 CE-S3 (LO2) — periksa sebelum konversi
    - slot: s02
      concept: "input() menghasilkan teks"
      class: inti
      concept_variants: AB
      concept_semantic: lemah
      concept_elements: {A: [A], B: [A]}
      alternatives:
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: kuat}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: kuat}
      note: "Item A selalu pertama; urutan tidak menuntut pengetahuan tipe, maka lemah. Lab act-02 dan proyek: tanpa int()/float() pada bagian teks, jumlah menjadi penggabungan teks atau TypeError; subset W10 tidak memberi jalan lain"
    - slot: s02
      concept: "strip() membuang spasi di awal dan akhir sebelum teks diperiksa"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [B], B: [B]}
      alternatives:
        - {component: theory, location: s09, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c02, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c04, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c01–c03, variants: AB, semantic: kuat}
      note: "Item C menyatakan isdigit pada teks yang sudah di-strip; menempatkan B sebelum C menuntut tahu bahwa spasi membuat isdigit False. Lab act-02 c02/c04: kode angka berspasi harus menghasilkan True; spasi tepi berbeda-beda sehingga hanya strip() yang dapat membuangnya di subset W10. Teori s09: len setelah strip"
    - slot: s02
      concept: "isdigit() memeriksa bentuk digit dan panjang diperiksa manual sebelum int()"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [C, D], B: [C, D]}
      alternatives:
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: lemah}
        - {component: project, location: K1.c04, variants: '*', semantic: lemah}
      note: "C memeriksa bentuk digit dan banyak digit dari teks sesudah B dalam kedua varian. Pasangan C sebelum D ikut dinilai, sehingga urutan pemeriksaan manual sebelum konversi menjadi bukti kuat untuk AB. Lab act-02 dan proyek K1.c04 tetap lemah untuk urutan tersebut: isdigit hanya menampilkan hasil pada teks yang tidak dikonversi; fixture lab menyediakan token bilangan di dalam domain. isdigit sendiri tidak menjamin konversi untuk teks digit ASCII yang sangat panjang (FIX-01)"
    # s03 CE-S5 (LO3) — indeks dan slicing
    - slot: s03
      concept: "indeks teks dimulai dari 0"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s07, variants: AB, semantic: kuat}
        - {component: theory, location: s08, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c01–c03, variants: AB, semantic: kuat}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: kuat}
      note: "Baris salah kedua varian memakai model 1-based + batas ikut; koreksi kunci menuntut kedua konsep; pengecoh memisahkan tiap miskonsepsi. Lab act-01 (huruf pertama) dan proyek (inisial, bulan di indeks 5–6) gagal dengan indeks 1-based"
    - slot: s03
      concept: "slicing [a:b] berhenti sebelum indeks b"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s08, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c01–c03, variants: AB, semantic: lemah}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: lemah}
      note: "Lab act-01 [:3] dan proyek [5:7] dapat diganti penggabungan indeks tunggal, maka lemah. Teori s08: pengecoh 'batas akhir ikut' dan '1-based' ditolak"
    # s04 CE-S1 (LO4) — f-string
    - slot: s04
      concept: "ekspresi di dalam kurung kurawal f-string dihitung lalu nilainya ditampilkan"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s12, variants: AB, semantic: kuat}
        - {component: theory, location: s13, variants: AB, semantic: lemah}
      note: "Kunci kedua varian menyatakan ekspresi dihitung (25.0; 3.5); pengecoh 'dicetak apa adanya' ditolak. Teori s12: opsi tanpa awalan f atau tanpa kurung ditolak. s13 hanya urutan baris, maka lemah"
    - slot: s04
      concept: "penentu :.Nf menampilkan tepat N angka di belakang titik"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s11, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: kuat}
        - {component: project, location: K1.c05, variants: '*', semantic: kuat}
      note: "Lab act-02: 100.00 dan pembulatan ke atas (mis. 31.67) tidak dapat dihasilkan oleh print/str/int di subset W10. Proyek K1.c05: 157.8 tampil 158, pemotongan int() memberi 157 (negative example)"
    - slot: s04
      concept: "penentu format hanya mengubah tampilan, bukan nilai variabel"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: project, location: K4.q4, variants: '*', semantic: kuat}
      note: "Stem kedua varian mencetak nilai variabel setelah f-string (12.5; 7); kunci menyatakan nilai tetap; pengecoh 'diubah permanen' ditolak. K4.q4 menolak opsi ':.0f mengubah tinggi menjadi bilangan bulat permanen'"
    # s05 CE-S2 (LO5) — list
    - slot: s05
      concept: "split() memecah teks menjadi list"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [a], B: [d]}
      alternatives:
        - {component: theory, location: s16, variants: AB, semantic: kuat}
        - {component: theory, location: s09, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: kuat}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: kuat}
      note: "Lab act-02 dan proyek: panjang bagian berbeda-beda, sehingga hanya split() yang dapat memisahkannya di subset W10 (tanpa find/perulangan)"
    - slot: s05
      concept: "append() menambah satu elemen di akhir list"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [e], B: [b]}
      alternatives:
        - {component: theory, location: s15, variants: AB, semantic: kuat}
        - {component: project, location: K4.q3, variants: '*', semantic: kuat}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: lemah}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: lemah}
      note: "W09-F04: lab act-03 (riwayat) dan proyek (hobi) dapat diselesaikan tanpa append (list literal tiga elemen; split atas teks gabungan), maka lemah. Bukti kuat: concept AB, teori s15 AB (pengecoh 'append di awal' dan 'append diabaikan'), K4.q3"
    - slot: s05
      concept: "len() menghitung jumlah elemen list"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [c], B: [e]}
      alternatives:
        - {component: theory, location: s15, variants: AB, semantic: kuat}
        - {component: theory, location: s17, variants: AB, semantic: kuat, elements: {A: [b], B: [b]}}
        - {component: project, location: K1.c01–c05, variants: '*', semantic: kuat}
        - {component: lab, location: act-02.c01–c04, variants: AB, semantic: lemah}
      note: "Proyek: jumlah_hobi berbeda per test (2–4), hanya len() yang dapat menghitungnya tanpa perulangan. Lab act-02 'jumlah data' selalu 5 menurut domain (dapat ditulis tetap), maka lemah"
    # s06 CE-S2 (LO6) — dict
    - slot: s06
      concept: "nilai dict diambil lewat kuncinya"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [a], B: [e]}
      alternatives:
        - {component: theory, location: s18, variants: AB, semantic: kuat}
      note: "Teori s18: pengecoh 'nilai kunci lain', 'kunci itu sendiri', dan KeyError ditolak"
    - slot: s06
      concept: "pemberian nilai ke kunci yang ada mengubah nilainya, ke kunci baru menambah pasangan di akhir"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [c], B: [b]}
      alternatives:
        - {component: theory, location: s19, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: kuat}
      note: "Lab act-03: c01/c02 mengubah kunci yang ada (posisi tetap, 2 kunci), c03 menambah (3 kunci, di akhir); tanpa if, hanya semantik dict yang menghasilkan kedua keluaran dengan program yang sama"
    - slot: s06
      concept: "operator in pada dict memeriksa kunci, bukan nilai"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [e], B: [d]}
      alternatives:
        - {component: theory, location: s20, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: lemah}
      note: "Teori s20 vB (9 in skor → False) dan pernyataan salah '2/80 in dict bernilai True' di concept menguji kunci vs nilai. Lab act-03 dapat memakai in pada list nama, maka lemah"
  equivalence:
    - {slot: s01, competency_core: "Memetakan bentuk penulisan nilai ke tipenya (int, float, str, bool)", vA: "\"42\", False, 42, 4.2; pengecoh list", vB: "\"True\", True, 0.5, -7; pengecoh list", comparison: "Empat nilai, satu per tipe, di kedua varian; masing-masing memuat satu teks yang menyerupai tipe lain (\"42\" / \"True\"); vB menambah tanda minus pada int; urutan kiri kedua varian diacak berbeda; 4 kiri, 5 kanan, 4 poin", status: PASS}
    - {slot: s02, competency_core: "Mengurutkan input, strip, pemeriksaan bentuk digit dan panjang secara manual, lalu int", vA: "Teks 42 sesudah strip; True dan 2 digit", vB: "Teks 007 sesudah strip; True dan 3 digit termasuk nol depan; nilai 7", comparison: "Pemeriksaan manual bentuk dan panjang dinyatakan pada item C yang dinilai di kedua varian, dengan prasyarat 1–6 digit dan pasangan C→D yang sama. Empat ID, kunci, CE-S3 dan maks. 3 poin tetap; item version 2.0 (FIX-01)", status: PASS}
    - {slot: s03, competency_core: "Menemukan baris slicing yang salah karena indeks 1-based dan batas ikut, lalu memilih koreksi yang menerapkan indeks 0 dan batas akhir tidak ikut", vA: "MALANG[1:4] diklaim MALA; kunci ALA; pengecoh ALAN (batas ikut), MAL (1-based), list", vB: "SEMARANG[2:5] diklaim EMAR; kunci MAR; pengecoh MARA, EMA, list", comparison: "Struktur identik (5 baris, baris salah 3, tiga pengecoh jenis sama, baris benar: indeks 0, len, -1, slicing ke akhir); panjang potongan 3 di kedua varian; P = 4", status: PASS}
    - {slot: s04, competency_core: "Menjelaskan f-string: ekspresi dihitung, :.Nf menampilkan N angka di belakang titik, nilai variabel tetap", vA: "harga * 2 dengan :.2f (25.00), lalu print(harga) = 12.5", vB: "jarak / 2 dengan :.1f (3.5), lalu print(jarak) = 7", comparison: "Kunci kedua varian memuat ketiga konsep; tiga pengecoh identik (ubah permanen; dicetak apa adanya; angka penting); operasi * vs /, N = 2 vs 1; CE-S1 3 poin", status: PASS}
    - {slot: s05, competency_core: "Menjelaskan efek split, append, dan len pada list", vA: "\"baca,lari\".split(\",\") + append(\"renang\") → 3 renang", vB: "\"4 8 15\".split() + append(\"16\") → 4 4", comparison: "Tiga pernyataan benar (satu per konsep) dan dua salah identik jenisnya (append di awal; len menghitung karakter) di kedua varian; vB split tanpa argumen; posisi opsi diacak; CE-S2 3 poin", status: PASS}
    - {slot: s06, competency_core: "Menjelaskan akses, ubah/tambah kunci (urutan sisipan), dan in pada kunci dict", vA: "stok pena/buku: tambah buku lalu ubah pena → {'pena': 9, 'buku': 2}", vB: "nilai Ani/Budi: tambah Budi lalu ubah Ani → {'Ani': 75, 'Budi': 80}", comparison: "Urutan operasi identik (tambah lalu ubah kunci pertama); tiga pernyataan benar dan dua salah identik jenisnya (kunci ganda; in memeriksa nilai); posisi opsi diacak; CE-S2 3 poin", status: PASS}
W11:
  concepts:
    # s01 CE-S4 (LO1) — perbandingan
    - slot: s01
      concept: "<= dan >= mencakup nilai yang sama, sedangkan < dan > tidak"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L1], B: [L3]}
      alternatives:
        - {component: theory, location: s10, variants: AB, semantic: kuat}
        - {component: theory, location: s13, variants: AB, semantic: kuat}
        - {component: theory, location: s16, variants: AB, semantic: kuat, elements: {A: [a, c], B: [c, d]}}
        - {component: lab, location: act-01.c02, variants: AB, semantic: lemah}
        - {component: lab, location: act-02.c02, variants: AB, semantic: lemah}
        - {component: project, location: K1.c03, variants: '*', semantic: lemah}
      note: "Concept: R5 kedua varian adalah model miskonsepsi batas (8 > 8 → False; 6 <= 6 → True). Teori s10/s13 AB: nilai tepat di ambang; model operator batas ditukar dijalankan dan memberi hasil berbeda dari kunci. Lab act-01.c02, act-02.c02, dan proyek K1.c03 diturunkan ke lemah (W11-F02): keluaran benar pada nilai batas hanya membuktikan perilaku keluaran, bukan operator tertentu; usia <= 11, berat <= 4, persen > 79, persen > 89, dan nilai > 74 / hadir > 79 lulus test yang sama untuk bilangan bulat. Contoh negatif <=/> yang gagal di test itu membuktikan kekuatan test, bukan pemahaman konsep. Pembuktian ulang: verification/xver/f02_semantic.py"
    - slot: s01
      concept: "== membandingkan nilai, sehingga int dan float yang nilainya sama bernilai True"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L2], B: [L4]}
      alternatives:
        - {component: theory, location: s02, variants: A, semantic: kuat}
      note: "Teori s02 vA memakai == dan != pada 10 dan 10.0; vB memakai < dan <= pada 3 dan 3.0 (perbandingan menurut nilai, bukan ==), maka hanya vA dicatat"
    - slot: s01
      concept: "teks dibandingkan karakter demi karakter menurut kode karakter"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L3], B: [L2]}
      alternatives:
        - {component: theory, location: s04, variants: AB, semantic: kuat}
      note: "Teori s04 (D3): pengecoh pertama kedua varian adalah model 'abjad kamus' / 'dibandingkan sebagai bilangan' yang dijalankan (memberi False)"
    - slot: s01
      concept: "membandingkan urutan bilangan dengan teks menghasilkan TypeError"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L4], B: [L1]}
      alternatives: []
      note: "Hanya concept AB; TypeError di teori s04 berupa pengecoh dan tidak dihitung"
    # s02 CE-S3 (LO2) — prioritas
    - slot: s02
      concept: "perbandingan dikelompokkan sebelum operator logika"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [A], B: [D]}
      alternatives:
        - {component: theory, location: s07, variants: AB, semantic: kuat}
        - {component: project, location: K1.c11, variants: '*', semantic: lemah}
      note: "Item CE-S3 ditulis per kelas operator tanpa kurung bersarang (urutan tidak dapat ditebak dari struktur teks). Teori s07 AB: model (not y) == 3 / (not b) == 4 dijalankan dan memberi False, kunci True. Proyek K1.c11 (F2) diturunkan ke lemah (W11-F02): jawabannya satu nilai Boolean, dan model lain, not (74 >= 75 and 90 >= 80), juga memberi True, sehingga jawaban benar membuktikan keluaran, bukan pengelompokan tertentu; model (not 74) >= 75 tetap memberi False. Pembuktian ulang: verification/xver/f02_semantic.py"
    - slot: s02
      concept: "not dikelompokkan sebelum and"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [B, C], B: [B, C]}
      alternatives:
        - {component: theory, location: s06, variants: A, semantic: lemah}
      note: "Teori s06 vA diturunkan ke lemah (W11-F02): model 'not mengenai seluruh sisa ekspresi', not (True and False or True), memberi False dan dibedakan, tetapi model khusus konsep ini, 'and dikelompokkan sebelum not' (not (True and False) or True), memberi True yang sama dengan kunci. vB menguji not terhadap or, bukan terhadap and. Bukti kuat konsep ini hanya concept AB (CE-S3, elemen B dan C). Pembuktian ulang: verification/xver/f02_semantic.py"
    - slot: s02
      concept: "and dikelompokkan sebelum or"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [C, D], B: [A, B]}
      alternatives:
        - {component: theory, location: s06, variants: AB, semantic: kuat}
      note: "Teori s06 kedua varian memakai not, and, dan or; model 'or dikelompokkan sebelum and' dijalankan dan memberi pengecoh False (pelajaran W09-F02: kedua varian kini menilai konsep yang sama)"
    # s03 CE-S5 (LO3) — blok if
    - slot: s03
      concept: "blok if dijalankan hanya bila kondisinya True"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s10, variants: A, semantic: kuat}
        - {component: theory, location: s12, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c01–c03, variants: AB, semantic: lemah}
      note: "Teori s12 AB dan s10 vA: kondisi False; model 'blok if selalu dijalankan' memberi hasil berbeda dari kunci. Teori s10 vB tidak dihitung lagi (W11-F02): kondisinya True, sehingga model yang sama memberi jawaban kunci. Lab act-01 lemah: keluaran benar dapat dicapai tanpa if (mis. indeks list dengan nilai bool, tidak diajarkan), dan lulus test tidak menunjukkan pemahaman blok. Pembuktian ulang: verification/xver/f02_semantic.py"
    - slot: s03
      concept: "baris yang menjorok sama di bawah if membentuk satu blok"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s12, variants: AB, semantic: kuat}
      note: "Teori s12: pengecoh 'hanya baris pertama termasuk blok' dan 'baris tak menjorok ikut blok' ditolak"
    # s04 CE-S1 (LO4) — if–elif–else
    - slot: s04
      concept: "kondisi if–elif diperiksa berurutan dari atas"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s11, variants: AB, semantic: kuat}
        - {component: theory, location: s14, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c05, variants: AB, semantic: lemah}
        - {component: project, location: K1.c01–c10, variants: '*', semantic: lemah}
      note: "Lab dan proyek lemah: if terpisah dengan rentang lengkap (mis. nilai >= 75 and nilai < 85) memberi keluaran sama tanpa bergantung pada urutan elif. Teori s14: urutan kondisi yang salah ditelusuri (pengecoh 'yang paling cocok')"
    - slot: s04
      concept: "hanya cabang pertama yang kondisinya True yang dijalankan"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s11, variants: AB, semantic: kuat}
        - {component: theory, location: s13, variants: A, semantic: kuat}
        - {component: theory, location: s14, variants: AB, semantic: kuat}
      note: "Teori s11 (TF-5): langkah terakhir menyatakan kondisi sesudahnya tidak dihitung, dibuktikan dengan mengganti kondisi itu dengan 1 // 0 tanpa error. Model 'semua cabang yang True dijalankan' (elif → if) memberi hasil berbeda dari kunci di s11 AB, s13 vA, dan s14 AB. Teori s13 vB tidak dihitung lagi (W11-F02): untuk masukan 70 tidak ada kondisi yang True, sehingga model itu memberi jawaban kunci. Pembuktian ulang: verification/xver/f02_semantic.py"
    - slot: s04
      concept: "else dijalankan hanya bila semua kondisi sebelumnya False"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s10, variants: B, semantic: kuat}
        - {component: theory, location: s13, variants: A, semantic: kuat}
      note: "Koreksi W11-F02: bukti 'else HANYA bila semua False' harus menunjukkan else dilewati saat ada kondisi True. Teori s10 vB (17 >= 17 True) dan s13 vA (75 >= 75 True): model 'else selalu dijalankan' memberi hasil berbeda dari kunci (bukti VA-2 gabungan). Klaim lama s10 vA dan s13 vB dicabut: keduanya berakhir di else, sehingga model itu memberi jawaban kunci. Pengecoh 'else selalu dijalankan' juga ada di concept kedua varian. Pembuktian ulang: verification/xver/f02_semantic.py"
    # s05 CE-S2 (LO5) — bersarang
    - slot: s05
      concept: "if di dalam if hanya diperiksa bila kondisi luarnya True"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [a, c], B: [c, a]}
      alternatives:
        - {component: theory, location: s17, variants: AB, semantic: lemah}
      note: "Elemen: pernyataan benar 'kondisi dalam tidak diperiksa' dan pernyataan salah 'kondisi dalam diperiksa lebih dulu' (CE-S2 menilai setiap opsi). Teori s17 diturunkan ke lemah (W11-F02): kondisi luar bernilai True di kedua varian, sehingga model 'if dalam selalu diperiksa' memberi jawaban kunci; s17 tetap bukti kuat untuk pasangan else. Pembuktian ulang: verification/xver/f02_semantic.py"
    - slot: s05
      concept: "if bersarang tanpa else setara dengan satu kondisi and"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [d], B: [e]}
      alternatives:
        - {component: theory, location: s18, variants: AB, semantic: kuat}
      note: "Teori s18: kesetaraan dibuktikan menyeluruh pada semua kombinasi domain; pengecoh or, > alih-alih >=, dan not"
    - slot: s05
      concept: "else berpasangan dengan if yang indentasinya sama"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [b, e], B: [d, b]}
      alternatives:
        - {component: theory, location: s17, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: lemah}
      note: "Elemen: pernyataan benar pasangan else dalam dan pernyataan salah 'else berpasangan dengan if terdekat'. Lab act-03 lemah: bersarang dapat diganti and dan if k in d dapat diganti perbandingan dengan kunci literal"
    # s06 CE-S2 (LO6) — validasi
    - slot: s06
      concept: "isdigit() diperiksa dengan if sebelum int() sehingga int() tidak dijalankan untuk teks yang bukan angka (masukan ASCII)"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [b], B: [d]}
      alternatives:
        - {component: theory, location: s19, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c02, variants: AB, semantic: lemah}
        - {component: project, location: K1.c09, variants: '*', semantic: lemah}
      note: "Teori s19 AB: model 'isdigit menerima tanda minus/titik' dijalankan dan memberi hasil berbeda dari kunci. Lab act-03.c02 dan proyek K1.c09 diturunkan ke lemah (W11-F02): penolakan masukan berhuruf hanya membuktikan perilaku keluaran, bukan isdigit() secara khusus; program dengan isdecimal() lulus test yang sama. Contoh negatif tanpa pemeriksaan tetap gagal (ValueError), tetapi itu bukti kekuatan test. Domain ASCII dan batas panjang sebelum int() (W11-F05: menit ≤ 3, harga ≤ 7, nilai ≤ 3 digit) dinyatakan di spec; program concept s06 dan teori s19 memeriksa panjang sebelum int() (TPL-17 2.0). Sejak W11-F05 batch 2 fixture bernilai act-03.c01 (AB) dan proyek K1.c05 memuat bagian angka bernol di depan yang melebihi panjang domain, sehingga model tanpa batas panjang (solusi acuan 1.0) gagal di test bernilai (FAIL_OUTPUT); batas panjang tetap tidak dicatat sebagai bukti kuat konsep isdigit (perilaku keluaran). Pembuktian ulang: verification/xver/f02_semantic.py"
    - slot: s06
      concept: "and tidak menghitung operand kanan bila operand kiri False"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [c, d], B: [e, c]}
      alternatives:
        - {component: theory, location: s08, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c03, variants: AB, semantic: lemah}
        - {component: project, location: K1.c09, variants: '*', semantic: lemah}
      note: "Elemen: pernyataan benar 'bagian[1] tidak dibaca' dan pernyataan salah 'urutan ditukar sama saja'. Lab dan proyek lemah: if bersarang (len lalu isdigit) memberi keluaran sama tanpa hubung-singkat; bukti kuat dari concept dan teori s08 (model urutan ditukar dijalankan → error)"
    - slot: s06
      concept: "if k in d diperiksa sebelum menambah nilai d[k]; kunci baru diberi nilai awal"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [e, a], B: [a, b]}
      alternatives:
        - {component: theory, location: s20, variants: AB, semantic: lemah}
        - {component: lab, location: act-03.c01, variants: AB, semantic: lemah}
      note: "Elemen: pernyataan benar 'nilai lama ditambah' dan pernyataan salah 'kunci baru → KeyError'. Teori s20 diturunkan ke lemah (W11-F02): hanya cabang kunci lama yang ditelusuri, dan program tanpa if k in d (selalu menambah) memberi jawaban yang sama; bukti kuat hanya concept AB. Lab act-03 lemah: dict awal hanya punya satu kunci, sehingga perbandingan dengan kunci literal memberi keluaran sama (sejak batch 2, c01 menelusuri cabang kunci lama dan c02 cabang kunci baru). Pembuktian ulang: verification/xver/f02_semantic.py"
  equivalence:
    - {slot: s01, competency_core: "Memetakan perbandingan ke hasil dan alasannya: batas <=/>=, int vs float menurut nilai, teks per kode karakter, urutan bilangan vs teks TypeError", vA: "8 >= 8, 5 == 5.0, \"Zaki\" < \"ani\", 5 < \"6\"; R5 = >= hanya bila lebih besar", vB: "7 <= \"7\", \"10\" < \"9\", 6 < 6, 2.0 == 2; R5 = < juga bila sama", comparison: "Empat ekspresi satu per konsep wajib di kedua varian; tiga pasangan kanan identik, R4/R5 berpasangan (aturan batas dan model miskonsepsinya) sesuai operator; urutan kiri dan pemetaan berbeda; 4 kiri, 5 kanan, 4 poin", status: PASS}
    - {slot: s02, competency_core: "Mengurutkan kelas operator menurut prioritas pengelompokan: perbandingan → not → and → or", vA: "not x > 5 or y == 2 and z; urutkan dari paling kuat", vB: "a == 1 or not b < 3 and c; urutkan dari paling lemah", comparison: "Empat kelas operator yang sama tanpa kurung bersarang; arah urutan dibalik pada vB sehingga jawaban tidak dapat dihafal sebagai pola huruf; ekspresi berbeda dengan ketiga relasi prioritas; acak tampilan berbeda; CE-S3 3 poin", status: PASS}
    - {slot: s03, competency_core: "Menemukan penjelasan salah tentang blok if (baris menjorok kedua dianggap selalu dijalankan) dan memilih koreksi blok", vA: "nilai >= 75 dengan masukan 70; baris salah 3; koreksi b", vB: "saldo < 10000 dengan masukan 15000; baris salah 3; koreksi d", comparison: "Struktur identik (5 baris, program 2 baris blok + 1 baris di luar, kondisi False, tiga pengecoh koreksi identik jenisnya); P = 4", status: PASS}
    - {slot: s04, competency_core: "Menjelaskan if–elif–else: urut dari atas, cabang pertama yang True, else bila semua False", vA: "rantai >= 85/75/60, masukan 80 → B; kunci c", vB: "rantai < 20/30/40, masukan 25 → sejuk; kunci a", comparison: "Kunci kedua varian memuat ketiga konsep; tiga pengecoh identik (paling cocok; semua cabang True; else selalu); cabang kedua terpilih di kedua varian; CE-S1 3 poin", status: PASS}
    - {slot: s05, competency_core: "Menjelaskan kondisi bersarang: kondisi dalam hanya bila luar True, setara and tanpa else, pasangan else menurut indentasi", vA: "umur/kartu", vB: "sandi/aktif", comparison: "Tiga pernyataan benar (satu per konsep) dan dua salah identik jenisnya (dalam diperiksa dulu; else ke if terdekat); posisi opsi diacak ([a,b,d] / [c,d,e]); CE-S2 3 poin", status: PASS}
    - {slot: s06, competency_core: "Menjelaskan validasi otomatis: isdigit sebelum int (ASCII), hubung-singkat and sebagai pengaman, if k in d menambah atau memberi nilai awal", vA: "modul;menit, rekap {W09: 30}; menit ≤ 3 digit", vB: "kategori;harga, rekap {buah: 25000}; harga ≤ 7 digit", comparison: "Program identik strukturnya, termasuk batas panjang sebelum int() dengan konstanta sesuai domain (W11-F05, TPL-17 2.0; pernyataan dan kunci tidak berubah); tiga pernyataan benar (satu per konsep) dan dua salah identik jenisnya (kunci baru KeyError; urutan and ditukar sama saja); posisi opsi diacak ([b,c,e] / [a,d,e]); CE-S2 3 poin", status: PASS}
W12:
  concepts:
    # s01 CE-S4 (LO1) — while
    - slot: s01
      concept: "kondisi while diperiksa sebelum setiap putaran, sehingga badan dapat dijalankan 0 kali"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L1], B: [L3]}
      alternatives:
        - {component: theory, location: s03, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c02, variants: AB, semantic: lemah}
      note: "Concept: R5 kedua varian adalah model do-while ('badan dijalankan satu kali dulu'). Teori s03 AB: model do-while dijalankan dan memberi keluaran berbeda dari kunci '0 kali'. Lab act-01.c02 (saldo/daya sudah memenuhi batas) lemah: program tanpa while (aritmetika langsung) lulus test yang sama. Pembuktian ulang: verification/xver/semantic.py"
    - slot: s01
      concept: "bila kondisi while masih True saat pertama diperiksa, perulangan tanpa return dan tanpa error hanya berhenti bila badan mengubah variabel kondisi sampai kondisi menjadi False; tanpa perubahan ke arah itu, perulangan tidak pernah berhenti"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L2, L4], B: [L4, L1]}
      alternatives: []
      note: "Rumusan membedakan lima keadaan (W12-F01, N03): kondisi False sejak awal (0 putaran, konsep pertama; L1 vA/L3 vB, termasuk badan yang menjauhi batas), kondisi menjadi False setelah beberapa putaran (L3 vA/L2 vB), penghentian oleh return di dalam fungsi, penghentian oleh error, dan perulangan yang benar-benar tidak berhenti (L2, L4 vA / L4, L1 vB). Keempat program concept berada di luar fungsi, tanpa return dan tanpa error; kelima keadaan dibuktikan dengan menjalankan program di xver_lessons.py. Hanya concept AB (dua baris kiri per varian: variabel tidak diubah, dan diubah menjauhi batas). Perulangan tak berhenti tidak dinilai otomatis di teori/lab (hanya pelajaran les-01 bertanda SENGAJA-SALAH dan remedial R-WHILE c, keduanya tidak dihitung)"
    - slot: s01
      concept: "banyak putaran ditentukan nilai awal, kondisi, dan besar perubahan (+= atau -=)"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [L3], B: [L2]}
      alternatives:
        - {component: theory, location: s01, variants: AB, semantic: kuat}
        - {component: theory, location: s02, variants: AB, semantic: kuat}
        - {component: lab, location: act-01.c01–c03, variants: AB, semantic: lemah}
      note: "Teori s01/s02 AB: model 'berhenti sebelum melewati batas' (kondisi diperiksa terhadap nilai berikutnya) dijalankan dan memberi hasil berbeda dari kunci. Lab act-01 lemah: aritmetika langsung tanpa while lulus ketiga test. Pembuktian ulang: verification/xver/semantic.py"
    # s02 CE-S2 (LO2) — for dan range
    - slot: s02
      concept: "for mengambil elemen satu per satu dari kiri ke kanan, sekali per putaran"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [a], B: [d]}
      alternatives:
        - {component: theory, location: s17, variants: AB, semantic: kuat}
      note: "Teori s17 AB (D3): model 'kecocokan terakhir' (tanpa return lebih awal, indeks terakhir yang cocok disimpan) dijalankan dan memberi hasil berbeda dari kunci"
    - slot: s02
      concept: "range(a, b) menghasilkan a sampai b − 1 (batas akhir tidak ikut); range(len(x)) menghasilkan tepat semua indeks sah x"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [c, b], B: [c, e]}
      alternatives:
        - {component: theory, location: s05, variants: AB, semantic: kuat}
        - {component: theory, location: s06, variants: AB, semantic: kuat, elements: {A: [a, b, c, d, e], B: [a, b, c, d, e]}}
        - {component: theory, location: s08, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c05, variants: AB, semantic: lemah}
      note: "Elemen concept: pernyataan benar 'setiap indeks dipakai tepat sekali' dan pernyataan salah 'range(len) sampai len → IndexError'. Teori s05/s08 AB: model batas akhir ikut dijalankan dan memberi hasil berbeda. Teori s06 AB: himpunan pernyataan yang benar menurut model batas-ikut berbeda dari kunci (semua opsi menguji batas akhir). Lab act-02 lemah: while dengan penghitung tanpa for/range lulus kelima test. Pembuktian ulang: verification/xver/semantic.py"
    - slot: s02
      concept: "perulangan for berhenti sendiri setelah nilai terakhir bila tidak diakhiri lebih awal oleh return atau error; variabel perulangan tidak perlu diubah di badan"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [e, d], B: [b, a]}
      alternatives: []
      note: "Hanya concept AB: pernyataan benar 'berhenti sendiri' dan pernyataan salah 'i += 1 harus ditulis di badan'"
    # s03 CE-S5 (LO3) — akumulator
    - slot: s03
      concept: "akumulator diberi nilai awal sekali sebelum perulangan; nilai awal di dalam perulangan menghapus hasil di setiap putaran"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s11, variants: AB, semantic: kuat}
      note: "Baris salah 4 kedua varian (pemindahan nilai awal ke dalam perulangan). Teori s11 AB: nilai awal di dalam perulangan; model 'nilai awal tetap sekali' dijalankan dan memberi hasil berbeda dari kunci"
    - slot: s03
      concept: "+= dan -= menghitung nilai baru dari nilai lama (x += a sama dengan x = x + a)"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s09, variants: AB, semantic: kuat}
      note: "Teori s09 AB: model '=+ / =- mengganti nilai' dijalankan dan memberi hasil berbeda dari kunci (pembuktian ulang: verification/xver/semantic.py; remedial R-AKUM menunjukkan x =+ 3 → 3, tidak dihitung)"
    - slot: s03
      concept: "nilai akumulator diperbarui di setiap putaran, sehingga nilai antaranya dapat ditelusuri"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s10, variants: AB, semantic: kuat}
        - {component: lab, location: act-02.c01–c05, variants: AB, semantic: lemah}
      note: "Teori s10 (TF-3) AB: model 'hanya nilai terakhir disimpan' (total = n) dijalankan dan memberi hasil berbeda. Lab act-02 lemah: total = total + menit tanpa += lulus test yang sama. Pembuktian ulang: verification/xver/semantic.py"
    # s04 CE-S3 (LO4) — alur pemanggilan fungsi
    - slot: s04
      concept: "argumen dihitung lebih dulu, lalu dipasangkan ke parameter menurut urutan (posisi)"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [A, B], B: [A, B]}
      alternatives:
        - {component: theory, location: s13, variants: B, semantic: kuat}
        - {component: theory, location: s15, variants: AB, semantic: kuat, elements: {A: [c, e], B: [d, e]}}
      note: "Teori s13 hanya vB (kurangi(10, 3) dua parameter; vA dobel satu parameter): model argumen tertukar dijalankan dan memberi hasil berbeda. Teori s15 AB: pernyataan benar 'argumen pertama ke parameter pertama' dan pernyataan salah 'parameter tertukar'; model tertukar dijalankan (nilai parameter dicetak) dan berbeda dari kunci"
    - slot: s04
      concept: "badan fungsi dijalankan sampai return, yang menghentikan fungsi dan mengirim nilai kembali"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [B, C], B: [B, C]}
      alternatives:
        - {component: theory, location: s14, variants: AB, semantic: kuat}
        - {component: theory, location: s15, variants: AB, semantic: kuat, elements: {A: [b], B: [c]}}
        - {component: theory, location: s17, variants: AB, semantic: kuat}
      note: "Teori s14 AB: model 'print sama dengan return' dijalankan (5 / 5) ≠ kunci (5 / None). Teori s15 AB: model 'return tidak menghentikan' menjalankan print sesudah return. Teori s17 AB: model tanpa return lebih awal memberi indeks berbeda. Pembuktian ulang: verification/xver/semantic.py"
    - slot: s04
      concept: "nilai kembali menggantikan pemanggilan di ekspresi pemanggil"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [C, D], B: [C, D]}
      alternatives:
        - {component: theory, location: s13, variants: AB, semantic: kuat}
      note: "Teori s13 AB: model 'operasi pemanggil masuk ke argumen' (dobel(4 + 1), kurangi(10, 3 * 2)) dijalankan dan memberi hasil berbeda dari kunci"
    # s05 CE-S2 (LO5) — fungsi atas koleksi
    - slot: s05
      concept: "fungsi mengirim hasilnya lewat return; nilai kembali dapat disimpan dan dipakai pemanggil"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [e, b], B: [a, c]}
      alternatives:
        - {component: theory, location: s14, variants: AB, semantic: kuat}
        - {component: theory, location: s18, variants: AB, semantic: lemah, elements: {A: [a, b, d], B: [b, d, a]}}
        - {component: lab, location: act-03.c01–c03, variants: AB, semantic: lemah}
      note: "Teori s14 AB: model 'print sama dengan return' dijalankan dan berbeda. Teori s18 dicatat lemah: tidak ada model miskonsepsi konsep ini yang dijalankan untuk pernyataannya. Lab act-03 lemah: lulus test nilai kembali membuktikan perilaku fungsi, bukan pemahaman. Pembuktian ulang: verification/xver/semantic.py"
    - slot: s05
      concept: "if k in d memilih antara menambah nilai lama dan memberi nilai awal untuk kunci baru (KA-10.5)"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [a], B: [d]}
      alternatives:
        - {component: theory, location: s16, variants: AB, semantic: kuat}
        - {component: lab, location: act-03.c01, variants: AB, semantic: lemah}
      note: "Teori s16 (TF-3) AB: model 'selalu memberi nilai awal' (hitung[k] = 1) dijalankan dan memberi hasil berbeda. Lab act-03 lemah: mencari kunci dengan perulangan keys() tanpa if k in d lulus ketiga test. Pembuktian ulang: verification/xver/semantic.py"
    - slot: s05
      concept: "urutan kunci dict mengikuti urutan kemunculan pertama (urutan sisipan)"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      concept_elements: {A: [c, d], B: [e, b]}
      alternatives:
        - {component: theory, location: s16, variants: B, semantic: kuat}
      note: "Concept AB (W12-F03): data kedua varian dipilih agar urutan sisipan berbeda dari urutan abjad (teh, kopi / pena, buku); pengecoh kedua varian adalah keluaran model 'kunci terurut abjad' yang dijalankan. Teori s16 hanya vB: model abjad memberi hasil berbeda; pada vA urutan kemunculan sama dengan urutan abjad sehingga model tidak dibedakan (dibuktikan, tidak dihitung). Pembuktian ulang: verification/xver/semantic.py dan generator concept s05"
    # s06 CE-S1 (LO6) — debugging
    - slot: s06
      concept: "penelusuran balik (traceback) menunjukkan jenis error dan baris tempat error terjadi"
      class: inti
      concept_variants: AB
      concept_semantic: lemah
      alternatives:
        - {component: theory, location: s19, variants: AB, semantic: kuat}
        - {component: project, location: K1.c11, variants: '*', semantic: lemah}
      note: "W12-N11: concept s06 diturunkan ke lemah untuk konsep ini. Keempat opsi kedua varian menyebut penelusuran balik yang sama dan benar (IndexError di baris 4), sehingga membaca penelusuran balik saja tidak menentukan kunci (model A, dijalankan: 4 kandidat); s06 tidak lagi membedakan miskonsepsi penelusuran balik. Bukti kuat: teori s19 AB, model 'penelusuran balik menunjuk baris for' (baris 3) berbeda dari kunci. Proyek K1.c11 (F2) lemah: nomor baris dapat diperoleh dengan menelusuri program tangan tanpa membaca penelusuran balik. Pembuktian ulang: verification/xver/semantic.py"
    - slot: s06
      concept: "penelusuran dengan print menampilkan nilai variabel di setiap putaran, sehingga terlihat kapan nilainya mulai salah"
      class: pendukung
      concept_variants: AB
      concept_semantic: kuat
      alternatives: []
      note: "W12-N11: concept AB. Dua dari empat opsi setiap varian memuat urutan print(i) model 'range ikut batas akhir dan print berlanjut melewati error' (vA 2, 3, 4, 5; vB 0–5), yang dijalankan dan berbeda dari keluaran nyata (vA 2, 3, 4; vB 0–4). Model B (penelusuran balik dan perbaikan benar, print salah) memilih opsi ≠ kunci (0 poin). Satu-satunya jalur kuat; teori s10/proyek F3 menelusuri nilai antara tanpa menilai print sebagai alat penelusuran, maka tidak dicatat. Pembuktian ulang: verification/xver/semantic.py dan generator concept s06"
    - slot: s06
      concept: "kasus uji dengan hasil yang diketahui membuktikan bug dan dijalankan ulang untuk memastikan perbaikan"
      class: inti
      concept_variants: AB
      concept_semantic: kuat
      alternatives:
        - {component: theory, location: s20, variants: AB, semantic: kuat}
        - {component: project, location: K1.c09–c10, variants: '*', semantic: lemah}
      note: "Concept AB (W12-N11): dua dari empat opsi menyimpulkan 'hilangnya error sudah membuktikan fungsi benar'; perbaikan lain yang menghilangkan error dijalankan dan memberi hasil berbeda dari kasus uji (vA 10 ≠ 5; vB kod ≠ kode). Model C (penelusuran balik dan print benar, tanpa uji ulang) memilih opsi ≠ kunci (0 poin). Teori s20 AB: hanya kasus uji kunci yang membedakan versi rusak dari versi benar; ketiga pengecoh memberi hasil sama di kedua versi (model 'kasus uji apa pun menunjukkan bug' salah). Proyek K1.c09–c10 (test regresi) lemah: lulus test membuktikan perbaikan perilaku, bukan pemahaman kasus uji. Pembuktian ulang: verification/xver/semantic.py"
  equivalence:
    - {slot: s01, competency_core: "Memetakan perulangan while ke perilakunya: nol putaran, tak berhenti (tidak diubah / menjauhi batas), banyak putaran tertentu", vA: "n < 3 dengan n = 5 (0 kali), print saja, n += 1 (3 putaran), n -= 1; R5 = model do-while", vB: "s > 5 dengan s += 2, s -= 2 (2 putaran), s = 2 (0 kali), print saja; R5 = model do-while", comparison: "Empat perulangan satu per perilaku di kedua varian; tiga perilaku kanan identik jenisnya, R5 model do-while di keduanya; arah kondisi dibalik (< / >), urutan kiri dan pemetaan berbeda; 4 kiri, 5 kanan, 4 poin", status: PASS}
    - {slot: s02, competency_core: "Menjelaskan for atas range(len(x)): urutan kiri ke kanan, batas akhir eksklusif dan indeks sah, berhenti sendiri", vA: "nilai (3 elemen); kunci [a, c, e]", vB: "kata (4 karakter); kunci [b, c, d]", comparison: "Tiga pernyataan benar (satu per konsep) dan dua salah identik jenisnya (range(len) sampai len → IndexError; i += 1 wajib); list bilangan vs teks; posisi opsi diacak; CE-S2 3 poin", status: PASS}
    - {slot: s03, competency_core: "Menemukan penjelasan salah tentang akumulator (nilai awal dipindah ke dalam perulangan) dan memilih koreksinya", vA: "total += x, mencetak 16; baris salah 4; koreksi b", vB: "sisa -= s, mencetak 30; baris salah 4; koreksi d", comparison: "Struktur identik (5 baris: nilai awal, +=/-= dari nilai lama, nilai antara, pemindahan nilai awal, hasil); += vs -=; tiga pengecoh koreksi identik jenisnya; P = 4", status: PASS}
    - {slot: s04, competency_core: "Mengurutkan alur pemanggilan fungsi: argumen dihitung, dipasangkan menurut posisi, badan sampai return, nilai kembali menggantikan pemanggilan", vA: "luas(2 + 1, 4) + 5 → 17; tampilan C, A, D, B", vB: "kurangi(10, 3 * 2) * 2 → 8; tampilan B, D, A, C", comparison: "Empat langkah identik jenisnya (argumen berekspresi, dua parameter, return, ekspresi pemanggil); operator berbeda; acak tampilan berbeda; CE-S3 3 poin", status: PASS}
    - {slot: s05, competency_core: "Menjelaskan fungsi penghitung per kunci: return dan nilai kembali, if k in d (KA-10.5), urutan sisipan", vA: "hitung teh/kopi → {'teh': 2, 'kopi': 1}; pengecoh abjad {'kopi': 1, 'teh': 2}; kunci [a, c, e]", vB: "hitung pena/buku → {'pena': 2, 'buku': 3}; pengecoh abjad {'buku': 3, 'pena': 2}; kunci [a, d, e]", comparison: "Tiga pernyataan benar (satu per konsep) dan dua salah identik jenisnya (tanpa return tetap dict; kunci terurut abjad). Kedua varian memakai model abjad yang sama, dijalankan, dan berbeda dari urutan sisipan karena kunci yang muncul pertama berada lebih belakang menurut abjad (W12-F03); posisi opsi diacak; CE-S2 3 poin", status: PASS}
    - {slot: s06, competency_core: "Memilih langkah debugging yang benar: baca jenis dan baris di penelusuran balik, telusuri dengan print, kasus uji yang diketahui dan dijalankan ulang", vA: "total_akhir (IndexError baris 4); print benar 2, 3, 4 / model 2–5; kunci c", vB: "ambil_awal (IndexError baris 4); print benar 0–4 / model 0–5; kunci a", comparison: "W12-N11: program identik strukturnya (range yang melewati indeks terbesar, IndexError di baris 4); keempat opsi menyebut penelusuran balik dan perbaikan yang sama; opsi = 2 × 2 seimbang (print benar/model × uji ulang/'error hilang = bukti'); model print dan perbaikan lain tanpa error dijalankan di kedua varian; strategi A–C tidak memilih kunci di kedua varian; panjang kunci bukan terpendek/terpanjang; CE-S1 3 poin", status: PASS}
```
<!-- DATA-CAKUPAN:SELESAI -->

## 4. Ringkasan (dihitung otomatis; jangan disunting tangan)

<!-- RINGKASAN-OTOMATIS:MULAI -->
| Modul | Tugas | Status validator | Konsep wajib (data) | PASS | OPEN | GAP | Kesetaraan PASS/OPEN | Klaim cakupan |
|---|---|---|---|---|---|---|---|---|
| W9 | CB-3.1 | PASS | 18 | 18 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
| W10 | CB-3.2 | PASS | 18 | 18 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
| W11 | CB-3.3 | PASS | 18 | 18 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
| W12 | CB-3.4 | PASS | 18 | 18 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
<!-- RINGKASAN-OTOMATIS:SELESAI -->
