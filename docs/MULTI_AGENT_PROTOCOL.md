# IT ZERO → HERO — Protokol Multi-Agent (MA-01)

Status: **DRAF untuk review** (PR MA-01). Berlaku setelah di-merge owner.
Dokumentasi alur kerja saja: tidak mengaktifkan tugas produksi, tidak
mengizinkan implementasi, dan tidak menambah otomasi (tanpa GitHub Actions,
bot, atau webhook).

Peran dan aturan merge ada di [GITHUB_BRIDGE.md](GITHUB_BRIDGE.md) (V2).
Dokumen ini mengatur **cara** beberapa agen bekerja bersamaan tanpa
bertabrakan. Bila bertentangan dengan `CLAUDE.md`, `BLUEPRINT_LOCKED.md`,
atau GITHUB_BRIDGE §5, dokumen itu yang berlaku.

## 1. Identitas tugas (task ID)

| Pola | Arti | Contoh |
|---|---|---|
| `MA-NN` | Tugas sistem multi-agent | MA-01 (dokumen ini) |
| `CB-N` / `CB-N.k` | Batch kurikulum dan sub-tugasnya | CB-3.1 = W9 |
| `INT-NN` | Tugas integrasi terkoordinasi (§8) | INT-01 |
| `RV-NN` | Review independen | RV-01 |
| `RS-NN` | Riset | RS-01 |

Satu task ID = satu branch = satu PR. Task ID disebut di judul PR, nama
branch (bila platform mengizinkan), dan entri antrean.

## 2. Antrean tugas

Antrean otoritatif ada di [HANDOFF_STATE.md](HANDOFF_STATE.md) §Antrean
multi-agent dan hanya diubah lewat integrasi (§8). Kolom:

| Kolom | Isi |
|---|---|
| ID | Task ID (§1) |
| Status | `PROPOSED` → `AUTHORIZED` → `ACTIVE` → `IN_REVIEW` → `DONE`; atau `BLOCKED`, `CANCELLED` |
| Agen | Satu agen penanggung jawab (§3 GITHUB_BRIDGE) |
| Lingkup eksklusif | Path yang boleh diubah tugas ini (§4) |
| Dependensi | Task ID yang harus `DONE` lebih dulu |
| Otorisasi | Rujukan instruksi owner; tanpa rujukan status tidak boleh `AUTHORIZED` |
| Branch / PR | Diisi saat `ACTIVE` / `IN_REVIEW` |

Aturan:

- **MA-Q1** Tugas hanya berpindah ke `AUTHORIZED` atas instruksi owner.
  Koordinator (ChatGPT) boleh mengusulkan (`PROPOSED`), tidak mengaktifkan.
- **MA-Q2** Satu tugas aktif per agen (TE-04): agen tidak memulai tugas
  kedua selama tugas pertama `ACTIVE`.
- **MA-Q3** Tugas boleh `ACTIVE` hanya bila semua dependensinya `DONE` dan
  lingkupnya tidak beririsan dengan tugas `ACTIVE`/`IN_REVIEW` lain (§4).
- **MA-Q4** Agen yang menerima tugas tanpa otorisasi, dengan dependensi belum
  selesai, atau dengan lingkup beririsan: STOP dan laporkan.

## 3. Dependensi

- Dependensi ditulis eksplisit di antrean; dependensi tersirat dianggap ada
  bila tugas membaca keluaran tugas lain yang belum di-merge.
- Agen bekerja dari `main` terbaru. Keluaran tugas lain yang belum di-merge
  **tidak** boleh dipakai sebagai dasar.
- Contoh yang perlu diputuskan sebelum aktivasi: CB-4 (W13–W16) di roadmap
  berada **setelah** CB-3 (W9–W12) ([PLANNING_ROADMAP.md](PLANNING_ROADMAP.md) §5).
  Menjalankan keduanya paralel membutuhkan keputusan owner tentang
  prasyarat lintas modul (mis. W13 bergantung W12); tanpa keputusan itu
  CB-4 bergantung pada CB-3.

## 4. Kepemilikan berkas

### 4.1 Lingkup eksklusif per tugas

Setiap tugas menyatakan daftar path miliknya. Dua tugas yang `ACTIVE` atau
`IN_REVIEW` tidak boleh memiliki path yang sama atau path yang satu berada di
dalam yang lain. Pemeriksaan sebelum aktivasi: bandingkan prefiks path
semua tugas aktif (MA-G06).

### 4.2 Berkas bersama (hanya lewat integrasi)

Berkas berikut tidak masuk lingkup tugas kontributor. Perubahannya hanya
lewat tugas integrasi `INT-NN` (§8) atau tugas MA yang diotorisasi owner:

