# IT ZERO → HERO — Peta Proyek (navigasi)

**Indeks navigasi, bukan sumber kebijakan.** Bila isi peta ini berbeda dari
dokumen yang dirujuk, dokumen yang dirujuk yang berlaku. Urutan prioritas
sumber ada di §2. Path diperiksa terhadap `git ls-files` (CB-0.5, 2026-11-24).

## 1. Fase saat ini dan titik masuk

| Item | Nilai | Sumber |
|---|---|---|
| Fase | PERSIAPAN (dokumentasi perencanaan + kurikulum). Implementasi **tidak diizinkan** | [`CLAUDE.md`](../CLAUDE.md) |
| Titik masuk sesi | [`AGENTS.md`](../AGENTS.md) (semua agen) → [`HANDOFF_STATE.md`](HANDOFF_STATE.md) — §Checkpoint aktif dan §Antrean multi-agent | [`MULTI_AGENT_PROTOCOL.md`](MULTI_AGENT_PROTOCOL.md) |
| Gerbang | PLANNING CLEAR: NO · IMPLEMENTATION VERIFIED: NO · D-10 NOT AUTHORIZED · D-11 DEFERRED | [`BATCH_01_10_UNFINISHED_AUDIT.md`](BATCH_01_10_UNFINISHED_AUDIT.md) §23 (status aktif; §19–§22 historis) |

## 2. Prioritas sumber (bila bertentangan)

1. Instruksi owner terbaru dalam percakapan (dalam lingkup otorisasi).
2. [`BLUEPRINT_LOCKED.md`](BLUEPRINT_LOCKED.md) — keputusan produk terkunci.
3. [`CLAUDE.md`](../CLAUDE.md) dan [`GITHUB_BRIDGE.md`](GITHUB_BRIDGE.md) §5 — aturan kerja dan merge.
4. Keputusan owner: [`DECISIONS_LOG.md`](DECISIONS_LOG.md) ↔ [`OWNER_DECISION_CHECKLIST.md`](OWNER_DECISION_CHECKLIST.md) (kolom "Keputusan final").
5. Spesifikasi dan decision sheet (bagian yang diputuskan).
6. Register audit dan roadmap (status).
7. Dokumen alur kerja agen (`AGENTS.md`, peta ini, GITHUB_BRIDGE selain §5, MULTI_AGENT_PROTOCOL, protokol token, registry skill).
8. Instruksi skill eksternal di `.claude/skills/` — **selalu kalah** dari 1–7 (TE-11).

## 3. Dokumen otoritatif dan tanggung jawabnya

