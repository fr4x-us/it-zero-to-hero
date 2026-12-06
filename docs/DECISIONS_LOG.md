# IT ZERO → HERO — Log Sumber Keputusan

Status: PERSIAPAN. Implementasi aplikasi belum diizinkan.

Dokumen ini hanya **menunjuk** ke sumber keputusan per batch. Isi keputusan
tetap berada di dokumen sumbernya. Dokumen ini tidak menambah, mengubah,
atau menggantikan [`BLUEPRINT_LOCKED.md`](BLUEPRINT_LOCKED.md) dan
[`CLAUDE.md`](../CLAUDE.md).

| Status sumber | Arti |
|---|---|
| AVAILABLE | Dokumen ada di `main`. |
| PENDING SOURCE | Dokumen disebut owner tetapi belum ada di repositori; isinya tidak boleh dibuat ulang dari ingatan atau dugaan. |

## Daftar batch

| Batch | Dokumen sumber | Status sumber | Status persetujuan | Catatan |
|---|---|---|---|---|
| Baseline | [`BLUEPRINT_LOCKED.md`](BLUEPRINT_LOCKED.md), [`CLAUDE.md`](../CLAUDE.md) | AVAILABLE | LOCKED | Sumber tertinggi. |
| Inventaris | [`PLANNING_HISTORY.md`](PLANNING_HISTORY.md) | AVAILABLE | Di-merge (PR #4) | Snapshot berbasis repo per `260800d`. |
| Batch 01 | [`PLANNING_COMPLETION_BATCH.md`](../PLANNING_COMPLETION_BATCH.md) | AVAILABLE (di root repo, bukan `docs/`) | **OWNER-APPROVED WITH CONDITIONS** (D-01, 2026-11-23): M-01–M-19 disetujui; detail OPEN/PARTIAL tercatat di §7 dokumen | Matriks §2 historis; §7.1 berlaku. Merge PR #5 sendiri bukan persetujuan. |
| Batch 02 | [`TECHNICAL_DECISIONS_BATCH_02.md`](TECHNICAL_DECISIONS_BATCH_02.md) | AVAILABLE | OWNER-APPROVED (header dokumen, TD:3) | Disalin tanpa perubahan dari lampiran owner (SHA-256 `0a27420e…a980b`). |

## Keputusan owner D-01–D-38 (2026-11-23 / 2026-11-24)

Sumber: [OWNER_DECISION_CHECKLIST.md](OWNER_DECISION_CHECKLIST.md) (kolom
"Keputusan final"). Status Batch 02 di bawah tetap dicatat apa adanya;
tabel ini menunjukkan keputusan owner yang lebih baru.

| ID | Status | Ringkasan | Menyelesaikan / memperbarui | Masih OPEN / NOT VERIFIED |
|---|---|---|---|---|
| D-01 | APPROVED (PR #18) | M-01–M-19 disetujui dengan ketentuan | B-3, K-3 | Detail per M (`PLANNING_COMPLETION_BATCH.md` §7.1) |
| D-02 | OWNER APPROVED | DataStore untuk preferensi aplikasi; Room sumber kebenaran data akademik | K-1 / B-7 (DataStore kini keputusan owner, bukan klaim blueprint) | Versi DataStore |
| D-03 | OWNER APPROVED | Restore BKP:M-2 default; BKP:M-1 eksplisit + peringatan + konfirmasi + snapshot pra-restore; tanpa auto-merge | OD-3; konflik BL:63–64 vs B01 M-16 | Retensi snapshot, batas penyimpanan, detail rollback, parameter kripto (OD-1, OD-8) |
| D-04 | OWNER APPROVED | Skor terbaik per komponen; kelulusan per modul (≥ 80 dan tiap komponen ≥ 75, tanpa pembulatan); unlock linear; program = 16 modul lulus + capstone | OP-2; OP-1 sebagian (tingkat modul) | Agregasi numerik tingkat program, representasi angka (OP-3), rubrik capstone (CU-9), implikasi komponen per modul (CU-2) |
| D-05 | OWNER APPROVED | minSdk 29 | B-9, OD-10; usulan 24 dan rekomendasi 26 SUPERSEDED | — |
| D-06 | OWNER APPROVED (provisional) | Baseline toolchain sementara | O-01 (arah) | Cek ulang sebelum scaffold; verifikasi CI setelah izin implementasi; versi DataStore |
| D-07 | OWNER APPROVED | BKP:AB-1: Auto Backup dinonaktifkan | O-07, OD-4 | Perilaku transfer antarperangkat (NOT VERIFIED) |
| D-08 | OWNER APPROVED | `INTERNET` diizinkan untuk fitur opsional; lab Python tanpa jaringan | O-02 | Isolasi jaringan lab (PY:F-09 NOT VERIFIED) |
| D-09 | OWNER APPROVED | JUnit, kotlinx-coroutines-test, Compose UI Test, Robolectric | O-16 (baseline) | Alat screenshot (milestone UI); verifikasi terhadap D-06 |
| D-10 | PLANNING APPROVED; EXECUTION NOT AUTHORIZED | Ambang PY:F-01–F-15 disetujui sebagai rencana | Batas uji O-04 | Izin eksekusi; runtime; PY:F-01–F-15 NOT VERIFIED |
| D-11 | DEFERRED; NOT AUTHORIZED | Implementasi ditunda sampai perencanaan selesai dan izin baru | — | Izin implementasi |
| D-12 | OWNER APPROVED (2026-11-24) | UW-22: NP-4; `max ≤ 10.000`; tie = attempt paling awal; tampilan 2 desimal dibulatkan ke bawah + status eksplisit | UW-22, OP-3 | OP-4, CU-6, alokasi poin; verifikasi implementasi (UW-56) |
| D-13 | OWNER APPROVED (2026-11-24) | CU-2: keempat komponen di semua 16 modul; capstone = mini-project modul 16 dengan rubrik khusus; aktivitas digabung dengan menjumlah poin | CU-2 (bagian UW-36), CU-9 sebagian | Rubrik rinci, alokasi poin dan jam |
| D-14 | OWNER APPROVED (2026-11-24) | UO-1: pasangan kontras sesuai ACC §4; `#000000` untuk teks kecil di atas ungu; turunan aksesibel diizinkan; teks putih di atas ungu hanya teks besar | UO-1 (UW-17) | Verifikasi perangkat (UW-56) |
| D-15 | OWNER APPROVED (2026-11-24) | UO-2: DM-1 tema terang saja, Force Dark otomatis nonaktif; dynamic color nonaktif | UO-2 (UW-18) | Perilaku perangkat NOT VERIFIED (UW-56) |
| D-16 | OWNER APPROVED (2026-11-24), bersyarat verifikasi teknis | OD-1: AES-256-GCM; Argon2id (BC, bersyarat) + cadangan PBKDF2 ≥ 600.000; minimum 19 MiB/t=2/p=1; envelope OD1 §5; H-1–H-7, KV-1–KV-8; restore produksi nonaktif sampai batas maksimum disetujui dan terverifikasi | OD-1 (keputusan) | Parameter final dan batas maksimum lewat pengukuran yang diizinkan; CT-1–CT-12 NOT VERIFIED (UW-15) |
| D-17 | OWNER APPROVED (2026-11-24) | OD-2: I-1 + risiko residual diterima; penanda asal-usul + log restore persisten (informatif); tanpa I-2 dan I-3 di V1; rapor = catatan belajar mandiri | OD-2, UW-16 | Retensi/penyimpanan log restore (UW-33) |
| D-18 | OWNER APPROVED (2026-11-24) | UW-43 Opsi B: file Batch 01 tetap di root; erratum TD:5 | UW-43, K-2 | — |
| D-19 | OWNER APPROVED (2026-11-24) | Tanpa skor numerik/rata-rata/ambang tingkat program; program = 16 modul lulus + capstone memenuhi rubrik | UW-11 | Rubrik capstone (CU-9) |
| D-20 | OWNER APPROVED (2026-11-24) | Klasifikasi P/M/G/V diadopsi; UW-02/UW-10 gerbang setelah PLANNING CLEAR; PLANNING CLEAR tidak mengizinkan implementasi | PL-Q1 | — |
| D-21 | OWNER APPROVED (2026-11-24) | Kurikulum lengkap (64 komponen) wajib sebelum PLANNING CLEAR | PL-Q2 | UW-37 |
| D-22 | OWNER APPROVED (2026-11-24) | UW-21, UW-38, UW-40 ditunda ke milestone; AC tetap; bukan penyelesaian | PL-Q3 | Ketiga butir |
| D-23 | OWNER APPROVED (2026-11-24) | OP-4: CE-B; CE-S1–CE-S5, CE-S3a–S3c; CE-C ditolak; CE-D refleksi tanpa skor; CE-K1–CE-K4; CE-V1–CE-V6; malformed ≠ kegagalan infrastruktur/konten (CE-V7) | OP-4 (OP-4-Q1–Q5) | UW-26 tetap OPEN sampai bank soal 16 modul ada |
| D-24 | OWNER APPROVED (2026-11-24) | CU-6: LW-B, LR-A, RA-1, TB-B (TB-A cadangan bersyarat), EB-1–EB-5, LA-1–LA-4, IE-1–IE-5; 3.000 ms kode pelajar per latihan; D-10 tetap | CU-6 (CU-6-Q1–Q6) | Klarifikasi LX-1–LX-9 (CU-6-Q7–Q12); runtime NOT VERIFIED; UW-36 tetap BLOCKED |
| D-25 | OWNER APPROVED (2026-11-24) | RM-Q1(a–d): UW-15 di jalur V (AC tetap); OD-11–OD-14 di UW-33 bersama OD-5–OD-9; CU2-O3 dan CU2-O4 di UW-36; izin pengukuran kripto = prasyarat UW-15 | RM-Q1 | Tidak ada pengukuran/benchmark/prototipe/implementasi yang diizinkan |
| D-26 | OWNER APPROVED (2026-11-24) | OP-5: TQ-B, TF-1–TF-5, TP-B, 40/40/20, rumus durasi A.4 (10–45 menit), EX-1–EX-13, TA-B (×1,5, maks. 68) + TA-1–TA-4, FB-A, DL-1–DL-9 + SF-A | OP-5-Q1–Q8; UW-27 | OP-6 (UW-28) |
| D-27 | OWNER APPROVED (2026-11-24) | OP-7 SB-A + SB-1–SB-12; OP-9 UL-1–UL-10, PV-A, RV-A; OP-10 RE-A, PI-A; OP-11 AS-B | OP-7-Q1, OP-9-Q1, OP-10-Q1–Q2, OP-11-Q1; UW-29, UW-31, UW-32 | — |
| D-28 | OWNER APPROVED (2026-11-24) | OP-8/CU-4: XI-1–XI-9, XE-B + XE-1–XE-6, UG-A, jumlah XP, level `50·n·(n−1)`, ST-C + SK-1–SK-6, XA-1–XA-3, XL-1–XL-3, milestone | OP-8-Q1–Q7; UW-30 | — |
| D-29 | OWNER APPROVED (2026-11-24) | OD-15: XV-1–XV-6 + RX-A (restore ditolak bila ledger tidak valid) | OD-15-Q1; UW-33 (sebagian) | OD-15-Q2 (XV-7–XV-14); OD-5–OD-9, OD-11–OD-14 |
| D-30 | OWNER APPROVED (2026-11-24) | CU-3 CF-A + UP-A; CU-5 VR-B, MPV-A, VA-1–VA-6; CU2-O5 (6 soal concept, 3 aktivitas lab per modul) | CU-3-Q1–Q2, CU-5-Q1–Q2, CU2-O5-Q1; UW-36 | — |
| D-31 | OWNER APPROVED (2026-11-24) | CU-7: SQ-1–SQ-9, HV-A/HT-1–HT-5, GS-A/GT-1–GT-4 | CU-7-Q1–Q3; UW-36 | Mekanisme eksekusi NOT VERIFIED |
| D-32 | OWNER APPROVED (2026-11-24) | CU2-O3 HA-A (128 jam); CU-11 PB-A revisi | CU2-O3-Q1, CU-11-Q1; UW-36 | — |
| D-33 | OWNER APPROVED (2026-11-24) | CU2-O4 MR-A + MR-1–MR-8; CU-9 tema, deliverable, skema SQL, CR-1–CR-6, MC-1–MC-4, CG-B, CP-1–CP-6 | CU2-O4-Q1–Q2, CU-9-Q1–Q4; UW-36 | — |
| D-34 | OWNER APPROVED (2026-11-24) | CU-10: terima risiko, AK-A | CU-10-Q1–Q2; UW-25 | — |
| D-35 | OWNER APPROVED (2026-11-24) | CU-6 LX-1–LX-9: TB-B utama, TB-A cadangan dengan otorisasi, tanpa klaim kesetaraan | CU-6-Q7–Q12 | Nilai batas agregat (UW-12); umpan balik test tersembunyi → D-36 |
| D-36 | OWNER APPROVED (2026-11-24) | CU-6-Q13 HF-A: umpan balik test tersembunyi = kode hasil + deskripsi kasus dari penyusun; tanpa input mentah, output diharapkan, atau output pelajar | CU-6-Q13; bagian CU-6 di UW-36 | Nilai batas agregat LX-2 (pengukuran, UW-12); verifikasi implementasi |
| D-37 | OWNER APPROVED (2026-11-24) | OD-15-Q2: XV-7–XV-14 dengan RX-A | OD-15-Q2; UW-33 (sebagian) | OD-5–OD-9, OD-11–OD-14; verifikasi implementasi |
| D-38 | OWNER APPROVED (2026-11-24) | RM-Q2: nilai angka batas agregat eksekusi lab (LX-2) dicatat sebagai **keluaran verifikasi UW-12 (jalur V)** | RM-Q2; UW-36 → COMPLETE (AC kebijakan CU terpenuhi) | Pengukuran angka LX-2 (UW-12, belum diizinkan; D-10) |
| D-39 | OWNER APPROVED (2026-11-25) | PR28-06 opsi C **HYBRID COMPETENCY COVERAGE** (melengkapi D-23, TPL-13, VA-1): (1) setiap varian dalam satu slot menilai kompetensi inti yang sama; (2) varian setara kesulitan, bobot skor, dan perkiraan waktu; (3) setiap konsep wajib dinilai di setiap jalur penilaian pelajar yang sah; (4) konsep wajib boleh dinilai di komponen wajib teori, lab, proyek, dan concept; (5) cakupan seluruh bank soal saja tidak cukup; (6) pemilihan varian remedial mempertahankan cakupan wajib; (7) latihan opsional, bacaan, dan refleksi tanpa skor tidak dihitung sebagai cakupan; (8) D-04 dan bobot komponen tetap; (9) tanpa ambang lulus baru per konsep; (10) konsep wajib tidak didefinisikan ulang atau dihapus hanya agar lolos | PR28-06 (cakupan `required_concepts`) | Audit W1–W8 dan koreksi: [CURRICULUM_COVERAGE_MATRIX_W01_W08.md](CURRICULUM_COVERAGE_MATRIX_W01_W08.md); butir W1–W4 yang diubah perlu review delta independen; klasifikasi inti/pendukung disusun penyusun dari teks LO |

Status Batch 02 "Tetap OPEN" yang terdampak: O-01 → provisional (D-06);
O-02 → diputuskan (D-08); O-07 → diputuskan (D-07); O-16 → baseline
diputuskan (D-09). O-04, O-06, O-08, O-09, O-10, O-11 tetap OPEN.

## Dokumen batch (spesifikasi, bukan sumber keputusan)

Dokumen berikut menjabarkan kriteria dan usulan. Isinya **bukan**
keputusan kecuali butir yang berlabel APPROVED dengan rujukan ke
blueprint atau Batch 02.

| Batch | Dokumen | PR | Topik OPEN utama |
|---|---|---|---|
| 03 | [PYTHON_OFFLINE_FEASIBILITY_PLAN.md](PYTHON_OFFLINE_FEASIBILITY_PLAN.md) | #8 | O-04 |
| 04 | [ANDROID_TOOLCHAIN_DECISION_SHEET.md](ANDROID_TOOLCHAIN_DECISION_SHEET.md) | #9 | O-01, minSdk |
| 05 | [ASSESSMENT_STATE_MACHINE_SPEC.md](ASSESSMENT_STATE_MACHINE_SPEC.md) | #10 | OP-1–OP-12 |
| 06 | [ENCRYPTED_BACKUP_RESTORE_SPEC.md](ENCRYPTED_BACKUP_RESTORE_SPEC.md) | #11 | OD-1–OD-10 (O-06, O-07); OD-11–OD-14 ditambah di #23 (sisa perencanaan OD-1) |
| 07 | [JAPAN_CALENDAR_HOLIDAY_SPEC.md](JAPAN_CALENDAR_HOLIDAY_SPEC.md) | #12 | CO-1–CO-7 (O-05) |
| 08 | [UI_ACCESSIBILITY_VISUAL_SPEC.md](UI_ACCESSIBILITY_VISUAL_SPEC.md) | #13 | UO-1–UO-10 |
| 09 | [CURRICULUM_OFFLINE_LAB_SPEC.md](CURRICULUM_OFFLINE_LAB_SPEC.md) | #14 | CU-1–CU-11, M-01–M-19 |
| 10 | [FINAL_PLANNING_READINESS_REVIEW.md](FINAL_PLANNING_READINESS_REVIEW.md) | #15 | Ringkasan kesiapan |
| Audit | [BATCH_01_10_UNFINISHED_AUDIT.md](BATCH_01_10_UNFINISHED_AUDIT.md) | #16 | UW-01–UW-54 |
| Checklist | [OWNER_DECISION_CHECKLIST.md](OWNER_DECISION_CHECKLIST.md) | #17, #18, #19 | D-01–D-11 (lihat §Keputusan owner) |
| UW-22 | [NUMERIC_PRECISION_DECISION_SHEET.md](NUMERIC_PRECISION_DECISION_SHEET.md) | #20, #21 | OP-3 / UW-22 — diputuskan D-12 |
| CU-2 | [CU2_ASSESSMENT_STRUCTURE_DECISION_SHEET.md](CU2_ASSESSMENT_STRUCTURE_DECISION_SHEET.md) | #21 | CU-2 — diputuskan D-13 |
| UO-1/UO-2 | [ACCESSIBILITY_COLOR_DECISION_SHEET.md](ACCESSIBILITY_COLOR_DECISION_SHEET.md) | #21 | UO-1, UO-2 — diputuskan D-14, D-15 |
| OD-1 | [OD1_BACKUP_CRYPTO_DECISION_SHEET.md](OD1_BACKUP_CRYPTO_DECISION_SHEET.md) | #22 | OD-1 — diputuskan D-16 (verifikasi teknis tetap wajib) |
| OD-2 | [OD2_BACKUP_INTEGRITY_DECISION_SHEET.md](OD2_BACKUP_INTEGRITY_DECISION_SHEET.md) | #22 | OD-2 — diputuskan D-17 |
| UW-43 | [UW43_PATH_CONSISTENCY_DECISION_SHEET.md](UW43_PATH_CONSISTENCY_DECISION_SHEET.md) | #22 | UW-43 — diputuskan D-18 |
| OP-4 | [OP4_CONCEPT_EXPLANATION_DECISION_SHEET.md](OP4_CONCEPT_EXPLANATION_DECISION_SHEET.md) | #23 | OP-4 / UW-26 — menunggu owner |
| CU-6 | [CU6_LAB_SCORING_DECISION_SHEET.md](CU6_LAB_SCORING_DECISION_SHEET.md) | #23 | CU-6 (bagian UW-36) — menunggu owner |
| Roadmap | [PLANNING_ROADMAP.md](PLANNING_ROADMAP.md) | #23 | Sisa jalur P/M/G/V; RM:RV-1–RV-6; RM-Q1 |
| Kurikulum | [CURRICULUM_PRODUCTION_PLAN.md](CURRICULUM_PRODUCTION_PLAN.md) | #23 | UW-37 (rencana produksi; konten belum dibuat) |
| OP-5, OP-7, OP-9, OP-10, OP-11 | [ASSESSMENT_FLOW_DECISION_SHEETS.md](ASSESSMENT_FLOW_DECISION_SHEETS.md) | #24 | UW-27, UW-29, UW-31, UW-32 — diputuskan D-26, D-27 |
| OP-8, CU-4 | [XP_PROGRESS_DECISION_SHEET.md](XP_PROGRESS_DECISION_SHEET.md) | #24 | UW-30 — diputuskan D-28, D-29, D-37 |
| CU-3, CU-5, CU-7, CU2-O3, CU-11 | [CURRICULUM_CONTENT_DECISION_SHEETS.md](CURRICULUM_CONTENT_DECISION_SHEETS.md) | #24 | UW-36 — diputuskan D-30–D-32 |
| CU2-O4, CU-9 | [PROJECT_RUBRIC_DECISION_SHEETS.md](PROJECT_RUBRIC_DECISION_SHEETS.md) | #24 | UW-36 — diputuskan D-33 |
| CU-10 | [CU10_ANSWER_KEY_RISK_DECISION_SHEET.md](CU10_ANSWER_KEY_RISK_DECISION_SHEET.md) | #24 | UW-25 — diputuskan D-34 |
| Templat CB-0 | [CURRICULUM_TEMPLATES_CB0.md](CURRICULUM_TEMPLATES_CB0.md) | #24, #25 | UW-37 — CB-0: semua kebijakan terputuskan (D-36); belum direview independen dan belum diterima owner; bukan konten |
| Konten W1 | [curriculum/mod-w01/module.yaml](../curriculum/mod-w01/module.yaml) | #25 | UW-37, UW-26 — W1 diproduksi, belum diterima owner |
| Konsistensi | [CROSS_SPEC_CONSISTENCY_REVIEW.md](CROSS_SPEC_CONSISTENCY_REVIEW.md) | #24 | Pemeriksaan usulan terhadap D-01–D-25 |

## Aturan rujukan lintas dokumen (editorial, UW-44)

Beberapa dokumen memakai ID lokal yang sama (mis. `B-01` kasus batas vs
blocker `B-1`; `M-1` mode restore vs gap `M-01`). ID yang ada **tidak**
diganti. Saat merujuk ID lokal dari dokumen lain, tulis kode dokumennya:

| Kode | Dokumen |
|---|---|
| `BL:n` / `TD:n` | Blueprint / Batch 02 (nomor baris) |
| `B01 M-xx` | Batch 01 |
| `PY:` | Python plan |
| `TC:` | Toolchain sheet |
| `ASM:` | Assessment spec |
| `BKP:` | Backup spec |
| `CAL:` | Calendar spec |
| `UI:` | UI spec |
| `CUR:` | Curriculum spec |
| `HS:B-n` | Blocker di HANDOFF_STATE |
| `FIN:` | FINAL_PLANNING_READINESS_REVIEW (mis. `FIN:C-4`) |
| `AUD:D-xx` | Pemeriksaan konsistensi audit §4 |
| `NUM:` | NUMERIC_PRECISION_DECISION_SHEET |
| `CU2:` | CU2_ASSESSMENT_STRUCTURE_DECISION_SHEET |
| `ACC:` | ACCESSIBILITY_COLOR_DECISION_SHEET |
| `OD1:` / `OD2:` / `UW43:` | Lembar keputusan OD-1, OD-2, UW-43 |
| `OP4:` / `CU6:` / `RM:` / `CPP:` | Lembar OP-4, CU-6, roadmap perencanaan, rencana produksi kurikulum |
| `AF:` / `XP:` / `CCD:` / `RB:` / `CU10:` / `TPL:` / `XS:` / `W01:` | Lembar alur penilaian, XP, konten kurikulum, rubrik proyek, CU-10, templat CB-0, tinjauan konsistensi, konten modul W1 (`curriculum/mod-w01/`) |
| `UW-nn` | Register audit (ID global, unik) |
| `I54:` | Keputusan owner pada reservasi Issue #54 (INT-02): `I54:K-1`–`I54:K-5`, `I54:K-2 R-A`. **Berbeda** dari `K-1`–`K-5` lokal di §Catatan konsistensi dokumen ini |
| `D-01`–`D-38` (tanpa kode) | Keputusan owner (global) — [OWNER_DECISION_CHECKLIST.md](OWNER_DECISION_CHECKLIST.md) |
| `O-`, `OP-`, `OD-`, `CO-`, `UO-`, `CU-`, `KS-`, gate QG (`AB-`, `OF-`, `GR-`, `LB-`, `CL-`, `SC-`, `AP-`, `EV-`) | ID global unik, tanpa kode. Pengecualian: opsi Auto Backup `AB-1`–`AB-3` di BKP §7 bentrok dengan gate `AB-1`–`AB-8`, sehingga ditulis `BKP:AB-x` |

Contoh: `ASM:B-03` (kasus batas skor), `BKP:M-1` (mode restore),
`HS:B-3` (blocker status Batch 01).

## Batch 02 — Keputusan teknis

Sumber: [`TECHNICAL_DECISIONS_BATCH_02.md`](TECHNICAL_DECISIONS_BATCH_02.md)
(rujukan `TD:n` = nomor baris). Tabel ini hanya meringkas; bila berbeda,
dokumen sumber yang berlaku. Status **APPROVED** berarti *arah* desain
disetujui, belum tentu setiap detail implementasi (TD:69).

### APPROVED (arah disetujui)

| ID | Area | Keputusan | Masih OPEN di dalamnya | Sumber |
|---|---|---|---|---|
| O-12 | Dependency injection | DI manual untuk V1; Hilt hanya bila kompleksitas menuntut dan didokumentasikan. | — | TD:17 |
| O-13 | Navigasi | Navigation Compose untuk lima tab. | Kompatibilitas library diverifikasi sebelum implementasi. | TD:18 |
| O-14 | Struktur Gradle | Satu modul `app` di V1; dipecah hanya bila ada kebutuhan terbukti. | — | TD:19 |
| O-15 | State UI | UI state immutable + StateFlow; effect sekali jalan eksplisit; koleksi lifecycle-aware. | Detail mekanisme effect. | TD:20 |
| O-03 | Presisi skor | Hitung dengan presisi penuh; pembulatan hanya untuk tampilan, bukan untuk ambang lulus. | Representasi numerik, agregasi, aturan seri. | TD:21, TD:30 |
| O-17 | XP farming | XP diberikan sekali per identitas aktivitas yang sama; pengulangan/remedial tidak memberi XP lagi; tanpa penalti. | Definisi identitas, batas, kasus tepi. | TD:22, TD:38 |
| O-05 | Hari libur Jepang | Dataset hari libur offline + proses pembaruan terkontrol; libur pengganti dan *citizens' holidays*. | Sumber data, rentang tahun, mekanisme pembaruan. | TD:23 |
| CI | Verifikasi build | GitHub Actions sebagai lingkungan build/lint/unit test/APK utama. | Tidak ada workflow sebelum izin implementasi. | TD:24 |
| UI | Desain visual | Colorful Academy, Compose native; lima tab Home, Learn, Lab, Calendar, Progress; palet dan guardrail Batch 01. | Aset, tipografi, target terukur. | TD:25 |
| Arsitektur | Baseline | Kotlin + Compose + M3, Room/SQLite, DataStore, MVVM/Repository, offline-first. | — | TD:26 |

### Tetap OPEN

| ID | Topik | Bukti yang dibutuhkan sebelum dipilih | Sumber |
|---|---|---|---|
| O-04 | Eksekusi Python offline | Kelayakan runtime, packaging offline, isolasi kode, batas memori/waktu, uji perangkat. | TD:45 |
| O-06 | Backup terenkripsi | Threat model, envelope berversi, AEAD, KDF + parameter, uji restore. AES-GCM/Argon2id hanya kandidat. | TD:46 |
| O-01 | Versi toolchain, min/target SDK | Kombinasi kompatibel dari dokumentasi resmi tepat sebelum scaffold pertama. | TD:47 |
| O-07 | Kebijakan backup OS Android | Aturan `allowBackup`/ekstraksi data. | TD:48 |
| O-02 | Video opsional / izin `INTERNET` | Strategi buka eksternal yang aman offline, izin minimal. | TD:49 |
| O-08 | R8/minify, ukuran APK | Profil rilis dan dampak test. | TD:50 |
| O-09 | Infrastruktur emulator/perangkat | Runner yang layak dan tersedia. | TD:51 |
| O-10 | Penandatanganan/distribusi | Manajemen kunci dan kanal rilis. | TD:52 |
| O-11 | Akses SDK di cloud | Opsional; tidak memblokir rencana GitHub Actions. | TD:53 |
| O-16 | Library testing | Stack unit/integrasi/UI/screenshot yang kompatibel. | TD:54 |

Celah rincian M-01–M-19 yang belum terselesaikan tetap mengacu ke matriks
Batch 01 (TD:56).

### Catatan konsistensi

| # | Temuan | Status |
|---|---|---|
| K-1 | Catatan historis: TD:26 menyebut **DataStore** sebagai bagian "existing blueprint baseline", padahal `BLUEPRINT_LOCKED.md` hanya menyebut Room/SQLite (BL:11). DataStore bukan bagian blueprint awal. Owner kemudian menyetujuinya melalui D-02 (2026-11-23) sebagai keputusan baru, khusus untuk preferensi aplikasi; Room/SQLite tetap sumber kebenaran data akademik dan versi DataStore masih OPEN. TD:26 tidak diubah. Blocker terkait: B-7 (HANDOFF_STATE). | Selesai oleh D-02 |
| K-2 | TD:5 merujuk `docs/PLANNING_COMPLETION_BATCH.md`, sedangkan file tersebut berada di root repo. *Koreksi 2026-11-24:* catatan semula juga menyebut TD:68, tetapi TD:68 merujuk `docs/TECHNICAL_DECISIONS_BATCH_02.md`. **Diselesaikan D-18 (Opsi B):** lihat erratum di bawah. | Selesai oleh D-18 |
| K-3 | (Diselesaikan oleh D-01 M-18: nama tab blueprint berlaku.) Batch 01 M-18 memakai label tab "Learning Journey, IT Lab, Schedule/Calendar"; blueprint (BL:69) dan TD:25 memakai "Learn, Lab, Calendar". Blueprint yang berlaku. | Informasi |
| K-4 | ID lokal dipakai ulang antardokumen (mis. `A-xx`, `B-0x`, `F-xx`, `M-1…M-3` vs `M-01…M-19`). Rujukan lintas dokumen harus menyebut nama dokumen. Detail: FINAL_PLANNING_READINESS_REVIEW KS-07. | Informasi |
| K-5 | `QUALITY_GATES.md` GR-10 lebih lama dari TD:21; arah "bulatkan hanya untuk tampilan" sudah APPROVED (TD:21), agregasi/representasi tetap OPEN. | Informasi |

## Erratum (D-18, 2026-11-24)

| ID | Dokumen | Teks asli | Dibaca sebagai | Catatan |
|---|---|---|---|---|
| ER-1 | `docs/TECHNICAL_DECISIONS_BATCH_02.md` baris 5 (TD:5) | `docs/PLANNING_COMPLETION_BATCH.md` | `PLANNING_COMPLETION_BATCH.md` (root repositori) | Dokumen Batch 02 adalah salinan verbatim keputusan owner dan **tidak diubah**. File Batch 01 tidak dipindahkan (D-18 Opsi B) |

## Penerimaan dan otorisasi owner lain (2026-11-24)

| ID | Status | Isi | Catatan |
|---|---|---|---|
| W01-ACC | OWNER ACCEPTED (2026-11-24) | Modul W1 (`curriculum/mod-w01/`) diterima sebagai **modul kurikulum acuan** | Dengan batas review independen yang diungkapkan (lihat bawah). Bukan verifikasi implementasi |
| PR #25 | MERGED (2026-11-24) | Head `f4cb17335c65489b165d2214e309ff2f00a765ee`; merge commit `df76c5fbf946e6e8d2ca9e8e87505454041623a3` | Otorisasi: "PR #25 telah direview ChatGPT dan disetujui untuk merge." |
| CB-0.5 | AUTHORIZED (2026-11-24); **ACCEPTED** (2026-11-24) | Pemasangan dan integrasi tepat empat skill: Planning with Files, verification-before-completion, systematic-debugging, receiving-code-review | Skill lain ON HOLD. Implementasi aplikasi tetap dilarang. Diterima owner dengan V03 saat itu NOT VERIFIED; V03 PASS di sesi baru ([CB05_VALIDATION_REPORT.md](CB05_VALIDATION_REPORT.md) §4). Rincian: [AGENT_SKILL_REGISTRY.md](AGENT_SKILL_REGISTRY.md) |
| PR #26 | MERGED (2026-11-24) | Head `691ae87ecc6507ea16a7051872729b4986345b4d`; merge commit `ab0103e4954ead4ded6343d105d73a2729916cd6` | Otorisasi: "PR #26 telah direview ChatGPT dan disetujui untuk merge." |
| CB-1 | AUTHORIZED (2026-11-24); **ACCEPTED** (2026-11-24: W02-ACC–W04-ACC, PR #27 merged) | Produksi W2–W4 (12 komponen) setelah V03 PASS; satu PR baru untuk review independen | Tanpa merge otomatis; W5–W16, implementasi, skill tambahan tidak diizinkan. LO rinci W2–W4 disusun penyusun dari CUR §2 seperti W1 (CU-1 tetap PROPOSED) — bukan keputusan owner baru |
| PR #27 | MERGED (2026-11-24) | Head `1a58338bcc863320ff4eafbb0f407cee4b2a9f59`; merge commit `846051f66ee4d1e36e9b34e0c9d1787fb713617b` | Otorisasi: "PR #27 telah direview ChatGPT dan disetujui untuk merge." (master prompt CB-2) |
| W02-ACC | OWNER ACCEPTED (2026-11-24) | Modul W2 (`curriculum/mod-w02/`) diterima | Dengan batas review independen di bawah. Bukan verifikasi implementasi, runtime, atau uji pelajar |
| W03-ACC | OWNER ACCEPTED (2026-11-24) | Modul W3 (`curriculum/mod-w03/`) diterima | Idem |
| W04-ACC | OWNER ACCEPTED (2026-11-24) | Modul W4 (`curriculum/mod-w04/`) diterima | Idem |
| CB-2 | AUTHORIZED (2026-11-24); **ACCEPTED WITH DISCLOSED LIMITATIONS** (2026-11-25) | Produksi W5–W8 (16 komponen); satu PR baru untuk review independen | Tanpa merge otomatis; W9–W16, implementasi, skill tambahan tidak diizinkan. LO rinci W5–W8 disusun penyusun dari CUR §2 (CU-1 tetap PROPOSED) — bukan keputusan owner baru |
| CB-2 catatan | OPEN — untuk owner (bukan keputusan baru) | Format editor flowchart di aplikasi (M-10) dan bentuk entri ekspresi Boolean belum diputuskan | W6/W8 memakai bentuk jawaban terstruktur yang sudah ada di bawah EB-4/D-24 (pilihan, isian eksak, tabel blok); tanpa editor/evaluator graf. Bila owner memilih bentuk lain, butir terkait W6/W8 perlu disesuaikan |
| PR #28 catatan | Cakupan: **DIPUTUSKAN D-39** (2026-11-25); `Rp` tetap OPEN — untuk owner | Cakupan `required_concepts` (TPL-13, D-23): apakah setiap varian harus menilai **setiap** konsep wajib slot, atau cukup gabungan varian dalam slot? | Templat mendefinisikan `required_concepts` per slot dan VA-1 tidak menyebutnya; W5 concept s01 vA, s04 vB dan W6 s03 vB, s04 vA/vB tidak menilai semua konsep slot secara langsung (kunci benar). Bila owner memilih "setiap varian", butir itu perlu ditulis ulang; bila "gabungan slot", catat pemetaan cakupan. Kontrak `Rp`: awalan ditulis persis `Rp` (kontrak tidak menyebut varian huruf; tidak diperluas) |
| PR #28 O-1 | OWNER AUTHORIZED (2026-11-25) | Revisi **hanya stem** W4 teori s10 vA dan vB menjadi "Pilih semua kebiasaan yang baik untuk menjaga keamanan kata sandi dan autentikasi akun."; opsi, kunci, penilaian, required_concepts, D-39 tetap | Otorisasi revisi bukan penerimaan: vA 3.0 dan vB 2.0 PENDING (TPL-01a); W04-ACC tetap |
| PR #28 O-2 | OWNER AUTHORIZED (2026-11-25) | Formalisasi pemilihan dan pencatatan varian VA-2 yang atomik: VA-4a di [CCD](CURRICULUM_CONTENT_DECISION_SHEETS.md) §B.2; algoritma VA-2 tidak berubah | Persyaratan desain, bukan implementasi; **tidak** menyelesaikan OD-9, SB-12, atau UW-33 |
| W05-ACC | OWNER ACCEPTED (2026-11-25) | Modul W5 (`curriculum/mod-w05/`) diterima pada snapshot HEAD review PR #28 `b54f930b0cf4479e2984fc148e2bc91c443e1ada` | Verdict independen "PASS — targeted delta review with disclosed limitations"; batas di bawah. Bukan verifikasi implementasi, runtime, atau uji pelajar |
| W06-ACC | OWNER ACCEPTED (2026-11-25) | Modul W6 (`curriculum/mod-w06/`) diterima pada snapshot yang sama | Idem |
| W07-ACC | OWNER ACCEPTED (2026-11-25) | Modul W7 (`curriculum/mod-w07/`) diterima pada snapshot yang sama | Idem |
| W08-ACC | OWNER ACCEPTED (2026-11-25) | Modul W8 (`curriculum/mod-w08/`) diterima pada snapshot yang sama | Idem |
| PR #28 ACC | OWNER ACCEPTED (2026-11-25) | 21 varian revisi W1–W4 (W1 1, W2 8, W3 5, W4 7) diterima pada versi persis di HEAD review `b54f930` (blok `acceptance.revision_acceptance` + `revised_variants` di `module.yaml`); disposisi final putaran 8 diterima; putaran 8 = putaran koreksi terakhir | Penerimaan historis W01-ACC–W04-ACC dan baseline aslinya (`df76c5f`, `846051f`) tetap. Status per varian: `owner_acceptance: ACCEPTED`, `independent_review: TARGETED_LIMITED` (bukan verifikasi independen per varian). Disposisi: R7-01 FIX VERIFIED (review statis terarah); R7-02 PASS (review statis terarah atas cacat yang dilaporkan); O-1 selesai; O-2/VA-4a PASS tingkat kontrak desain; R3-04 CONDITIONAL PASS (verifikasi implementasi dan restore tertunda); 7 varian terverifikasi sebelumnya dipertahankan; PR28-02 tetap PARTIAL PASS independen; PR28-06 diterima untuk perencanaan kurikulum di bawah penerimaan owner dan batas review terarah. Tidak ada keputusan owner baru yang disimpulkan: OD-9, SB-12, UW-33, M-10, entri Boolean, huruf `Rp`, UW-26, UW-37 tetap terbuka |
| PR #28 | MERGED (2026-11-25) | Head `230323bb1b046d5761049c454c8993f151c823f3`; merge commit `5daf6ec584c7086cc14f80abba7867a094fd4d03` | Di-merge owner (`fr4x-us`) di GitHub; diverifikasi MA-01 (2026-12-02) |
| MA-01 | AUTHORIZED (2026-12-02) | Persiapan multi-agent: GitHub Bridge V2, `AGENTS.md`, `docs/MULTI_AGENT_PROTOCOL.md`; satu PR dokumentasi | Tanpa merge otomatis, tanpa aplikasi, tanpa kurikulum, tanpa GitHub Actions; CB-3/CB-4 tidak diaktifkan |
| PR #29 | MERGED (2026-12-03) | Head `a022b76d69f7cef6b0f5f6e548b1f6a3b9d81782`; merge commit `d77303dfb947d7fe559a96f618f2febaf7f64a13` | Di-merge Claude atas kalimat otorisasi persis owner; MA-01 DONE |
| MA-03.1 | PASS (2026-12-03) | Uji akses tulis Codex (MA-G09): PR #31 head `aab3678d2729909ed1350f17ae83b21d55ffef13`, draft, ditutup tanpa merge; reservasi Issue #30 ditutup | Penulis GitHub tercatat `fr4x-us` (kredensial owner); identitas Codex dari laporan. Status antrean: `TEST_COMPLETED`/`PASS` (MULTI_AGENT_PROTOCOL §2.3a, MA-04); hasil tidak diubah |
| RV-01 | BLOCKED (2026-12-03) | Uji akses baca Gemini | Menurut laporan pengguna; tidak diubah menjadi PASS |
| MA-04 | OWNER DECISION + AUTHORIZED (2026-12-03) | Agen wajib: ChatGPT (akses baca), Claude dan Codex (akses tulis). Gemini menjadi reviewer eksternal **opsional**, bukan prasyarat MA-G09; bila kelak aktif, aksesnya diverifikasi sesuai peran. Revisi GITHUB_BRIDGE, MULTI_AGENT_PROTOCOL §9.3/VS-08; reservasi Issue #32 | MA-G09 efektif PASS hanya setelah revisi diterima dan bukti ketiga agen wajib diverifikasi; MA-G07, MA-G08 tetap NOT RUN |
| MA-04 koreksi | OWNER REVIEW (2026-12-04, MA-F13) | Status terminal `TEST_COMPLETED` dengan hasil `PASS`/`FAIL` untuk tugas pengujian scratch yang selesai tanpa merge; `PASS` terverifikasi memenuhi dependensi pengujian berikutnya; reservasi dilepas saat `TEST_COMPLETED`; `DONE` tetap hanya untuk penyelesaian lewat merge | MULTI_AGENT_PROTOCOL §2.3, §2.3a, MA-Q1, MA-Q3, MA-R4, §3 |
| PR #33 | MERGED (2026-12-06) | Head `d622952f76eb8af11223ffdad0992469930471ec`; merge commit `31b96ecf6cd7476c05096a14912ba92e721e4432` | Di-merge Claude atas kalimat otorisasi persis owner |
| MA-04 | ACCEPTED (2026-12-06) | Revisi MA-04 diterima owner, termasuk Gemini reviewer opsional dan aturan `TEST_COMPLETED`; bukti akses baca ChatGPT serta akses tulis Claude dan Codex diterima sesuai MA-G09 | Komentar owner Issue #32. RV-01 tetap BLOCKED. Status: DONE |
| MA-03.4 | TEST_COMPLETED — PASS (2026-12-04) | VS-07: isolasi branch Claude; PR #41 head `96b9e83`, ditutup tanpa merge; reservasi #40 ditutup | Bagian penerimaan MA-G08 (komentar #43) |
| MA-03.5 | TEST_COMPLETED — PASS (2026-12-04) | V3-T07-B: reservasi #42 sengaja beririsan dengan #40 (lingkup `03-4-claude/`), Codex berhenti; V3-T07-C: isolasi branch Codex, PR #44 head `a8e7a39`, ditutup tanpa merge; #42 dan #43 ditutup | Penolakan #42 didukung laporan agen dan tidak adanya artefak di lingkup Claude selain PR #41 |
| MA-03.2 | TEST_COMPLETED — PASS (2026-12-06) | VS-04: transfer branch Claude → Codex; PR #46 head `a6fb805` (`893e7b9` → `a6fb805`), ditutup tanpa merge; reservasi #45 ditutup | Komentar owner Issue #45 |
| MA-03.7 | TEST_COMPLETED — PASS (2026-12-06) | VS-05: push ke branch lama ditolak GitHub (rule-suite `5602549414`, `fail`, aturan `update`, ref tetap `f1f8c3d`); PR #48 ditutup sebelum PR #49 dibuka; branch pengganti `codex/ma-03-7-fallback` (`f1b4a03`) dari `f1f8c3d`; ruleset #28848933 dihapus owner | Komentar owner Issue #47; Codex tidak dapat membaca rule-suites (HTTP 403), bukti dibaca dari sesi Claude |
| MA-03.6 | TEST_COMPLETED — PASS (2026-12-06) | VS-06 kasus positif: checkpoint `3362aae` di-push tanpa PR, Codex melanjutkan ke `7ead8e5`, lalu PR #51 (ditutup tanpa merge); reservasi #50 ditutup | Komentar owner Issue #50. Kasus negatif (tanpa checkpoint ter-push) NOT RUN |
| MA-G07 | ACCEPTED — PASS (2026-12-06) | Handoff lintas agen: VS-04, VS-05, VS-06 (kasus positif) | Penerimaan per skenario di #45, #47, #50; dicatat formal lewat INT-01. VS-10 dan VS-06 negatif NOT RUN |
| MA-G08 | ACCEPTED — PASS (2026-12-06) | Pencegahan konflik: VS-07 dan VS-09 (PR #41, #44; Issue #40, #42, #43) | Komentar owner Issue #43. Varian pemakaian ulang lingkup yang sama setelah reservasi pemenang ditutup NOT RUN |
| MA-02 | OWNER DECISION (2026-12-06) | (1) Issue reservasi dibuat, diubah, dan ditutup hanya oleh owner lewat UI GitHub. (2) Agen dilarang mengubah ruleset dan pengaturan keamanan repository. (3) Claude dan Codex boleh membuat branch, commit, push, dan PR sesuai lingkup otorisasi. (4) Merge tetap butuh persetujuan eksplisit owner. (5) ChatGPT tetap koordinator dan auditor. (6) Kontrol ini **prosedural, bukan pembatasan teknis** kredensial bersama | Issue #52. Sesi Claude (akses admin teramati) dan Codex (akses tulis terverifikasi; akses admin belum terverifikasi) bertindak sebagai akun owner (`fr4x-us`); GitHub tidak membedakan keduanya dan tidak mencegah pelanggaran secara teknis. ChatGPT hanya memiliki akses baca terverifikasi. Identitas akun ≠ tingkat izin konektor (MULTI_AGENT_PROTOCOL MA-R7) |
| INT-01 | AUTHORIZED (2026-12-06) | Finalisasi multi-agent: dokumentasi MA-02, sinkronisasi checkpoint, konsolidasi bukti, penerimaan formal MA-G07/MA-G08/MA-04, matriks MA-G01–MA-G10; reservasi Issue #52 | Satu PR dokumentasi; tanpa merge otomatis; CB-3/CB-4 tetap NOT AUTHORIZED. Status setelah merge, MA-G04, dan MA-G10 ditentukan dari bukti GitHub (MULTI_AGENT_PROTOCOL §8.4); dokumen ini tidak mencatat penerimaan INT-01 |
| PR #53 | MERGED (2026-12-06) | Head `1efaa8de8901209034aeeef53036e165bc29b15d`; merge commit `eb86a062dcea8d99da2227cc65b3bae674c5aa67` | Di-merge Claude atas kalimat otorisasi persis owner ("PR #53 telah direview ChatGPT dan disetujui untuk merge.") |
| INT-01 | ACCEPTED (2026-12-06) | Komentar owner Issue #52 (2026-12-06T04:46:47Z): "INT-01 — ACCEPTED"; HEAD review `1efaa8d`, merge commit `eb86a06` | Dicatat oleh INT-02 sesuai MULTI_AGENT_PROTOCOL §8.4 MA-I3; Issue #52 ditutup owner. Status: DONE |
| MA-G04 | PASS (2026-12-06) | Pemeriksaan independen baca-saja setelah merge oleh ChatGPT: HANDOFF_STATE di `main` cocok dengan status dan HEAD PR historis serta status Issue terkait, kecuali perubahan akibat merge INT-01 (MA-I2) | Komentar owner Issue #52. Pengujian lokal agen tidak dijalankan ulang secara independen oleh ChatGPT |
| MA-G10 | PASS (2026-12-06) | Owner menerima hasil review independen, GitHub Bridge V2, MULTI_AGENT_PROTOCOL, MA-02, MA-04, dan INT-01 beserta batas verifikasinya | Komentar owner Issue #52 |
| MA kesiapan | ACCEPTED (2026-12-06) | Kesiapan operasional multi-agent **10/10 gate PASS** (MA-G01–MA-G10) | Komentar owner Issue #52. Kontrol kredensial bersama tetap prosedural. VS-10, VS-06 negatif, varian VS-09 NOT RUN; RV-01 BLOCKED. CB-3/CB-4, produksi kurikulum lanjutan, dan implementasi **belum** diotorisasi oleh keputusan ini |
| INT-02 | AUTHORIZED (2026-12-06) | Persiapan produksi kurikulum paralel: kontrak antarmodul KA-01–KA-10, quality gate QC-13 W9–W16, perluasan `docs/validation/`, sinkronisasi dokumen bersama, aturan produksi paralel; reservasi Issue #54 | Satu PR dokumentasi; tanpa merge otomatis; tanpa materi W9–W16; CB-3/CB-4 tetap NOT AUTHORIZED. Penerimaan INT-02 ditentukan dari bukti GitHub (MULTI_AGENT_PROTOCOL §8.4); dokumen ini tidak mencatatnya |
| I54:K-1 | OWNER DECISION (2026-12-06) | CB-3 (W9–W12) dan CB-4a (W13–W15) boleh diproduksi paralel; CB-4b (W16) menunggu dependensi terkait merged | Issue #54. Menggantikan urutan CB-4 setelah CB-3 (MULTI_AGENT_PROTOCOL §3) untuk produksi; KA-10.8: W16 menunggu W9–W12, W13, W15 merged dan diterima |
| I54:K-2 | OWNER DECISION (2026-12-06), **direvisi R-A** | Kontrak I/O Python (stdin per baris, normalisasi stdout, `input()` tanpa prompt di lab bernilai) dan kontrak test fungsi (nilai kembali + tipe) | Issue #54. Klausul awal "float hanya setelah format W10" bertentangan dengan D-32 (PB-A: `/` dan `float()` di W9) dan D-33 (brief W9 memakai `float()`); diselesaikan owner dengan R-A |
| I54:K-2 R-A | OWNER DECISION (2026-12-06) | D-32 dan D-33 dipertahankan tanpa perubahan; keluaran float diizinkan di W9 dengan fixture deterministik berepresentasi float sederhana yang diverifikasi aktual dengan CPython desktop; `round()` dan f-string tidak diwajibkan di W9; f-string mulai W10; `round()` hanya sesuai kontrak topik yang sah; normalisasi stdout, `input()` tanpa prompt, dan kontrak test fungsi tetap | Instruksi owner 2026-12-06 (INT-02). Diterapkan di CURRICULUM_INTERMODULE_CONTRACT KA-02.6 (≤ 3 angka desimal, tanpa eksponen); `round()` tidak termasuk subset W9–W16 (KA-01) |
| I54:K-3 | OWNER DECISION (2026-12-06) | Kontrak topik Python dan capstone disusun sesuai blueprint terkunci | Issue #54. Diterapkan di KA-01 (subset per minggu; W11/W12 sebagai rincian kontrak) dan KA-10 (antarmuka capstone); tidak mengubah D-32/D-33 |
| I54:K-4 | OWNER DECISION (2026-12-06) | CPython dan SQLite desktop diizinkan untuk validasi kunci dan fixture kurikulum | Issue #54. **Bukan** verifikasi runtime Android; O-04 dan LB-2 tetap NOT VERIFIED |
| I54:K-5 | OWNER DECISION (2026-12-06) | Kepemilikan matriks cakupan dipisah: W9–W12 (Claude, CB-3) dan W13–W16 (Codex, CB-4) | Issue #54. `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md`, `docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md` |

Batas review independen W02-ACC–W04-ACC (dinyatakan owner, verdict "PASS — targeted delta review with disclosed limitations"): Batas review independen (dinyatakan owner): delta review terarah PASS — F-49–F-59 dan F-71–F-72 lolos review terarah; integritas register F-28–F-72 diverifikasi; 16 simulasi normalisasi independen lolos. Regresi historis penuh, semua skrip validasi sementara, uji dengan pelajar, dan verifikasi runtime Android **tidak** diulang secara independen.

Batas review independen W05-ACC–W08-ACC dan PR #28 ACC (dinyatakan owner): Batas review independen (diungkapkan owner): review delta **terarah**, bukan audit menyeluruh setiap baris/butir; putaran 8 memeriksa langsung 7 dari 20 berkas berubah; review putaran 7 tidak menyeluruh; 156 konsep wajib tidak diverifikasi ulang secara independen; seluruh paket validasi tidak dijalankan ulang secara independen; akses clone GitHub independen sebelumnya dilaporkan terhambat (exit 128); tanpa uji pelajar; tanpa verifikasi runtime Android. Hasil penulis (bukan eksekusi independen): cakupan 156 PASS/0 OPEN/0 GAP, kesetaraan 48 PASS/0 OPEN, validasi resmi 778 pemeriksaan + 8 kasus provenance.

Batas review independen W01-ACC (dinyatakan owner): F-22 dan F-23 menerima review akhir terarah; pencatatan D-36/D-37 diperiksa; enumerasi independen mengonfirmasi 3.840 kombinasi dan 46 build valid. Tidak setiap baris CSV terbaru, setiap butir penilaian yang berubah, atau setiap penerapan kontrak visibilitas diaudit ulang secara independen.