| Berkas | Alasan |
|---|---|
| `docs/HANDOFF_STATE.md` | Checkpoint utama dan antrean |
| `docs/DECISIONS_LOG.md`, `docs/OWNER_DECISION_CHECKLIST.md` | Keputusan owner |
| `docs/BATCH_01_10_UNFINISHED_AUDIT.md`, `docs/PLANNING_ROADMAP.md`, `docs/CURRICULUM_PRODUCTION_PLAN.md` | Status dan penghitung |
| `docs/PROJECT_MAP.md`, `AGENTS.md`, `CLAUDE.md`, `docs/GITHUB_BRIDGE.md`, `docs/MULTI_AGENT_PROTOCOL.md`, `docs/AGENT_TOKEN_EFFICIENCY_PROTOCOL.md` | Aturan dan navigasi |
| `docs/CURRICULUM_TEMPLATES_CB0.md`, decision sheet, spesifikasi | Kontrak lintas modul |
| `docs/validation/` | Paket validasi bersama |
| `docs/BLUEPRINT_LOCKED.md` | **Tidak pernah** diubah tanpa revisi yang disetujui owner |

Kontributor yang membutuhkan perubahan berkas bersama menuliskannya di PR
bagian **"Usulan perubahan berkas bersama"**; integrator menerapkannya.

### 4.3 Usulan lingkup (belum aktif)

| Tugas | Agen | Lingkup eksklusif usulan | Status |
|---|---|---|---|
| CB-3 | Claude (Contributor A) | `curriculum/mod-w09/` … `curriculum/mod-w12/` | NOT STARTED / NOT AUTHORIZED |
| CB-4 | Codex (Contributor B) | `curriculum/mod-w13/` … `curriculum/mod-w16/` | NOT STARTED / NOT AUTHORIZED |

Usulan ini tidak beririsan, tetapi tetap tunduk pada dependensi §3 dan
quality gate kurikulum.

## 5. Isolasi branch

- **MA-B1** Satu tugas = satu branch dari `main` terbaru = satu PR ke `main`.
- **MA-B2** Nama branch: `<agen>/<task-id>-<ringkas>` (mis.
  `claude/cb-3-1-w09`). Platform yang menentukan nama branch sendiri (mis.
  sesi Claude Code Cloud) boleh memakai namanya; task ID wajib di judul PR.
- **MA-B3** Agen hanya push ke branch tugasnya sendiri. Tidak ada push,
  rebase, atau force-push ke branch agen lain atau ke `main`.
- **MA-B4** Sebelum membuka PR: `git diff --name-only origin/main...HEAD`
  hanya boleh memuat path lingkup eksklusif tugas (ditambah berkas bersama
  khusus untuk tugas `INT`/`MA`). Path di luar lingkup → STOP.
- **MA-B5** Bila `main` bergerak: perbarui dengan merge `origin/main` ke
  branch tugas (tanpa menulis ulang riwayat), lalu ulangi MA-B4.

## 6. Checkpoint per tugas

- Checkpoint tugas ditulis di **deskripsi PR** tugas itu (bukan di
  `HANDOFF_STATE.md`), memakai field kontrak
  [AGENT_TOKEN_EFFICIENCY_PROTOCOL.md](AGENT_TOKEN_EFFICIENCY_PROTOCOL.md) §3.
- Bukti rinci disimpan di berkas dalam lingkup tugas (mis. `review.md`
  modul).
- `HANDOFF_STATE.md` §Checkpoint aktif = keadaan proyek terintegrasi;
  diperbarui hanya lewat integrasi (§8).

## 7. Handoff

### 7.1 Handoff antaragen (tugas berpindah agen)

1. Agen lama: commit dan push pekerjaan ke branch tugas; perbarui
   checkpoint di deskripsi PR (atau draft PR) dengan field "Sisa",
   "Aksi berikutnya", "Bukti verifikasi"; STOP.
2. Owner (atau koordinator dengan persetujuan owner) mengubah agen tugas di
   antrean lewat integrasi.
3. Agen baru: baca `AGENTS.md` → checkpoint PR → `git log` branch; verifikasi
   bahwa branch cocok dengan checkpoint (TE-12). Lanjutkan di branch yang
   sama hanya bila platformnya punya akses tulis; bila tidak, branch baru
   dari head branch lama dengan task ID yang sama.

### 7.2 Handoff kuota (manual/semiotomatis)

Sisa kuota atau token **tidak dapat dideteksi** dari dalam sesi agen, sehingga
ambang otomatis (mis. "berhenti pada 2%") **tidak** dijanjikan. Prosedur:

- Agen memperbarui checkpoint PR pada setiap transisi fase (TE-07), sehingga
  penghentian mendadak kehilangan paling banyak satu fase.
- Owner memicu handoff secara manual ("handoff sekarang") bila platform
  menampilkan peringatan kuota; agen menjalankan §7.1 langkah 1 secepatnya.