| Dokumen | Tanggung jawab |
|---|---|
| [`BLUEPRINT_LOCKED.md`](BLUEPRINT_LOCKED.md) | Produk terkunci (tidak diubah) |
| [`TECHNICAL_DECISIONS_BATCH_02.md`](TECHNICAL_DECISIONS_BATCH_02.md), [`../PLANNING_COMPLETION_BATCH.md`](../PLANNING_COMPLETION_BATCH.md) | Salinan verbatim historis (tidak diubah) |
| [`DECISIONS_LOG.md`](DECISIONS_LOG.md) | Indeks keputusan D-01–D-39, W01-ACC–W08-ACC, PR #28 ACC/O-1/O-2, MA-02, I54:K-1–K-5 + R-A (Issue #54), otorisasi dan penerimaan tugas MA/INT |
| [`OWNER_DECISION_CHECKLIST.md`](OWNER_DECISION_CHECKLIST.md) | Pertanyaan owner, rekomendasi, keputusan final |
| [`BATCH_01_10_UNFINISHED_AUDIT.md`](BATCH_01_10_UNFINISHED_AUDIT.md) | Register UW-01–UW-56; jumlah status (bagian terakhir = berlaku) |
| [`PLANNING_ROADMAP.md`](PLANNING_ROADMAP.md) | Jalur P/M/G/V, AC per butir, pertanyaan roadmap |
| [`HANDOFF_STATE.md`](HANDOFF_STATE.md) | Riwayat PR, blocker, checkpoint aktif, antrean multi-agent, status gate MA-G01–MA-G10, langkah berikutnya (diperbarui lewat integrasi) |
| [`AGENTS.md`](../AGENTS.md) | Titik masuk lintas AI (urutan baca; tanpa aturan sendiri) |
| [`GITHUB_BRIDGE.md`](GITHUB_BRIDGE.md) | V2: peran owner/ChatGPT/Claude/Codex (wajib) dan Gemini (reviewer opsional), alur tugas, NO AUTO-MERGE dan kalimat otorisasi untuk semua agen |
| [`MULTI_AGENT_PROTOCOL.md`](MULTI_AGENT_PROTOCOL.md) | Otorisasi, reservasi lingkup (termasuk MA-R7 kredensial bersama, MA-02), dan status tugas, antrean, dependensi, kepemilikan berkas dan branch, checkpoint persisten, handoff dan pemulihan, konflik, integrasi dan finalisasi setelah merge (§8.4), gate MA-G01–MA-G10 dan gerbang aktivasi CB-3/CB-4, skenario validasi, produksi kurikulum paralel CB-3/CB-4 (§12, MA-P1–MA-P10) |
| [`QUALITY_GATES.md`](QUALITY_GATES.md) | Gerbang mutu dan bukti (EV) |
| [`CROSS_SPEC_CONSISTENCY_REVIEW.md`](CROSS_SPEC_CONSISTENCY_REVIEW.md) | Ketegangan lintas spesifikasi (XS-C*) |
| [`AGENT_SKILL_REGISTRY.md`](AGENT_SKILL_REGISTRY.md) | Skill agen: asal, versi, status aktivasi, rollback |
| [`AGENT_TOKEN_EFFICIENCY_PROTOCOL.md`](AGENT_TOKEN_EFFICIENCY_PROTOCOL.md) | TE-01–TE-14 (TE-04: satu tugas aktif per agen, lingkup eksklusif), routing skill, kontrak checkpoint |

## 4. Kurikulum

