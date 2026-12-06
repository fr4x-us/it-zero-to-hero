# IT ZERO → HERO — Matriks Cakupan Kompetensi W13–W16 (D-39, QC-13)

Status: **W13, W14 dan W15 diproduksi** (CB-4.1 Issue #57, CB-4.2
Issue #62, dan CB-4.3 Issue #64). Data modul memuat bukti jalur dan
anotasi semantik penulis. W16 belum diproduksi.

Pemilik eksklusif: **Codex** (CB-4a dan CB-4b; keputusan owner I54:K-5). Dokumen ini
dipegang berurutan oleh subtugas CB-4.1–CB-4.4 (W13 → W16) dan tidak pernah diubah agen lain
(MULTI_AGENT_PROTOCOL §12). Matriks W1–W8 tetap di
[CURRICULUM_COVERAGE_MATRIX_W01_W08.md](CURRICULUM_COVERAGE_MATRIX_W01_W08.md).

Catatan I54:K-1: baris W16 (CB-4b) baru boleh diisi setelah W9–W12, W13, dan W15
merged, diterima owner, dan dijangkarkan oleh INT-03 (MULTI_AGENT_PROTOCOL
MA-P11); validator menolak W16 yang diproduksi lebih awal.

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
2. Jalankan `python3 docs/validation/build_matrix_w09_w16.py --write --matrix W13_W16 --agent Codex`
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
W13:
  concepts:
  - slot: s01
    concept: Kunci primer dan identitas baris
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - c
    alternatives: []
    note: Setiap opsi memilih pengenal unik baris, bukan atribut yang bisa berulang.
  - slot: s01
    concept: Kunci asing dan relasi satu-ke-banyak
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - c
      B:
      - e
    alternatives: []
    note: Opsi menautkan anak ke induk dan mengizinkan pengulangan kunci acuan.
  - slot: s01
    concept: Arti satu baris dan duplikasi yang sah
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - e
      B:
      - b
    alternatives: []
    note: Opsi membedakan entitas sejenis dengan identitas berbeda.
  - slot: s01
    concept: SELECT, FROM, dan urutan proyeksi
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-01.c01
      variants: AB
      semantic: kuat
    note: Dua kolom dari sumber produk dalam urutan yang diminta.
  - slot: s01
    concept: Struktur tabel sederhana dan keberadaan tabel baru
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-03.c01
      variants: AB
      semantic: kuat
    note: Tabel khusus tidak ada di fixture awal; perlu membuatnya dan mengisi keluaran.
  - slot: s02
    concept: Proyeksi kolom dan alias hanya mengubah keluaran
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - b
      B:
      - e
    alternatives: []
    note: Opsi A:b menilai proyeksi dua kolom dan alias ukuran tanpa mengubah tabel. Opsi B:e menilai keluaran kode dan panjang, dengan alias panjang hanya untuk jarak.
  - slot: s02
    concept: Batas filter dengan AND, OR, NOT
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      - d
      B:
      - a
      - b
    alternatives: []
    note: A:d dan B:b menilai batas inklusif serta masuk lewat cabang OR atau tersaring di luar batas. A:a dan B:a menilai penolakan mode atau status terlarang oleh AND NOT meski nilai memenuhi batas. Ketiga operator memengaruhi pilihan bernilai di masing-masing varian.
  - slot: s02
    concept: IS NULL / IS NOT NULL dan nilai unknown
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - c
      - e
      B:
      - c
    alternatives: []
    note: A:e dan B:c membedakan UNKNOWN saat membandingkan NULL dari hasil tes IS NULL. A:c dan B:c menilai bahwa IS NOT NULL salah untuk nilai NULL.
  - slot: s02
    concept: Perbandingan = dan <> serta OR dan batas <
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-01.c02
      variants: AB
      semantic: kuat
    note: Dua cabang punya syarat stok dan harga yang berbeda. Contoh salah menghapus masing-masing syarat stok, mengganti OR dengan AND, atau memasukkan harga tepat pada batas ketat.
  - slot: s02
    concept: Batas >=, <= dan > digabung dengan AND
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-01.c01
      variants: AB
      semantic: kuat
    note: Baris batas bawah/atas dan stok nol membedakan hasil.
  - slot: s02
    concept: IS NOT NULL dengan negasi NOT
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-01.c04
      variants: AB
      semantic: kuat
    note: NULL dibuang dan status baru dikeluarkan.
  - slot: s02
    concept: DISTINCT termasuk satu representasi NULL
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s06
      variants: AB
      semantic: kuat
    note: Tiap varian teori memuat dua nilai NULL dan dua nilai non-NULL yang masing-masing berulang. Hasil tiga baris memerlukan tepat satu NULL, yang juga dipraktikkan di lab act-01.c05.
  - slot: s03
    concept: SUM dan GROUP BY menghasilkan satu baris per kelompok
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - g
      B:
      - h
    alternatives: []
    note: Tahap kelompok dan SUM wajib ada sebelum filter total.
  - slot: s03
    concept: HAVING menyaring hasil kelompok
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - h
      B:
      - v
    alternatives: []
    note: Tahap filter total mengikuti agregasi.
  - slot: s03
    concept: ORDER BY dengan arah berbeda dan LIMIT setelah urutan penuh
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - o
      - l
      B:
      - p
      - r
    alternatives: []
    note: Tahap peringkat ditambatkan oleh urutan total dan kunci sekunder sebelum pemotongan.
  - slot: s03
    concept: COUNT(*) versus COUNT(kolom)
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-02.c02
      variants: AB
      semantic: kuat
    note: Status memiliki catatan NULL dan catatan tercatat.
  - slot: s03
    concept: MIN, MAX, AVG dan ROUND dua desimal
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-02.c03
      variants: AB
      semantic: kuat
    note: Per kategori perlu kedua ekstrem dan rata-rata pembulatan.
  - slot: s03
    concept: Top tiga dengan seri tepat pada batas
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-03.c05
      variants: AB
      semantic: kuat
    note: Tiga hari dipilih dari lima; seri melintasi batas.
  - slot: s04
    concept: INNER JOIN membatasi hasil ke pasangan nyata
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      B:
      - b
    alternatives: []
    note: Opsi menghitung jumlah pasangan nyata dan mengeluarkan induk tanpa pasangan.
  - slot: s04
    concept: LEFT JOIN menjaga sisi kiri dan melipatgandakan induk berpasangan
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - e
    alternatives: []
    note: Opsi memprediksi pelengkap NULL dan kontribusi satu-ke-banyak.
  - slot: s04
    concept: Anti-join menguji IS NULL pada kunci kanan
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - e
      B:
      - c
    alternatives: []
    note: Opsi menyatakan syarat yang membedakan ketiadaan pasangan dari atribut nullable.
  - slot: s04
    concept: Pasangan INNER JOIN dan duplikat proyeksi
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-02.c04
      variants: AB
      semantic: kuat
    note: Pasangan nama/status berulang, induk tanpa pesanan ada.
  - slot: s04
    concept: Baris pelengkap LEFT JOIN memberi hitungan anak nol
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-03.c06
      variants: AB
      semantic: kuat
    note: COUNT kolom kunci membedakan nol dari satu baris pelengkap.
  - slot: s05
    concept: CREATE TABLE mendefinisikan skema
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l1
      B:
      - a
    alternatives: []
    note: Cocokkan pembuatan struktur kosong, tanpa mengisi data.
  - slot: s05
    concept: INSERT menambah baris
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l2
      B:
      - c
    alternatives: []
    note: Cocokkan satu entitas baru, bukan mengubah baris lama.
  - slot: s05
    concept: UPDATE terbatas mengganti nilai tanpa menghapus
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l3
      B:
      - d
    alternatives: []
    note: Cocokkan koreksi satu atribut dengan kondisi pemilih baris.
  - slot: s05
    concept: DELETE terbatas menghapus baris sasaran
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l4
      B:
      - b
    alternatives: []
    note: Cocokkan penghapusan hanya baris sasaran dengan kondisi.
  - slot: s05
    concept: Keadaan akhir lengkap setelah INSERT
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-03.c02
      variants: AB
      semantic: kuat
    note: Sisipan perlu menempatkan nilai bertipe dan mempertahankan katalog awal.
  - slot: s05
    concept: Keadaan akhir lengkap setelah UPDATE selektif
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-03.c03
      variants: AB
      semantic: kuat
    note: Baris stok 0 berubah; baris non-sasaran harus identik.
  - slot: s05
    concept: Keadaan akhir lengkap setelah DELETE dengan batas
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-03.c04
      variants: AB
      semantic: kuat
    note: Ada baris tepat di batas pada minimal satu fixture dan saksi di atasnya.
  - slot: s06
    concept: Multiset mempertahankan jumlah salinan
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    alternatives: []
    note: Keduanya mengharuskan menemukan dan membetulkan penyamaan hasil setelah satu duplikat hilang.
  - slot: s06
    concept: Integer berbeda dari teks yang tampak sama
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s20
      variants: AB
      semantic: kuat
    note: Kedua stem memerlukan menghitung kontribusi bertipe yang belum terpenuhi.
  - slot: s06
    concept: Bukti perubahan pada keadaan akhir termasuk non-sasaran
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s19
      variants: AB
      semantic: kuat
    note: Kedua soal mewajibkan menguji seluruh keadaan akhir.
  - slot: s06
    concept: Hasil kueri bebas urutan tetap menghitung duplikat
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: project
      location: K1.c05
      variants: '*'
      semantic: kuat
    note: Dua item punya produk dan tanggal sama; DISTINCT negatif.
  - slot: s06
    concept: Urutan keluaran dan nama kolom bila diminta
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: project
      location: K1.c01
      variants: '*'
      semantic: kuat
    note: Urutan pelanggan dan alias total_unit merupakan hasil bernilai.
  equivalence:
  - slot: s01
    competency_core: Identitas unik, FK, dan tingkat perincian
    vA: Identitas dan referensi pada poster/pemasangan
    vB: Identitas dan referensi pada kapal/inspeksi
    comparison: Pilih tiga dari lima prinsip dalam relasi satu-ke-banyak; dua kekeliruan desain sepadan.
    status: PASS
    independent_review: NOT_RUN
  - slot: s02
    competency_core: Pemisahan proyeksi, filter batas, dan NULL
    vA: Telusuri ambang bawah 12, pengecualian mode uji, dan alias ukuran
    vB: Telusuri ambang atas 8, pengecualian status tutup, dan alias panjang
    comparison: Kedua varian memakai tiga predikat dengan susunan OR lalu AND NOT, dua kolom, tiga opsi benar dari lima, dan kredit parsial yang sama. Kasus batas, prioritas, pengecualian, proyeksi, dan NULL sepadan.
    status: PASS
    independent_review: NOT_RUN
  - slot: s03
    competency_core: Urutan logis agregasi hingga top-N
    vA: Susun tahap laporan rak
    vB: Susun tahap laporan zona
    comparison: Empat langkah dengan dependensi yang sama; penamaan dan urutan awal berbeda.
    status: PASS
    independent_review: NOT_RUN
  - slot: s04
    competency_core: Kardinalitas inner/left dan anti-join
    vA: Hitung pasangan kompartemen dan tolak tes catatan NULL
    vB: Hitung pasangan wadah dan tolak tes suhu NULL
    comparison: Kedua tabel memuat satu induk dengan dua anak dan satu tanpa anak.
    status: PASS
    independent_review: NOT_RUN
  - slot: s05
    competency_core: Jenis DDL/DML dan sasaran tindakan
    vA: Pasangkan empat tindakan inventaris
    vB: Pasangkan empat tindakan koleksi suara
    comparison: Empat tindakan satu-ke-satu, satu pengecoh baca, sasaran spesifik pada perubahan.
    status: PASS
    independent_review: NOT_RUN
  - slot: s06
    competency_core: Frekuensi multiset
    vA: Temukan salah penghapusan salinan burung
    vB: Temukan salah penghapusan salinan pasir
    comparison: Lokasikan satu galat dan pilih satu dari empat koreksi; posisi galat berbeda.
    status: PASS
    independent_review: NOT_RUN
W14:
  concepts:
  - slot: s01
    concept: Deklarasi doctype mendahului akar HTML
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - b
      B:
      - e
    alternatives: []
    note: Kedua opsi menempatkan deklarasi sebelum elemen akar.
  - slot: s01
    concept: Atribut lang menandai bahasa utama di html
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      B:
      - b
    alternatives: []
    note: Opsi memilih atribut bahasa pada elemen yang tepat.
  - slot: s01
    concept: Title menamai dokumen dan h1 menamai isi
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - d
    alternatives: []
    note: Keduanya membedakan nama tab di head dari judul utama di body.
  - slot: s01
    concept: Tepat satu h1 untuk judul utama
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-01.c03
      variants: AB
      semantic: kuat
    note: Pemeriksaan menolak bila jumlah h1 nol atau lebih dari satu.
  - slot: s02
    concept: Tautan navigasi bersarang di nav
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - b
    alternatives: []
    note: Tautan luar tidak masuk hitungan navigasi.
  - slot: s02
    concept: Fragmen href harus cocok dengan ID tujuan
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - c
      B:
      - e
    alternatives: []
    note: Kedua kasus membandingkan nilai fragmen dan ID.
  - slot: s02
    concept: Pilihan ol atau ul mengikuti makna urutan
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      - e
      B:
      - a
      - d
    alternatives: []
    note: A:d dan B:a memberi kredit untuk ol pada langkah yang berurutan dan ul pada pilihan yang bebas urutan. A:e dan B:d mengurangi kredit jika pelajar memakai ol untuk dua daftar hanya karena setiap daftar memiliki beberapa item.
  - slot: s02
    concept: Atribut href terisi pada tautan navigasi
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-01.c04
      variants: AB
      semantic: kuat
    note: Tautan di dalam nav dan href terisi diuji bersama, cocok ID diuji pada s02.
  - slot: s03
    concept: Alternatif teks menjelaskan fungsi gambar informatif
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      B:
      - e
    alternatives: []
    note: Pernyataan bernilai memilih deskripsi yang mempertahankan isi ketika gambar hilang.
  - slot: s03
    concept: Kepala th menjelaskan kolom data td
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - a
    alternatives: []
    note: Kedua opsi membedakan kepala dari isi menurut perannya.
  - slot: s03
    concept: Label for menunjuk ID kontrol yang sesuai
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - b
      B:
      - d
    alternatives: []
    note: Kedua opsi memilih ID yang tidak sama dengan name.
  - slot: s04
    concept: Selektor kelas mencocokkan atribut class
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l1
      B:
      - l3
    alternatives: []
    note: Keduanya memilih token kelas yang sama dengan teks HTML.
  - slot: s04
    concept: Padding mengatur jarak di dalam batas
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l2
      B:
      - l1
    alternatives: []
    note: Pasangan memilih padding untuk ruang antara isi dan tepi.
  - slot: s04
    concept: Border membentuk garis batas kotak
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l3
      B:
      - l4
    alternatives: []
    note: Tugas garis tepi dipasangkan dengan properti border.
  - slot: s04
    concept: Margin menambah ruang di luar batas
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l4
      B:
      - l2
    alternatives: []
    note: Pasangan margin diperlukan untuk jarak di luar tepi.
  - slot: s04
    concept: Lebar content-box tidak termasuk padding dan border
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s10
      variants: AB
      semantic: kuat
    note: Kedua perhitungan harus menambahkan padding dan border tanpa margin.
  - slot: s05
    concept: Flex diaktifkan pada wadah dan menata anak langsung
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - c
      B:
      - a
    alternatives: []
    note: A:c dan B:a memberi kredit untuk display flex pada wadah serta membedakan artikel atau panel yang menjadi item langsung dari judul yang berada di dalamnya. Teori s16 juga menguji penghitungan anak langsung pada pohon yang lebih dalam.
  - slot: s05
    concept: Flex-wrap mengizinkan pindah jalur ketika ruang kurang
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - b
    alternatives: []
    note: Opsi menilai izin pembungkusan saat ruang kurang.
  - slot: s05
    concept: Gap memberi jarak antaritem flex
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      B:
      - d
    alternatives: []
    note: Kedua opsi membedakan jarak antaritem dari jarak isi kartu.
  - slot: s06
    concept: Bukti nesting berbeda dari jumlah elemen global
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    alternatives: []
    note: Keduanya mengoreksi satu klaim lulus palsu yang disebabkan tautan berada di luar nav.
  - slot: s06
    concept: Deklarasi CSS diuji tanpa menyimpulkan tampilan akhir
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: project
      location: K4.q5
      variants: '*'
      semantic: kuat
    note: K4.q5 meminta bukti terukur properti CSS dan membedakannya dari hasil pratinjau.
  - slot: s06
    concept: Uji ulang setelah memperbaiki penyebab pada sumber
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s19
      variants: AB
      semantic: kuat
    note: Urutan bernilai harus menempatkan uji ulang setelah koreksi.
  equivalence:
  - slot: s01
    competency_core: Kerangka, bahasa, dan hierarki judul
    vA: Susun kerangka pengumuman kebun
    vB: Susun kerangka panduan museum
    comparison: Keduanya menilai doctype, bahasa, dan pemisahan title/h1 dengan tiga pilihan benar dari lima.
    status: PASS
    independent_review: NOT_RUN
  - slot: s02
    competency_core: Navigasi, fragmen, dan daftar
    vA: Audit navigasi orientasi
    vB: Audit navigasi pameran
    comparison: Keduanya menghitung tiga tautan dalam nav, memasangkan fragmen dengan ID, serta memilih ol untuk dua langkah yang urutannya bermakna dan ul untuk tiga pilihan tanpa urutan. Masing-masing memuat tiga opsi benar dari lima dan mengecoh berdasarkan jumlah item.
    status: PASS
    independent_review: NOT_RUN
  - slot: s03
    competency_core: Akses informasi gambar, tabel, dan kontrol
    vA: Audit panel kunjungan
    vB: Audit panel kebun
    comparison: Keduanya menguji alternatif informatif, kepala kolom, dan target ID dengan atribut name berbeda.
    status: PASS
    independent_review: NOT_RUN
  - slot: s04
    competency_core: Target selektor dan lapisan kotak
    vA: Pasangkan kebutuhan buletin dengan CSS
    vB: Pasangkan kebutuhan jadwal dengan CSS
    comparison: Empat pasangan yang setara, termasuk selektor kelas dan tiga lapisan kotak.
    status: PASS
    independent_review: NOT_RUN
  - slot: s05
    competency_core: Wadah, item, pembungkusan, dan jarak
    vA: Tentukan flex untuk artikel deret
    vB: Tentukan flex untuk panel pita
    comparison: Kedua varian membedakan item langsung dari judul yang bersarang, menilai izin pembungkusan dan jarak antaritem, serta memakai tiga pilihan benar dari lima.
    status: PASS
    independent_review: NOT_RUN
  - slot: s06
    competency_core: Diagnosis selisih bukti struktur
    vA: Lacak satu tautan yang berada di footer
    vB: Lacak satu tautan yang berada di main
    comparison: Keduanya menelusuri satu elemen luar nav, memilih satu baris yang salah, dan memakai skema 0/2/4.
    status: PASS
    independent_review: NOT_RUN
W15:
  concepts:
  - slot: s01
    concept: Edit mengubah working tree tanpa mengganti staging
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - b
    alternatives: []
    note: Kedua opsi membedakan draf terbaru dari isi staging yang belum diperbarui.
  - slot: s01
    concept: Add berkas menyiapkan isi yang dipilih saat itu
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - c
      B:
      - e
    alternatives: []
    note: Kedua opsi menguji isi staging sesudah perubahan lanjutan di working tree.
  - slot: s01
    concept: Add titik menyiapkan semua berkas pada working tree GS-A
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - e
      B:
      - c
    alternatives: []
    note: Terpilih semua berkas di model; tidak ada commit otomatis.
  - slot: s01
    concept: Add satu berkas tidak menyiapkan berkas lain
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s03
      variants: AB
      semantic: kuat
    note: Kedua varian menghitung isi staging sebelum commit pertama.
  - slot: s02
    concept: Snapshot commit berasal dari staging
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - b
      B:
      - c
    alternatives: []
    note: Opsi membandingkan snapshot commit dengan working tree. Lab 1 C05–C06 pada kedua varian membedakan isi staging yang tercatat pertama dari hasil yang baru benar di ujung main.
  - slot: s02
    concept: Commit biasa menelusur ke satu induk sebelumnya
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      B:
      - a
    alternatives: []
    note: Kedua opsi menilai hubungan induk pada graf tanpa merge.
  - slot: s02
    concept: Status mengamati keadaan dan log menelusuri riwayat
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - e
      B:
      - e
    alternatives: []
    note: Setiap opsi membedakan peran pengamatan keadaan dan riwayat.
  - slot: s02
    concept: Commit lama tetap dapat dicapai dari ujung sesuai induknya
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s06
      variants: AB
      semantic: kuat
    note: Kedua varian menghitung leluhur dari main tanpa menyertakan keturunannya.
  - slot: s03
    concept: Branch baru mulai dari ujung aktif tanpa memindahkan HEAD
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - a
      B:
      - b
    alternatives: []
    note: Opsi membedakan saat nama dibuat dari saat HEAD berpindah. Lab 2 C02 dan proyek K1.c02 memeriksa asal fitur yang tercatat, termasuk basis pertama main pada kedua varian lab.
  - slot: s03
    concept: Switch bersih mengaktifkan branch dan memuat snapshot ujungnya
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - c
      B:
      - d
    alternatives: []
    note: Keduanya membedakan pembuatan nama dari aksi perpindahan dan pemuatan versi.
  - slot: s03
    concept: Commit menggerakkan ujung aktif saja
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - b
      B:
      - e
    alternatives: []
    note: Ujung branch lain tetap pada basis setelah commit cabang baru.
  - slot: s03
    concept: GS-A menolak switch saat pohon kerja atau staging kotor
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s09
      variants: AB
      semantic: kuat
    note: Kedua pilihan benar mensyaratkan commit yang sesuai sebelum pindah.
  - slot: s04
    concept: Sumber merge disebut sebagai argumen dan penerima adalah branch aktif
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l1
      B:
      - l2
    alternatives: []
    note: Setiap pasangan menetapkan arah merge dari HEAD menuju sumber yang dinamai.
  - slot: s04
    concept: Fast-forward memindahkan ujung tanpa membuat commit baru
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l2
      B:
      - l4
    alternatives: []
    note: Graf lurus menguji hasil fast-forward dan ketiadaan commit tambahan.
  - slot: s04
    concept: Merge tiga arah bersih mencatat dua induk
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l3
      B:
      - l1
    alternatives: []
    note: Dua jalur dan berkas berbeda mengharuskan gabung dua induk.
  - slot: s04
    concept: Perubahan berbeda pada berkas yang sama dari basis dapat berkonflik
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l4
      B:
      - l3
    alternatives: []
    note: Isi basis, sisi main, dan sisi sumber tidak ada yang sama.
  - slot: s05
    concept: Baca penanda untuk membedakan versi penerima dan sumber
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - b
      B:
      - c
    alternatives: []
    note: Urutan memulai diagnosis dari blok penerima dan sumber yang diberi penanda.
  - slot: s05
    concept: Sunting isi resolusi dan buang penanda sebelum staging
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      B:
      - a
    alternatives: []
    note: Resolusi tanpa marker harus mendahului tahap add.
  - slot: s05
    concept: Rekam resolusi melalui edit, add, lalu commit
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - d
      - a
      - c
      B:
      - a
      - d
      - b
    alternatives: []
    note: Pasangan bertetangga dari tahap edit ke add dan add ke commit bernilai pada kedua varian.
  - slot: s05
    concept: Commit resolusi menghubungkan ujung lama penerima dan sumber
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: lab
      location: act-03.c07
      variants: AB
      semantic: kuat
    - component: project
      location: K1.c05
      variants: '*'
      semantic: kuat
    - component: project
      location: K4.q3
      variants: '*'
      semantic: kuat
    note: Lab 3 C07 dan proyek K1.c05 menguji dua induk, sumber, dan konflik README terhadap basis. Jalur linear dengan isi akhir benar gagal. K4.q3 meminta alasan tentang kedua induk.
  - slot: s06
    concept: Remote merujuk repositori lain dalam konsep Git
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l1
      B:
      - l3
    alternatives: []
    note: Nama rujukan repositori lain dipasangkan dengan remote.
  - slot: s06
    concept: Push berarti mengirim perubahan ke remote
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l2
      B:
      - l1
    alternatives: []
    note: Pasangan menguji arah keluar dari lokal.
  - slot: s06
    concept: Pull berarti mengambil dan mengintegrasikan perubahan dari remote
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l3
      B:
      - l4
    alternatives: []
    note: Kedua pasangan menangkap ambil dan integrasikan.
  - slot: s06
    concept: Keadaan akhir yang dinilai mencakup graf dan snapshot tercatat
    class: inti
    concept_variants: AB
    concept_semantic: kuat
    concept_elements:
      A:
      - l4
      B:
      - l2
    alternatives: []
    note: Pemeriksaan memilih keterjangkauan dan isi snapshot, bukan laporan diri.
  - slot: s06
    concept: Pull request merupakan usulan tanpa perpindahan branch otomatis
    class: pendukung
    concept_variants: ''
    alternatives:
    - component: theory
      location: s18
      variants: AB
      semantic: kuat
    note: Kedua varian harus menjawab nol merge tanpa tindakan penggabungan.
  equivalence:
  - slot: s01
    competency_core: Working tree dan staging
    vA: Draf kartu dan catatan
    vB: Draf label dan catatan
    comparison: Dua berkas dan satu draf berubah setelah add. Keduanya menguji isi staging serta add satu berkas
      atau semua berkas.
    status: PASS
    independent_review: NOT_RUN
  - slot: s02
    competency_core: Snapshot, induk, dan pengamatan
    vA: Commit B setelah A
    vB: Commit L setelah K
    comparison: Keduanya membedakan isi staging dari draf, satu induk, serta peran status dan log. Lab 1 A/B memakai pemeriksaan historis serta akhir dengan bobot yang sama.
    status: PASS
    independent_review: NOT_RUN
  - slot: s03
    competency_core: Penunjuk dan snapshot saat berpindah
    vA: Jalur poster
    vB: Jalur papan
    comparison: Ketiga keputusan branch, switch, dan commit dinilai di masing-masing varian. Lab 2 A/B memeriksa sumber dan basis yang sama serta tepat dua commit fitur.
    status: PASS
    independent_review: NOT_RUN
  - slot: s04
    competency_core: Arah dan jenis merge
    vA: Catatan taman
    vB: Laporan galeri
    comparison: Empat pasangan menilai arah, fast-forward, gabungan bersih bercabang, dan konflik berkas.
    status: PASS
    independent_review: NOT_RUN
  - slot: s05
    competency_core: Urutan resolusi dan pencatatan
    vA: Konflik jadwal
    vB: Konflik lokasi
    comparison: Empat tindakan dengan tiga pasangan bernilai untuk membaca versi, menyiapkan, dan merekam resolusi. Lab 3 A/B memakai syarat dua induk dan konflik README yang sama.
    status: PASS
    independent_review: NOT_RUN
  - slot: s06
    competency_core: Konsep kolaborasi dan bukti keadaan
    vA: Audit arsip
    vB: Audit poster
    comparison: Empat pasangan menguji remote, arah push/pull, serta bukti graf dan isi tercatat. Operasi remote
      hanya konsep.
    status: PASS
    independent_review: NOT_RUN
W16: {concepts: [], equivalence: []}
```
<!-- DATA-CAKUPAN:SELESAI -->

## 4. Ringkasan (dihitung otomatis; jangan disunting tangan)

<!-- RINGKASAN-OTOMATIS:MULAI -->
| Modul | Tugas | Status validator | Konsep wajib (data) | PASS | OPEN | GAP | Kesetaraan PASS/OPEN | Klaim cakupan |
|---|---|---|---|---|---|---|---|---|
| W13 | CB-4.1 | PASS | 35 | 35 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
| W14 | CB-4.2 | PASS | 22 | 22 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
| W15 | CB-4.3 | PASS | 25 | 25 | 0 | 0 | 6/0 | Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner |
| W16 | CB-4.4 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
<!-- RINGKASAN-OTOMATIS:SELESAI -->
