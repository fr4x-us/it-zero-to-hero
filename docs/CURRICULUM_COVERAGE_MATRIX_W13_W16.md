# IT ZERO → HERO — Matriks Cakupan Kompetensi W13–W16 (D-39, QC-13)

Status: **KERANGKA** (INT-02, Issue #54, 2026-12-06). Belum ada modul W13–W16
yang diproduksi; dokumen ini **tidak** mengklaim cakupan apa pun.

Pemilik eksklusif: **Codex** (CB-4a dan CB-4b; keputusan owner K-5). Dokumen ini
dipegang berurutan oleh subtugas CB-4.1–CB-4.4 (W13 → W16) dan tidak pernah diubah agen lain
(MULTI_AGENT_PROTOCOL §11). Matriks W1–W8 tetap di
[CURRICULUM_COVERAGE_MATRIX_W01_W08.md](CURRICULUM_COVERAGE_MATRIX_W01_W08.md).

Catatan K-1: baris W16 (CB-4b) baru boleh diisi setelah W9–W12, W13, dan W15
merged dan diterima owner; validator menolak W16 yang diproduksi lebih awal.

## 1. Kontrak

- Dasar: D-39 HYBRID COMPETENCY COVERAGE, QC-13 a/b
  ([CURRICULUM_TEMPLATES_CB0.md](CURRICULUM_TEMPLATES_CB0.md) §3b), VA-1/VA-2,
  kontrak antarmodul [CURRICULUM_INTERMODULE_CONTRACT.md](CURRICULUM_INTERMODULE_CONTRACT.md) §13.
- **Bukti jalur** (matematis) dihitung validator dari data di bawah:
  (a) satu lokasi wajib yang menilai konsep pada semua varian yang dapat
  dipilih (concept vA+vB, teori vA+vB, lab vA+vB, atau proyek `*`), atau
  (b) bukti berkorelasi VA-2 dalam satu komponen (gabungan varian A dan B).
- **Bukti semantik** ("lokasi benar-benar menilai konsep") adalah penilaian
  penulis, ditandai `semantic: kuat|lemah`, dan dicatat terpisah. Konsep yang
  hanya terbukti dengan lokasi `lemah` berstatus OPEN, bukan PASS.
- Konsep yang hanya disebut di stem, pengecoh pilihan tunggal, baris CE-S5
  yang benar, umpan balik, pelajaran, atau remedial **tidak** dihitung.
- Status modul dari validator: `NOT_PRODUCED`, `PARTIAL`, `FAIL`, `PASS`
  (kontrak §13). Hanya `PASS` yang boleh disebut lolos validator; itu tetap
  bukan review independen atau penerimaan owner.

## 2. Cara mengisi (agen pemilik)

1. Isi blok `DATA-CAKUPAN` untuk modul yang sedang diproduksi saja: satu baris
   per konsep wajib, urutan sama dengan `required_concepts` setiap slot
   concept, dan satu entri register kesetaraan per slot s01–s06.
2. Jalankan `python3 docs/validation/build_matrix_w09_w16.py --write`, lalu
   `python3 docs/validation/check_w09_w16.py --require NN` (harus `PASS`).
3. Jangan mengisi data untuk modul yang belum diproduksi (validator menolak
   klaim palsu).

Skema satu baris konsep:

```yaml
- slot: s01                      # slot concept
  concept: "teks persis dari required_concepts"
  class: inti                    # inti | pendukung
  concept_variants: AB           # AB | A | B | '' (tidak dinilai langsung di slot concept)
  alternatives:                  # lokasi wajib lain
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
W13: {concepts: [], equivalence: []}
W14: {concepts: [], equivalence: []}
W15: {concepts: [], equivalence: []}
W16: {concepts: [], equivalence: []}
```
<!-- DATA-CAKUPAN:SELESAI -->

## 4. Ringkasan (dihitung otomatis; jangan disunting tangan)

<!-- RINGKASAN-OTOMATIS:MULAI -->
| Modul | Tugas | Status validator | Konsep wajib (data) | PASS | OPEN | GAP | Kesetaraan PASS/OPEN | Klaim cakupan |
|---|---|---|---|---|---|---|---|---|
| W13 | CB-4.1 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
| W14 | CB-4.2 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
| W15 | CB-4.3 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
| W16 | CB-4.4 | NOT_PRODUCED | — | — | — | — | — | Tidak ada (modul belum diproduksi) |
<!-- RINGKASAN-OTOMATIS:SELESAI -->