| Path | Isi |
|---|---|
| [`CURRICULUM_OFFLINE_LAB_SPEC.md`](CURRICULUM_OFFLINE_LAB_SPEC.md) | Spesifikasi kurikulum 16 minggu (CU-1–CU-11) |
| [`CURRICULUM_CONTENT_DECISION_SHEETS.md`](CURRICULUM_CONTENT_DECISION_SHEETS.md) | CU-3, CU-5 (VA-1–VA-6, VA-4a atomik O-2), CU-7, CU2-O3, CU-11 (D-30–D-32) |
| [`CURRICULUM_TEMPLATES_CB0.md`](CURRICULUM_TEMPLATES_CB0.md) | Standar produksi CB-0: TPL-01–TPL-20, §1a visibilitas, §3a field, §3b QC-01–QC-13 (QC-13 = bukti cakupan D-39), TPL-01a status penerimaan |
| [`CURRICULUM_PRODUCTION_PLAN.md`](CURRICULUM_PRODUCTION_PLAN.md) | Matriks 64 komponen, kemajuan produksi, batch CB-3/CB-4a/CB-4b |
| [`CURRICULUM_INTERMODULE_CONTRACT.md`](CURRICULUM_INTERMODULE_CONTRACT.md) | Kontrak antarmodul W9–W16 KA-01–KA-10 (subset Python per minggu, I/O lab Python + R-A, test fungsi, SQL, Git GS-A, jembatan notasi/Boolean, error, glosarium, antarmuka capstone), status validator §13, format pemeriksaan Lampiran A (INT-02) |
| [`CURRICULUM_COVERAGE_MATRIX_W01_W08.md`](CURRICULUM_COVERAGE_MATRIX_W01_W08.md) | Matriks cakupan konsep wajib D-39 (QC-13) W1–W8 dan register kesetaraan 48 slot (dibuat generator; hasil penulis, belum diverifikasi independen) |
| [`CURRICULUM_COVERAGE_MATRIX_W09_W12.md`](CURRICULUM_COVERAGE_MATRIX_W09_W12.md), [`CURRICULUM_COVERAGE_MATRIX_W13_W16.md`](CURRICULUM_COVERAGE_MATRIX_W13_W16.md) | Kerangka matriks cakupan W9–W12 (milik Claude, CB-3) dan W13–W16 (milik Codex, CB-4) (I54:K-5); belum ada klaim cakupan |
| [`validation/README.md`](validation/README.md) | Paket validasi **dokumentasi** yang dapat direproduksi (NB-5, BN-6/B01/BX, kunci, cakupan, TPL-01a, integritas dokumen, provenance snapshot bersih, jangkar penerimaan `validation/trust/`) dan pemeriksa W9–W16 (INT-02: `check_w09_w16.py` status NOT_PRODUCED/PARTIAL/FAIL/PASS, CPython/SQLite desktop untuk kunci dan fixture — bukan runtime Android); bukan evaluator produksi |
| `curriculum/mod-w02/`, `mod-w03/`, `mod-w04/` | W2 OS & berkas, W3 jaringan, W4 keamanan siber (CB-1; diterima owner W02-ACC–W04-ACC secara **historis**; varian revisi diterima pada versi review (PR #28 ACC) — blok `acceptance` di `module.yaml`). Struktur sama dengan W1, tanpa `project/evidence/` (enumerasi dicatat di `rubric.yaml` → `solution_analysis`) |
| `curriculum/mod-w05/`–`mod-w08/` | W5 dasar matematika, W6 biner & Boolean, W7 berpikir komputasional, W8 algoritma & flowchart (CB-2; diterima owner W05-ACC–W08-ACC dengan batas review terarah diungkapkan). Struktur sama dengan W2–W4 |
| `curriculum/mod-w01/` | Modul acuan W1 (W01-ACC, historis; 1 varian revisi diterima PR #28 ACC): `module.yaml`, `lessons/les-01..04.md`, `theory/blueprint.yaml` + `theory/items/s01..s20.yaml`, `concept/items/s01..s06.yaml`, `lab/act-01..03/{spec.md,checks.yaml}`, `project/{spec.md,rubric.yaml,evidence/catalog_enumeration.csv}`, `remedial/remedial.md`, `review.md` |

## 5. Spesifikasi penilaian

| Dokumen | Cakupan |
|---|---|
| [`ASSESSMENT_STATE_MACHINE_SPEC.md`](ASSESSMENT_STATE_MACHINE_SPEC.md) | State attempt, persistensi |
| [`ASSESSMENT_FLOW_DECISION_SHEETS.md`](ASSESSMENT_FLOW_DECISION_SHEETS.md) | Teori, pengumpulan, unlock, remedial, autosave (D-26, D-27) |
| [`CU2_ASSESSMENT_STRUCTURE_DECISION_SHEET.md`](CU2_ASSESSMENT_STRUCTURE_DECISION_SHEET.md) | Empat komponen per modul (D-13) |
| [`NUMERIC_PRECISION_DECISION_SHEET.md`](NUMERIC_PRECISION_DECISION_SHEET.md) | Aritmetika integer NP (D-12) |
| [`OP4_CONCEPT_EXPLANATION_DECISION_SHEET.md`](OP4_CONCEPT_EXPLANATION_DECISION_SHEET.md) | Concept (D-23) |
| [`CU6_LAB_SCORING_DECISION_SHEET.md`](CU6_LAB_SCORING_DECISION_SHEET.md) | Lab (D-24, D-35, D-36, D-38) |
| [`PROJECT_RUBRIC_DECISION_SHEETS.md`](PROJECT_RUBRIC_DECISION_SHEETS.md) | Rubrik mini-project MR-A, capstone (D-33) |
| [`CU10_ANSWER_KEY_RISK_DECISION_SHEET.md`](CU10_ANSWER_KEY_RISK_DECISION_SHEET.md) | Kunci jawaban offline (D-34) |
| [`XP_PROGRESS_DECISION_SHEET.md`](XP_PROGRESS_DECISION_SHEET.md) | XP, level, streak, XV-1–XV-14 (D-28, D-29, D-37) |

Spesifikasi lain (bukan penilaian): backup ([`ENCRYPTED_BACKUP_RESTORE_SPEC.md`](ENCRYPTED_BACKUP_RESTORE_SPEC.md),
[`OD1_BACKUP_CRYPTO_DECISION_SHEET.md`](OD1_BACKUP_CRYPTO_DECISION_SHEET.md), [`OD2_BACKUP_INTEGRITY_DECISION_SHEET.md`](OD2_BACKUP_INTEGRITY_DECISION_SHEET.md)),
kalender ([`JAPAN_CALENDAR_HOLIDAY_SPEC.md`](JAPAN_CALENDAR_HOLIDAY_SPEC.md)), UI ([`UI_ACCESSIBILITY_VISUAL_SPEC.md`](UI_ACCESSIBILITY_VISUAL_SPEC.md),
[`ACCESSIBILITY_COLOR_DECISION_SHEET.md`](ACCESSIBILITY_COLOR_DECISION_SHEET.md)), toolchain ([`ANDROID_TOOLCHAIN_DECISION_SHEET.md`](ANDROID_TOOLCHAIN_DECISION_SHEET.md),
[`ENVIRONMENT.md`](ENVIRONMENT.md)), Python offline ([`PYTHON_OFFLINE_FEASIBILITY_PLAN.md`](PYTHON_OFFLINE_FEASIBILITY_PLAN.md)).
Riwayat: [`PLANNING_HISTORY.md`](PLANNING_HISTORY.md), [`FINAL_PLANNING_READINESS_REVIEW.md`](FINAL_PLANNING_READINESS_REVIEW.md),
[`UW43_PATH_CONSISTENCY_DECISION_SHEET.md`](UW43_PATH_CONSISTENCY_DECISION_SHEET.md).

## 6. Alur review dan merge

Reservasi lingkup (Issue owner) → otorisasi tugas (task ID) → satu branch
(draft PR = checkpoint) → PR siap review → laporan → **STOP** →
review ChatGPT (Gemini opsional bila owner meminta) → owner mengirim "PR #X telah
direview ChatGPT dan disetujui untuk merge." → agen yang diminta
memverifikasi nomor, status, SHA head, `mergeable_state`, checks → merge PR
itu saja ([`GITHUB_BRIDGE.md`](GITHUB_BRIDGE.md) §5). Templat PR:
[`.github/pull_request_template.md`](../.github/pull_request_template.md).

## 7. Rute navigasi per jenis tugas

Kolom: **Awal** = dibaca pertama · **Bersyarat** = hanya bila relevan ·
**Biasanya tidak perlu** · **Perluas bila** · **Keluaran** · **Berhenti bila**.
Semua rute dimulai dari `CLAUDE.md` + peta ini (TE-01).

| ID | Tugas | Awal | Bersyarat | Biasanya tidak perlu | Perluas bila | Keluaran | Berhenti bila |
|---|---|---|---|---|---|---|---|
| R-01 | Pemulihan sesi | `HANDOFF_STATE.md` §Checkpoint aktif; checkpoint tugas (draft PR atau commit `Checkpoint MA:`, MULTI_AGENT_PROTOCOL §6–§7); `git status`, `git log -3` | Dokumen di kolom "Berkas relevan" checkpoint | Decision sheet yang tidak disebut checkpoint | Checkpoint tidak cocok dengan `git log`/PR | Melanjutkan dari "Aksi berikutnya" | Aksi berikutnya = "tidak ada"/menunggu owner |
| R-02 | Produksi kurikulum modul (W1–W8 diterima (W1–W4 historis + 21 varian revisi diterima PR #28 ACC; W5–W8 W05-ACC–W08-ACC, batas review terarah); W9–W16 butuh otorisasi per subtugas) | `CURRICULUM_TEMPLATES_CB0.md`; `CURRICULUM_PRODUCTION_PLAN.md` (baris modul); `curriculum/mod-w01/` (acuan); W9–W16: `CURRICULUM_INTERMODULE_CONTRACT.md` + MULTI_AGENT_PROTOCOL §12 | `CURRICULUM_OFFLINE_LAB_SPEC.md` (topik minggu); decision sheet komponen; matriks cakupan batch milik agen (I54:K-5) | Backup, kalender, UI, toolchain | Modul kode (W9–W12, W16): + `CU6_LAB_SCORING_DECISION_SHEET.md`, `PYTHON_OFFLINE_FEASIBILITY_PLAN.md` | Berkas di `curriculum/mod-wNN/` + `review.md`; W9–W16: `check_w09_w16.py --require NN` = PASS | Tidak ada otorisasi produksi; konflik dengan keputusan terkunci atau kontrak antarmodul |
| R-03 | Desain penilaian | Decision sheet komponen (§5); CB-0 §3a/§3b | `NUMERIC_PRECISION_DECISION_SHEET.md`; `ASSESSMENT_STATE_MACHINE_SPEC.md` | Kurikulum modul lain | Perubahan memengaruhi XP/restore | Spesifikasi/butir + bukti maksimum dapat dicapai | Perlu keputusan owner baru |
| R-04 | Spesifikasi lab | `CU6_LAB_SCORING_DECISION_SHEET.md`; CB-0 TPL lab + §1a | `curriculum/mod-w01/lab/` (pola) | Rubrik proyek | Lab kode (runtime NOT VERIFIED) | `spec.md` + `checks.yaml` | Butuh runtime/pengukuran (D-10) |
| R-05 | Rubrik proyek | `PROJECT_RUBRIC_DECISION_SHEETS.md`; CB-0 TPL proyek | `curriculum/mod-w01/project/` (pola) | Lab, teori | Capstone W16 | `spec.md` + `rubric.yaml` (+ bukti enumerasi bila ada) | Rubrik butuh kebijakan baru |
| R-06 | Revisi PR (temuan review) | Temuan review; `git diff main...HEAD --stat`; berkas yang disebut temuan | Dokumen yang terdampak silang | Berkas tak berubah dan tak disebut | Temuan menyentuh angka/maksimum/kontrak → regresi penuh komponen | Revisi di PR yang sama + bukti per temuan | Temuan bertentangan dengan keputusan owner → tanyakan |
| R-07 | Konflik spesifikasi | `CROSS_SPEC_CONSISTENCY_REVIEW.md`; dua dokumen yang bertentangan | `DECISIONS_LOG.md` | Kurikulum | Konflik menyentuh dokumen terkunci | Entri XS-C* + usulan pertanyaan owner | Penyelesaian butuh keputusan owner |
| R-08 | Keputusan owner | `OWNER_DECISION_CHECKLIST.md`; `DECISIONS_LOG.md` | Decision sheet terkait | Konten kurikulum | Keputusan mengubah status UW | Baris keputusan + sinkronisasi (sheet, roadmap, audit, handoff) | Teks owner ambigu → tanyakan; jangan memutuskan sendiri |
| R-09 | Pembaruan audit | `BATCH_01_10_UNFINISHED_AUDIT.md` bagian terakhir; `PLANNING_ROADMAP.md` §2 | AC butir di roadmap | Kurikulum | Jumlah tidak cocok → hitung ulang dari tabel §2 roadmap | Bagian audit baru + jumlah dihitung ulang | AC tidak terpenuhi → jangan tandai COMPLETE |
| R-10 | Handoff / integrasi | `HANDOFF_STATE.md`; `git log`; PR terbuka; checkpoint tugas (draft PR / commit `Checkpoint MA:`); MULTI_AGENT_PROTOCOL §6–§8 | `DECISIONS_LOG.md` | Isi spesifikasi | Tugas berpindah agen; berkas bersama perlu diubah | Checkpoint tugas di draft PR/commit; checkpoint proyek + antrean hanya lewat tugas `INT`/`MA` yang diotorisasi owner | Setelah PR siap → STOP |

Kondisi yang selalu memicu inspeksi lebih luas: kontradiksi antardokumen,
berkas berubah sejak dibaca, angka/maksimum/jumlah status tidak cocok, atau
instruksi owner yang menyentuh keputusan terkunci.
