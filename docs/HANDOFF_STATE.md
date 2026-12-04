# IT ZERO → HERO — Handoff State

Checkpoint utama proyek (lihat [GITHUB_BRIDGE.md](GITHUB_BRIDGE.md) V2 dan
[MULTI_AGENT_PROTOCOL.md](MULTI_AGENT_PROTOCOL.md)). Hanya berisi fakta yang
dapat dicek di repositori atau GitHub. Sejak MA-01 diperbarui **hanya lewat
integrasi terkoordinasi** (tugas `INT`/`MA` yang diotorisasi owner);
checkpoint per tugas ada di deskripsi draft/PR tugas, atau sebelum PR ada di
commit `Checkpoint MA:` yang sudah di-push (MULTI_AGENT_PROTOCOL §6 MA-C2).

## Status proyek

| Item | Nilai | Sumber |
|---|---|---|
| Tahap | PERSIAPAN; implementasi **belum diizinkan** | [`CLAUDE.md`](../CLAUDE.md), [`BLUEPRINT_LOCKED.md`](BLUEPRINT_LOCKED.md) |
| `main` saat checkpoint ditulis | `d77303dfb947d7fe559a96f618f2febaf7f64a13` (merge PR #29) | `git log`; `gh api …/pulls/29` |
| Kode aplikasi / proyek Gradle / workflow CI / APK | Tidak ada | isi repositori |
| Build atau test Android pernah dijalankan | **Belum pernah** | [QUALITY_GATES.md](QUALITY_GATES.md) EV-1 |

## Riwayat PR

| PR | Isi | Status |
|---|---|---|
| #1 | Lima skill Android pihak ketiga | Merged |
| #2 | [ENVIRONMENT.md](ENVIRONMENT.md) — audit lingkungan + rencana CI | Merged |
| #3 | [QUALITY_GATES.md](QUALITY_GATES.md) | Merged |
| #4 | [PLANNING_HISTORY.md](PLANNING_HISTORY.md) | Merged |
| #5 | [`PLANNING_COMPLETION_BATCH.md`](../PLANNING_COMPLETION_BATCH.md) (upload owner) | Merged |
| #6 | GitHub Bridge V1: [GITHUB_BRIDGE.md](GITHUB_BRIDGE.md), template Issue/PR, handoff, [DECISIONS_LOG.md](DECISIONS_LOG.md) | Merged |
| #7 | [TECHNICAL_DECISIONS_BATCH_02.md](TECHNICAL_DECISIONS_BATCH_02.md) + pembaruan log keputusan dan handoff | Merged |
| #8 | [PYTHON_OFFLINE_FEASIBILITY_PLAN.md](PYTHON_OFFLINE_FEASIBILITY_PLAN.md) (Batch 03) | Merged |
| #9 | [ANDROID_TOOLCHAIN_DECISION_SHEET.md](ANDROID_TOOLCHAIN_DECISION_SHEET.md) (Batch 04) | Merged |
| #10 | [ASSESSMENT_STATE_MACHINE_SPEC.md](ASSESSMENT_STATE_MACHINE_SPEC.md) (Batch 05) | Merged |
| #11 | [ENCRYPTED_BACKUP_RESTORE_SPEC.md](ENCRYPTED_BACKUP_RESTORE_SPEC.md) (Batch 06) | Merged |
| #12 | [JAPAN_CALENDAR_HOLIDAY_SPEC.md](JAPAN_CALENDAR_HOLIDAY_SPEC.md) (Batch 07) | Merged 2026-11-23 sebagai `8fe5f5c` (di-merge Claude atas instruksi owner setelah review ChatGPT PASS) |
| #13 | [UI_ACCESSIBILITY_VISUAL_SPEC.md](UI_ACCESSIBILITY_VISUAL_SPEC.md) (Batch 08) | Merged 2026-11-23 sebagai `ec74570` (di-merge Claude atas instruksi owner setelah review ChatGPT PASS) |
| #14 | [CURRICULUM_OFFLINE_LAB_SPEC.md](CURRICULUM_OFFLINE_LAB_SPEC.md) (Batch 09) | Merged 2026-11-23 sebagai `caa9d8a` (di-merge Claude atas persetujuan eksplisit owner) |
| #15 | [FINAL_PLANNING_READINESS_REVIEW.md](FINAL_PLANNING_READINESS_REVIEW.md), aturan NO AUTO-MERGE (Batch 10) | Merged oleh owner 2026-11-23 sebagai `9804a05` |
| #16 | [BATCH_01_10_UNFINISHED_AUDIT.md](BATCH_01_10_UNFINISHED_AUDIT.md) (audit Batch 01–10) | Merged 2026-11-23 sebagai `5931ece` (di-merge Claude atas persetujuan eksplisit owner) |
| #17 | Cleanup UW-44/46–51 + [OWNER_DECISION_CHECKLIST.md](OWNER_DECISION_CHECKLIST.md) | Merged 2026-11-23 sebagai `4eacaa0` (di-merge Claude atas persetujuan eksplisit owner) |
| #18 | Pencatatan persetujuan owner Batch 01 (D-01, M-01–M-19) | Merged 2026-11-23 sebagai `777f5dc` (di-merge Claude atas otorisasi eksplisit owner) |
| #19 | Pencatatan keputusan owner D-02–D-11 | Merged 2026-11-23 sebagai `2114ca8` (di-merge Claude atas persetujuan eksplisit owner) |
| #20 | Cleanup UW-45/22/44 (label B01, lembar presisi angka, rujukan ID) | Merged 2026-11-23 sebagai `6a805a1` (di-merge Claude atas persetujuan eksplisit owner) |
| #21 | Persiapan keputusan UW-22, CU-2, UO-1/UO-2 | Merged 2026-11-24 sebagai `b789e9a` (di-merge Claude atas persetujuan eksplisit owner) |
| #22 | Pencatatan D-12–D-15; lembar OD-1, OD-2, UW-43 | Merged 2026-11-24 sebagai `bcecdae` (di-merge Claude atas persetujuan eksplisit owner) |
| #23 | Pencatatan D-16–D-22; roadmap; lembar OP-4, CU-6; rencana produksi kurikulum; revisi F-01–F-06 | Merged 2026-11-24 sebagai `928e278` (di-merge Claude atas persetujuan eksplisit owner) |
| #24 | Pencatatan D-23–D-25; lembar keputusan kurikulum; templat CB-0; tinjauan konsistensi | Merged 2026-11-24 sebagai `40ca205` (di-merge Claude atas persetujuan eksplisit owner) |
| #25 | Pencatatan D-26–D-37; CB-0; konten W1; revisi kualitas W1 (F-01–F-23) | Merged 2026-11-24 sebagai `df76c5f` (head `f4cb173`; di-merge Claude atas otorisasi eksplisit owner) |
| #26 | CB-0.5: D-38, W01-ACC, empat skill agen, PROJECT_MAP, protokol efisiensi token; revisi F-24–F-27 (hardening keamanan) | Merged 2026-11-24 sebagai `ab0103e` (head `691ae87`; di-merge Claude atas otorisasi eksplisit owner, master prompt CB-1) |
| #27 | CB-1: V03 PASS; kurikulum W2–W4 (12 komponen); dua putaran koreksi F-28–F-72 | Merged 2026-11-24 sebagai `846051f` (head `1a58338`; di-merge Claude atas otorisasi eksplisit owner, master prompt CB-2) |
| #28 | CB-2: penerimaan W02-ACC–W04-ACC; kurikulum W5–W8 (16 komponen); koreksi putaran 1–8; penerimaan owner final (W05-ACC–W08-ACC, PR #28 ACC) | Merged 2026-11-25T10:42:47Z sebagai `5daf6ec` (head `230323b`; di-merge oleh owner `fr4x-us` di GitHub, bukan oleh Claude) |
| #29 | MA-01: GitHub Bridge V2, `AGENTS.md`, `docs/MULTI_AGENT_PROTOCOL.md`; dua putaran review (MA-F01–MA-F09) | Merged 2026-12-03T22:20:04Z sebagai `d77303d` (head `a022b76`; di-merge Claude atas kalimat otorisasi persis owner) |
| #31 | MA-03.1: uji akses tulis Codex (`docs/scratch/ma-test/03-1-codex/akses.md`) | **Ditutup tanpa merge** 2026-12-03T22:48:37Z (head `aab3678d2729909ed1350f17ae83b21d55ffef13`); reservasi Issue #30 ditutup |

## Aturan merge (permanen)

Tidak ada agen yang auto-merge (berlaku untuk semua agen sejak MA-01).
Merge hanya setelah pesan baru owner menyebut "PR #X telah direview
ChatGPT dan disetujui untuk merge." untuk PR itu saja
([GITHUB_BRIDGE.md](GITHUB_BRIDGE.md) §5).

## Status keputusan owner

| ID | Status |
|---|---|
| D-01 | APPROVED (PR #18) |
| D-02–D-09 | OWNER APPROVED (2026-11-23), tunduk pada verifikasi yang tersisa |
| D-10 | PLANNING APPROVED; **EXECUTION NOT AUTHORIZED** |
| D-12–D-15 | OWNER APPROVED (2026-11-24); verifikasi implementasi NOT VERIFIED (UW-56) |
| D-16 | OWNER APPROVED, bersyarat verifikasi teknis; restore produksi nonaktif sampai batas KDF terverifikasi (UW-15 NOT VERIFIED) |
| D-17–D-22 | OWNER APPROVED (2026-11-24) |
| D-23–D-25 | OWNER APPROVED (2026-11-24); UW-26, UW-36 tetap belum selesai; runtime dan kripto NOT VERIFIED |
| D-26–D-35 | OWNER APPROVED (2026-11-24); UW-26/UW-37 OPEN: W1–W4 diterima (historis W01-ACC–W04-ACC; 21 varian revisi diterima pada versi review, PR #28 ACC), W5–W8 diterima (W05-ACC–W08-ACC, batas diungkapkan), W9–W16 belum diproduksi |
| D-36–D-37 | OWNER APPROVED (2026-11-24): HF-A; XV-7–XV-14 + RX-A. UW-33 menunggu OD-5–OD-9, OD-11–OD-14 |
| D-38, W01-ACC | OWNER APPROVED / ACCEPTED (2026-11-24): angka LX-2 = keluaran UW-12 (V); UW-36 COMPLETE. W1 = modul acuan (batas review independen diungkapkan) |
| D-39 | OWNER APPROVED (2026-11-25): HYBRID COMPETENCY COVERAGE (opsi C, PR28-06); melengkapi D-23, TPL-13, VA-1; QC-13. Audit W1–W8: 156 konsep, 15 GAP → 0; butir W1–W4 yang diubah perlu review delta (hasil penulis putaran 3). Putaran 5: 153 PASS, 3 OPEN cakupan; 5 slot kesetaraan OPEN. Putaran 6: 153 PASS, 3 OPEN cakupan; kesetaraan 47 PASS, 1 OPEN. Putaran 7: 156 PASS cakupan; kesetaraan 48 PASS (hasil penulis); PR28-06 OPEN |
| CB-0.5 | AUTHORIZED (2026-11-24): tepat empat skill; skill lain ON HOLD. **Diterima owner** (master prompt CB-1) dengan V03 saat itu NOT VERIFIED; V03 kemudian **PASS** di sesi baru |
| CB-1 | **AUTHORIZED; ACCEPTED** (2026-11-24, W02-ACC–W04-ACC; PR #27 merged): produksi W2–W4 setelah V03 PASS; satu PR baru; tanpa merge otomatis; W5–W16 dan implementasi tidak diizinkan |
| D-11 | **DEFERRED; IMPLEMENTATION NOT AUTHORIZED** |
| PLANNING CLEAR | **NO** |
| IMPLEMENTATION VERIFIED | **NO** |
| Python PY:F-01–F-15 | **NOT VERIFIED** |

Rincian: [OWNER_DECISION_CHECKLIST.md](OWNER_DECISION_CHECKLIST.md),
[DECISIONS_LOG.md](DECISIONS_LOG.md) §Keputusan owner.

## Tugas terakhir

MA-04 (2026-12-03, reservasi Issue #32): revisi MA-G09 (agen wajib ChatGPT,
Claude, Codex; Gemini reviewer eksternal opsional) dan sinkronisasi
checkpoint. PR #29 (MA-01) merged `d77303d`. MA-03.1 (akses tulis Codex)
PASS: PR #31 head `aab3678`, ditutup tanpa merge; Issue #30 ditutup. RV-01
(akses baca Gemini) BLOCKED menurut laporan pengguna. Kurikulum diproduksi
dan diterima 8/16 modul (64/128 jam); jalur P 32/43 (74,4%, snapshot);
register 32/4/12/3/5 = 56.

*Historis (MA-01):* GitHub Bridge V2 dan protokol multi-agent (PR #29), dua
putaran review independen (MA-F01–MA-F09), merged atas kalimat persis owner.

*Historis (CB-2):* PR #27 di-merge (`846051f`); W02-ACC–W04-ACC dicatat;
W5–W8 diproduksi (PR #28) dan dikoreksi delapan putaran; penerimaan owner
final 2026-11-25 (W05-ACC–W08-ACC, PR #28 ACC; review independen terarah,
TARGETED_LIMITED); PR #28 di-merge owner (`5daf6ec`).

*Historis (CB-1):*

CB-1 (2026-11-24): Fase A — PR #26 di-merge (`ab0103e`, head `691ae87`),
diverifikasi ulang di sesi baru. Fase B — V03 **PASS**: keempat skill
ditemukan dan dimuat di sesi baru `session_011Df1V7VYFZ1Fdwc9jRg7nK`
([CB05_VALIDATION_REPORT.md](CB05_VALIDATION_REPORT.md) §4). Fase D — W2
(OS & berkas), W3 (jaringan), W4 (keamanan siber) diproduksi di
`curriculum/mod-w02/`–`mod-w04/` dengan `review.md` masing-masing.
Audit §20: 32 COMPLETE, 4 OPEN, 12 BLOCKED, 3 DEFERRED, 5 NOT VERIFIED;
jalur P 32/43. Kurikulum diproduksi 16/64, diterima 4/64. Satu PR CB-1
dibuka untuk review independen; tidak di-merge.

## Checkpoint aktif (persisten; dibaca pertama saat memulai ulang sesi)

Kontrak field: [AGENT_TOKEN_EFFICIENCY_PROTOCOL.md](AGENT_TOKEN_EFFICIENCY_PROTOCOL.md) §3.

| Field | Nilai |
|---|---|
| Tugas aktif dan lingkup | MA-04 (Claude), reservasi Issue #32: revisi MA-G09 (Gemini opsional) di GITHUB_BRIDGE, MULTI_AGENT_PROTOCOL §9.3/VS-08, penyelarasan AGENTS/CLAUDE/PROJECT_MAP, sinkronisasi HANDOFF_STATE, pencatatan keputusan owner di DECISIONS_LOG. Dokumentasi saja |
| Fase | Reservasi diverifikasi → revisi → PR #33 (head `70e5da1`) → review REQUEST CHANGES (MA-F13) → revisi PR #33 yang sama → STOP |
| Selesai | PR #28 merged (`5daf6ec`); PR #29 merged (`d77303d`); MA-03.1 `TEST_COMPLETED`/`PASS` (PR #31, head `aab3678`, ditutup tanpa merge; Issue #30 ditutup); CB-1 ACCEPTED; CB-2 ACCEPTED WITH DISCLOSED LIMITATIONS; kurikulum diproduksi dan diterima 8/16 modul (64/128 jam) |
| Sisa | Review dan penerimaan MA-04; MA-G07 dan MA-G08 NOT RUN (MA-03.2–MA-03.5); MA-G09 efektif PASS hanya setelah revisi MA-04 diterima dan bukti ChatGPT (baca), Claude (tulis), Codex (tulis) diverifikasi; MA-G10 untuk MA-04; kesiapan operasional multi-agent belum tercapai; keputusan owner terbuka: OD-9/SB-12/UW-33, M-10/entri Boolean, huruf `Rp`; usulan reservasi hanya lewat UI owner (MA-02, menunggu keputusan); UW-26, UW-37 OPEN |
| Berkas relevan | Lingkup Issue #32: `docs/GITHUB_BRIDGE.md`, `docs/MULTI_AGENT_PROTOCOL.md`, `docs/HANDOFF_STATE.md`, `docs/DECISIONS_LOG.md`, `docs/PROJECT_MAP.md`, `AGENTS.md`, `CLAUDE.md` |
| Versi kerja | Branch `planning/ma-04-g09` dari `main` = `d77303dfb947d7fe559a96f618f2febaf7f64a13`; versi terkini = head PR MA-04 |
| Keputusan | Owner (2026-12-03, MA-04): agen wajib ChatGPT, Claude, Codex; Gemini reviewer eksternal opsional, bukan prasyarat MA-G09; agen yang kelak aktif diverifikasi sesuai perannya |
| Blocker | Sesi agen memakai kredensial owner, sehingga penulis PR/commit/Issue di GitHub selalu `fr4x-us`: identitas agen dan keaslian reservasi (MA-R1) hanya dapat dibuktikan dari laporan; CB-4 paralel dengan CB-3 butuh keputusan dependensi lintas modul (MULTI_AGENT_PROTOCOL §3) |
| Pendekatan gagal | RV-01 (Gemini, akses baca): BLOCKED menurut laporan pengguna; hasil historis dipertahankan, tidak diubah menjadi PASS |
| Bukti verifikasi | `gh api`: Issue #32 terbuka, penulis `fr4x-us`, satu-satunya reservasi terbuka; PR #29 `merged`, `d77303d`; PR #31 `closed`, `merged: false`, head `aab3678`, berkas tunggal `docs/scratch/ma-test/03-1-codex/akses.md`, commit berisi `Checkpoint MA:`; Issue #30 `closed`; `origin/main` = `d77303d` |
| Aksi berikutnya yang diizinkan | Tidak ada tanpa instruksi owner. CB-3/CB-4 dan W9–W16 tetap NOT STARTED / NOT AUTHORIZED |
| Kondisi berhenti | PR MA-04 siap review → STOP; jangan merge |

## Antrean multi-agent

Aturan: [MULTI_AGENT_PROTOCOL.md](MULTI_AGENT_PROTOCOL.md) §2. Status terminal: `DONE` (merge),
`TEST_COMPLETED` + `PASS`/`FAIL` (pengujian scratch tanpa merge, §2.3a), `CANCELLED`. **Catatan**, bukan gerbang:
otorisasi berasal dari instruksi owner (MA-A1) dan dapat mendahului catatan ini.
Diubah hanya lewat tugas `INT`/`MA` yang diotorisasi.

| ID | Status | Agen | Lingkup eksklusif | Dependensi | Otorisasi | Branch / PR |
|---|---|---|---|---|---|---|
| MA-01 | DONE | Claude | (berkas aturan, lihat PR #29) | PR #28 merged | Owner, TASK MA-01 (2026-12-02) | `planning/github-bridge-v2` / PR #29 merged `d77303d` |
| MA-03.1 | TEST_COMPLETED — PASS (uji MA-G09 Codex; hasil tidak diubah) | Codex | `docs/scratch/ma-test/03-1-codex/` | — | Owner; reservasi Issue #30 (ditutup) | `codex/ma-03-1-akses` / PR #31 ditutup tanpa merge |
| RV-01 | BLOCKED (laporan pengguna) | Gemini (opsional) | — (hanya baca) | — | Owner | — |
| MA-04 | IN_REVIEW | Claude | `docs/GITHUB_BRIDGE.md`, `docs/MULTI_AGENT_PROTOCOL.md`, `docs/HANDOFF_STATE.md`, `docs/DECISIONS_LOG.md`, `docs/PROJECT_MAP.md`, `AGENTS.md`, `CLAUDE.md` | MA-01 DONE, MA-03.1 `TEST_COMPLETED`/`PASS` | Owner; reservasi Issue #32 | `planning/ma-04-g09` / PR MA-04 |
| MA-03.2–MA-03.5 | PROPOSED (NOT AUTHORIZED) | Claude, Codex | `docs/scratch/ma-test/03-2-…/`–`03-5-…/` (rancangan MA-02, komentar PR #29) | MA-03.1 `TEST_COMPLETED`/`PASS` (MA-T4); reservasi per tugas | — | — |
| CB-3 | PROPOSED (NOT AUTHORIZED) | Claude | `curriculum/mod-w09/`–`mod-w12/` | Kesiapan operasional multi-agent (semua MA-G01–MA-G10 PASS); reservasi lingkup (protokol §2.5); quality gate kurikulum | — | — |
| CB-4 | PROPOSED (NOT AUTHORIZED) | Codex | `curriculum/mod-w13/`–`mod-w16/` | Kesiapan operasional multi-agent (termasuk MA-G09 Codex); reservasi lingkup (protokol §2.5); quality gate kurikulum; CB-3 kecuali owner memutuskan lain (protokol §3) | — | — |

## Blocker

Dikelompokkan menurut siapa yang dapat membukanya. Nomor `B-n`
dipertahankan agar rujukan lama tetap valid.

### Keputusan owner (sisa)

| # | Blocker | Register |
|---|---|---|
| B-10 | Penilaian: kebijakan diputuskan (D-04, D-12, D-13, D-23–D-38); sisa: rubrik concept — W1–W4 diproduksi dan diterima owner secara historis (21 varian revisi diterima, PR #28 ACC); W5–W8 diterima owner (W05-ACC–W08-ACC, batas review terarah diungkapkan); W9–W16 NOT STARTED / NOT AUTHORIZED (UW-26 OPEN); OP-6 jam (UW-28). | UW-26, UW-28 |
| B-11 | Backup: D-03, D-07, D-16, D-17 **diputuskan**; sisa OD-5–OD-9 dan retensi log restore (UW-33); verifikasi kripto (UW-15, jalur V). | UW-33 |
| B-13 | UI: palet (D-01 M-17), kontras (D-14), tema (D-15) **diputuskan**; sisa: tipografi/aset/breakpoint/alat screenshot (UO-3–UO-9). | UW-35 |
| B-14 | Kurikulum: kebijakan CU lengkap (UW-36 COMPLETE, D-38); W1–W4 diterima (W01-ACC–W04-ACC); W5–W8 diterima (CB-2, W05-ACC–W08-ACC, batas diungkapkan); W9–W16 NOT STARTED / NOT AUTHORIZED; format editor flowchart (M-10) dan entri ekspresi Boolean OPEN; lab minggu 9–12 bergantung O-04. | UW-21, UW-37 |
| B-5 | O-04, O-06, O-08, O-09, O-10, O-11 masih OPEN (O-01, O-02, O-07, O-16 diputuskan D-06, D-08, D-07, D-09). | UW-15, UW-24, UW-38, UW-39 |

### Izin

| # | Blocker | Register |
|---|---|---|
| B-1 | Implementasi **ditunda** (D-11): selesaikan perencanaan Batch 01–10, PLANNING CLEAR: YES, lalu izin owner baru. | UW-02 |
| (B-5) | Eksekusi prototipe O-04 tidak diizinkan (D-10); ambang sudah disetujui. | UW-10, UW-12 |

### Verifikasi teknis / sumber eksternal / lingkungan

| # | Blocker | Register |
|---|---|---|
| B-15 | Keputusan yang harus diverifikasi saat diizinkan: toolchain D-06 di CI, versi DataStore, transfer antarperangkat dengan `allowBackup=false` (D-07), isolasi jaringan lab Python (D-08, PY:F-09). | UW-13, UW-52, UW-54, UW-55, UW-12 |
| B-12 | Sumber resmi hari libur Jepang diblokir; dataset belum terverifikasi. | UW-14, UW-23, UW-34 |
| B-8 | Host dokumentasi resmi diblokir (`chaquo.com`, `docs.python.org`, `pyodide.org`, `docs.gradle.org`, `github.com`, `dl.google.com`, `rfc-editor.org`, `csrc.nist.gov`, `www8.cao.go.jp`, `laws.e-gov.go.jp`); riset memakai `raw.githubusercontent.com`, `developer.android.com`, `kotlinlang.org`, Maven Central. | UW-53 |
| B-6 | Android SDK tidak tersedia di container cloud. Tidak menghalangi (build di GitHub Actions). | UW-39 |

Selesai: B-2 (PR #7); B-3 (D-01, PR #18); B-7 (D-02, PR #19); B-9 (D-05, PR #19); B-4 (D-18, berlaku saat PR #23 di-merge).

## Langkah berikutnya (usulan, menunggu owner)

1. Review PR MA-04 → kalimat otorisasi merge eksplisit bila PASS.
2. Verifikasi bukti MA-G09 untuk agen wajib (ChatGPT baca, Claude tulis,
   Codex tulis) setelah revisi diterima.
3. Uji MA-G07 dan MA-G08 (MA-03.2–MA-03.5) sesuai rancangan MA-02, dengan
   reservasi per tugas.
4. Keputusan owner: reservasi hanya lewat UI GitHub (batas kredensial
   bersama); dependensi CB-3 → CB-4.
5. Produksi W9–W16 (CB-3/CB-4) dan implementasi tetap tidak diizinkan.