- Bila sesi berhenti tanpa handoff, agen penerus memulihkan dari branch dan
  checkpoint PR terakhir (R-01 di PROJECT_MAP) dan mengulang hanya fase yang
  belum ter-commit.

## 8. Konflik dan integrasi

### 8.1 Pencegahan

- Lingkup eksklusif (§4) dan pemeriksaan MA-B4 mencegah dua PR menyentuh
  berkas yang sama.
- Berkas bersama hanya diubah oleh satu tugas integrasi pada satu waktu.

### 8.2 Bila konflik terjadi

- Konflik merge (git) di branch tugas: agen menyelesaikannya **hanya** untuk
  path dalam lingkupnya; konflik di path lain → STOP dan laporkan.
- Konflik isi (dua tugas menyatakan hal berbeda): tidak diselesaikan sendiri
  oleh agen; dicatat di PR, koordinator mengusulkan penyelesaian, owner
  memutuskan.
- Tidak ada agen yang menimpa, membatalkan (revert), atau me-rebase pekerjaan
  agen lain.

### 8.3 Prosedur integrasi

1. PR tugas di-review (ChatGPT; Gemini untuk review independen bila diminta
   owner) dan di-merge **satu per satu** dengan kalimat otorisasi persis
   (GITHUB_BRIDGE §5).
2. Setelah merge, owner mengotorisasi satu tugas `INT-NN` (atau
   menggabungkannya ke tugas berikutnya yang diotorisasi) untuk:
   memperbarui `HANDOFF_STATE.md` (antrean, checkpoint aktif, riwayat PR),
   status/penghitung, dan menerapkan "Usulan perubahan berkas bersama".
3. Integrasi berjalan dari `main` terbaru, satu PR, lalu STOP seperti tugas
   lain.

## 9. Quality gate MA

| Gate | Isi | Bukti minimum |
|---|---|---|
| MA-G01 | Akses baca ChatGPT ke repositori | Laporan owner + contoh berkas yang dibaca |
| MA-G02 | Verifikasi merge PR #28 | `merged`, SHA merge, `main` = SHA itu |
| MA-G03 | Audit aturan lama | Tabel audit §10 |
| MA-G04 | Sinkronisasi checkpoint | HANDOFF_STATE cocok dengan `main`/GitHub |
| MA-G05 | Konsistensi GitHub Bridge V2 | Peran, kalimat merge, dan rujukan sama di semua dokumen |
| MA-G06 | Kepemilikan berkas tanpa overlap | Pemeriksaan prefiks lingkup §4 |
| MA-G07 | Uji handoff | Handoff nyata antara dua agen berbeda (§7.1) |
| MA-G08 | Uji pencegahan konflik | Dua branch agen berbeda, MA-B4 menolak path di luar lingkup |
| MA-G09 | Verifikasi akses setiap kontributor | Per agen: baca, buat branch, push, buka PR |
| MA-G10 | Review independen dan penerimaan owner | Verdict reviewer + keputusan owner |

Status hanya PASS, FAIL, atau NOT RUN (QUALITY_GATES §0). Simulasi di satu
sesi **bukan** uji lintas platform; MA-G07–MA-G09 hanya PASS dengan bukti
dari platform agen yang bersangkutan.

## 10. Audit aturan lama (MA-G03, 2026-12-02)

| Aturan lama | Sumber | Keputusan V2 |
|---|---|---|
| NO AUTO-MERGE; kalimat persis "PR #X telah direview ChatGPT dan disetujui untuk merge." | CLAUDE.md, GITHUB_BRIDGE §5 | Dipertahankan persis; diperluas ke semua agen |
| ChatGPT tanpa akses tulis | GITHUB_BRIDGE V1 §1 | Diperbarui: akses tulis boleh ada, tetapi peran tetap koordinator/auditor; uji 2026-12-02: create branch HTTP 403 (laporan owner) |
| Satu batch = satu PR | GITHUB_BRIDGE T-2 | Menjadi satu tugas = satu branch = satu PR (MA-B1) |
| Branch ditentukan sesi Claude | GITHUB_BRIDGE V1 §2 | MA-B2 (pola nama + pengecualian platform) |
| TE-04 satu tugas aktif utama | Protokol token | Satu tugas aktif per agen + lingkup eksklusif (MA-Q2, §4) |
| HANDOFF_STATE diperbarui setiap PR batch | HANDOFF_STATE | Diperbarui hanya lewat integrasi (§6, §8.3) |
| TE-14 berhenti setelah PR | Protokol token | Tetap |
| Tanpa workflow `.github/workflows/` | GITHUB_BRIDGE §4 | Tetap |
| Klaim bukti EV-1–EV-6 | QUALITY_GATES §1 | Tetap; ditambah larangan simulasi sebagai uji lintas platform (§9) |
| Pemakaian kuota tidak dapat diamati | Protokol token | Tetap; handoff kuota manual (§7.2) |
