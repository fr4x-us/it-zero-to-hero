# IT ZERO → HERO — Protokol Multi-Agent (MA-01)

Status: **BERLAKU** sejak merge PR #29 (`d77303d`, 2026-12-03). Revisi MA-04
(2026-12-03): Gemini reviewer eksternal opsional; MA-G09 hanya untuk agen wajib.
Revisi INT-01 (2026-12-06): keputusan owner MA-02 tentang kredensial bersama
(MA-R7) dan finalisasi checkpoint setelah merge integrasi (§8.4). Status gate
aktual tercatat di HANDOFF_STATE §Status gate MA. Revisi INT-02 (2026-12-06,
Issue #54): keputusan owner I54:K-1 (CB-3 ∥ CB-4a; CB-4b W16 menunggu dependensi)
dan I54:K-5 (matriks cakupan terpisah) di §3 dan §4.3; prosedur produksi kurikulum
paralel di §12.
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
| `INT-NN` | Tugas integrasi terkoordinasi (§8.3) | INT-01 |
| `RV-NN` | Review independen | RV-01 |
| `RS-NN` | Riset | RS-01 |

Satu task ID = satu PR terbuka pada satu waktu (§5). Task ID disebut di
judul PR, nama branch (bila platform mengizinkan), dan catatan antrean.

## 2. Otorisasi, registrasi, dan status tugas

### 2.1 Sumber otorisasi (tanpa deadlock)

- **MA-A1** Otorisasi tugas berasal **langsung dari instruksi owner** yang
  menyebut task ID, agen, lingkup eksklusif, dependensi, dan **nomor Issue
  reservasi** lingkup (§2.5). Instruksi itu berlaku seketika; tidak perlu
  menunggu antrean di `HANDOFF_STATE.md` diperbarui.
- **MA-A2** Antrean di [HANDOFF_STATE.md](HANDOFF_STATE.md) §Antrean
  multi-agent adalah **catatan** yang diperbarui lewat integrasi, sehingga
  dapat tertinggal dari keadaan sebenarnya. Keadaan sebenarnya =
  instruksi owner + PR terbuka di GitHub + antrean di `main`.
- **MA-A3** Tugas integrasi (`INT-NN`) dan tugas `MA-NN` juga diotorisasi
  langsung oleh owner (MA-A1); keduanya tidak memerlukan baris antrean lebih
  dulu. Karena itu antrean tidak pernah menghalangi pembaruannya sendiri.
- **MA-A4** Koordinator (ChatGPT) boleh mengusulkan tugas, tetapi tidak
  mengotorisasi, mengaktifkan, atau menutup tugas.

### 2.2 Bootstrap

MA-01 adalah tugas bootstrap: diotorisasi langsung oleh owner, membuat
antrean pertama, dan memperbarui berkas bersama di PR-nya sendiri. Setelah
MA-01 di-merge, antrean di `main` menjadi titik awal; tugas berikutnya
mengikuti §2.3.

### 2.3 Transisi status

| Transisi | Pemicu | Syarat | Dicatat di |
|---|---|---|---|
| — → `PROPOSED` | Koordinator atau owner mengusulkan | — | Prompt/PR usulan (tanpa perubahan repo) |
| `PROPOSED` → `AUTHORIZED` | **Owner** (MA-A1) | Reservasi lingkup dibuat lebih dulu (§2.5); task ID, agen, lingkup, dependensi, nomor reservasi disebut; untuk CB-3/CB-4 juga §9.2 | Instruksi owner; dikutip di deskripsi PR tugas |
| `AUTHORIZED` → `ACTIVE` | Agen penanggung jawab | MA-Q2, MA-Q3 terpenuhi | Commit pertama + checkpoint (§6) |
| `ACTIVE` → `IN_REVIEW` | Agen | PR siap review (bukan draft), lingkup lolos MA-B4 | PR |
| `IN_REVIEW` → `ACTIVE` | Owner meneruskan REQUEST CHANGES | — | PR yang sama |
| `IN_REVIEW` → `DONE` | Merge dengan kalimat persis (GITHUB_BRIDGE §5) | Owner menutup Issue reservasi (§2.5) | Merge commit |
| setiap status → `BLOCKED` | Agen (blocker) | Blocker ditulis di checkpoint tugas | Checkpoint tugas |
| `BLOCKED` → `ACTIVE` | Owner | Blocker diselesaikan | Instruksi owner |
| setiap status → `CANCELLED` | **Owner** | PR tugas ditutup tanpa merge; Issue reservasi ditutup | Instruksi owner + PR ditutup |
| `ACTIVE`/`IN_REVIEW` → `TEST_COMPLETED` (`PASS`/`FAIL`) | **Owner** | Hanya tugas pengujian scratch (§2.3a); bukti diverifikasi; PR uji ditutup tanpa merge; Issue reservasi ditutup | Instruksi owner + bukti di PR uji |

Status terminal: `DONE` (selesai lewat merge), `TEST_COMPLETED` (pengujian
scratch selesai tanpa merge, dengan hasil), dan `CANCELLED`.

#### 2.3a Tugas pengujian scratch

- **MA-T1 Definisi.** Tugas pengujian scratch adalah tugas yang diotorisasi
  owner sebagai pengujian, lingkupnya hanya di `docs/scratch/`, dan PR-nya
  ditutup **tanpa merge**. Tugas produksi dan integrasi tidak termasuk.
- **MA-T2 Status terminal.** Tugas itu berakhir dengan `TEST_COMPLETED` dan
  satu hasil: `PASS` atau `FAIL`. Hasil ditetapkan owner setelah bukti
  diverifikasi (URL PR, SHA, keluaran perintah).
- **MA-T3 Tidak diubah.** Hasil `TEST_COMPLETED` tidak diubah secara
  historis. Pengujian ulang memakai task ID baru (mis. `MA-03.1b`) dengan
  reservasi baru.
- **MA-T4 Dependensi.** `TEST_COMPLETED`/`PASS` yang terverifikasi memenuhi
  dependensi tugas pengujian berikutnya tanpa merge. `TEST_COMPLETED`/`FAIL`
  tidak memenuhi dependensi. Isi branch uji tidak boleh dipakai sebagai dasar
  konten tugas lain (§3).
- **MA-T5 DONE tetap untuk merge.** `DONE` hanya untuk tugas yang selesai
  lewat merge (produksi, integrasi, `MA`). Tugas pengujian scratch tidak
  pernah `DONE`.

Setiap perubahan status dibawa ke antrean di `HANDOFF_STATE.md` oleh
integrasi berikutnya (§8.3).

### 2.4 Aturan antrean

- **MA-Q1** Hanya owner yang mengubah status ke `AUTHORIZED`,
  `TEST_COMPLETED`, `CANCELLED`, atau keluar dari `BLOCKED`.
- **MA-Q2** Satu tugas aktif per agen (TE-04): agen tidak memulai tugas
  kedua selama satu tugasnya `ACTIVE`.
- **MA-Q3** Sebelum `ACTIVE`, agen memeriksa: semua dependensi `DONE`, atau
  untuk tugas pengujian `TEST_COMPLETED`/`PASS` (MA-T4);
  Issue reservasi tugasnya ada, terbuka, dibuat oleh akun owner, dan
  memenangkan aturan MA-R3 terhadap reservasi terbuka lain (§2.5). Antrean
  di `main` dan PR terbuka diperiksa sebagai pemeriksaan **tambahan**, bukan
  satu-satunya sumber (keduanya dapat tertinggal, MA-A2).
- **MA-Q4** Tugas tanpa otorisasi owner, tanpa reservasi yang sah, dengan
  dependensi belum selesai, atau dengan lingkup beririsan: STOP dan laporkan.

### 2.5 Reservasi lingkup (mencegah race sebelum PR ada)

Antrean di `main` dan PR terbuka tidak cukup untuk mencegah dua tugas
beririsan yang diotorisasi hampir bersamaan, karena keduanya baru terlihat
setelah agen bekerja. Karena itu lingkup direservasi lebih dulu.

- **MA-R1 Reservasi.** Sebelum mengotorisasi agen, owner membuat **satu
  GitHub Issue reservasi per tugas** dengan judul `Reservasi <task ID>` dan
  isi: task ID, agen, daftar path lingkup eksklusif (termasuk berkas bersama
  untuk `INT`/`MA`). Issue dibuat **owner lewat UI GitHub** (MA-R7); Issue dari akun lain
  bukan reservasi. Koordinator boleh menyiapkan draf isi dan memeriksa
  irisan lebih dulu, tetapi tidak membuat reservasi.
- **MA-R2 Pemeriksaan owner.** Sebelum membuat reservasi, owner (dibantu
  koordinator) memeriksa irisan prefiks terhadap semua Issue reservasi yang
  masih terbuka. Bila beririsan, tugas baru menunggu.
- **MA-R3 Aturan penentu.** Bila tetap terjadi dua reservasi terbuka yang
  beririsan (mis. dibuat hampir bersamaan), reservasi dengan **nomor Issue
  lebih kecil** menang. Agen pemegang reservasi yang kalah STOP sebelum
  `ACTIVE`, atau segera STOP dan melapor bila sudah mulai; ia tidak push lagi
  sampai owner memutuskan.
- **MA-R4 Pelepasan.** Owner menutup Issue reservasi saat tugas `DONE`
  (merge), `TEST_COMPLETED` (pengujian scratch, PR ditutup tanpa merge), atau
  `CANCELLED`. Reservasi melekat pada **tugas**, bukan agen:
  handoff (§7.1) tidak melepaskannya; owner hanya memperbarui nama agen di
  Issue.
- **MA-R5 Pemulihan dan tanpa deadlock.** Reservasi yang ditinggalkan (agen
  berhenti, tugas tidak dilanjutkan) hanya dilepas oleh owner dengan
  menutup Issue dan membatalkan tugas. Karena aturan penentu MA-R3 bersifat
  total (nomor Issue unik) dan owner selalu dapat menutup reservasi, tidak
  ada dua tugas yang saling menunggu tanpa akhir. Tugas yang kalah dapat
  `AUTHORIZED` lagi setelah reservasi pemenang ditutup, dengan reservasi
  baru.
- **MA-R6 Batas.** Reservasi adalah pencatatan koordinasi, bukan penguncian
  teknis: GitHub tidak mencegah push ke path yang direservasi. Kepatuhan
  bergantung pada pemeriksaan MA-Q3/MA-B4 oleh setiap agen.
- **MA-R7 Kredensial bersama (keputusan owner MA-02, 2026-12-06, Issue #52).**
  1. Issue reservasi dibuat, diubah, dan ditutup **hanya oleh owner lewat UI
     GitHub**. Agen tidak membuat, mengedit, mengomentari sebagai keputusan,
     atau menutup Issue reservasi.
  2. Agen dilarang mengubah ruleset dan pengaturan keamanan repository.
     Ruleset uji (mis. VS-05) dibuat dan dihapus owner.
  3. Claude dan Codex boleh membuat branch, commit, push, dan PR hanya dalam
     lingkup tugas yang diotorisasi.
  4. Merge tetap membutuhkan kalimat otorisasi persis dari owner
     (GITHUB_BRIDGE §5).
  5. ChatGPT tetap koordinator dan auditor.
  6. **Kontrol ini prosedural, bukan pembatasan teknis.** Risikonya berlaku
     pada sesi agen yang memegang akses tulis ke akun owner, yaitu **Claude**
     (akses admin teramati) dan **Codex** (akses tulis terverifikasi; akses
     admin belum terverifikasi). Keduanya bertindak sebagai `fr4x-us`, sehingga
     GitHub tidak dapat membedakan keduanya dan mencatat semua tindakan sebagai
     `fr4x-us`. Dengan akses admin, Claude tidak dicegah secara teknis mengubah
     Issue, ruleset, atau pengaturan; untuk Codex, kemampuan mengubah ruleset
     dan pengaturan keamanan belum terverifikasi.
     Kepatuhan bergantung pada instruksi, pemeriksaan agen, dan audit setelah
     kejadian (riwayat Issue, PR, commit, rule-suites). Identitas agen
     dibuktikan dari laporan agen dan owner, bukan dari metadata GitHub.
  7. **Identitas akun ≠ tingkat izin konektor.** Semua konektor dapat
     terhubung ke akun yang sama (`fr4x-us`), tetapi izin ditentukan oleh token
     atau konektor masing-masing:
     - Claude: akses admin teramati (`GET /repos/…` → `permissions.admin:
       true`; push, PR, merge atas kalimat persis owner);
     - Codex: akses tulis terverifikasi (push, PR #31/#44/#49/#51); akses
       admin belum terverifikasi. Larangan MA-R7 tetap berlaku penuh bagi
       Codex tanpa mengklaim bahwa Codex memiliki akses admin;
     - ChatGPT: akses **baca** terverifikasi; create branch ditolak HTTP
       403, jadi risiko perubahan tidak berlaku pada sesi ChatGPT selama
       izinnya tidak berubah.

## 3. Dependensi

- Dependensi ditulis eksplisit dalam otorisasi; dependensi tersirat
  dianggap ada bila tugas membaca keluaran tugas lain yang belum di-merge.
- Agen bekerja dari `main` terbaru. Keluaran tugas lain yang belum di-merge
  **tidak** boleh dipakai sebagai dasar.
- Dependensi terpenuhi oleh `DONE`. Untuk tugas pengujian, dependensi juga
  terpenuhi oleh `TEST_COMPLETED`/`PASS` yang terverifikasi (MA-T4); yang
  terpenuhi adalah bukti kemampuan, bukan isi branch uji.
- CB-4 (W13–W16) di roadmap berada **setelah** CB-3 (W9–W12)
  ([PLANNING_ROADMAP.md](PLANNING_ROADMAP.md) §5). **Keputusan owner I54:K-1
  (2026-12-06, Issue #54)** menggantikan urutan itu untuk produksi:
  - **CB-3** (W9–W12, Claude) dan **CB-4a** (W13–W15, Codex) boleh
    diproduksi **paralel**. W12 → W13 hanya unlock linear untuk pelajar
    (D-04), bukan dependensi konsep; W13–W15 tidak boleh mengasumsikan
    pengetahuan Python
    ([CURRICULUM_INTERMODULE_CONTRACT.md](CURRICULUM_INTERMODULE_CONTRACT.md) §12).
  - **CB-4b** (W16 capstone, Codex) baru boleh diotorisasi setelah W9–W12,
    W13, dan W15 berstatus `DONE` (merged) **dan** diterima owner (KA-10.8).
    Keluaran yang belum di-merge tetap tidak boleh dijadikan dasar.

## 4. Kepemilikan berkas

### 4.1 Lingkup eksklusif per tugas

Setiap tugas menyatakan daftar path miliknya. Dua tugas yang `ACTIVE` atau
`IN_REVIEW` tidak boleh memiliki path yang sama atau path yang satu berada di
dalam yang lain (pemeriksaan prefiks, MA-G06).

### 4.2 Berkas bersama (hanya lewat integrasi)

Berkas berikut tidak masuk lingkup tugas kontributor. Perubahannya hanya
lewat tugas `INT-NN` atau `MA-NN` yang diotorisasi owner:

| Berkas | Alasan |
|---|---|
| `docs/HANDOFF_STATE.md` | Checkpoint utama dan antrean |
| `docs/DECISIONS_LOG.md`, `docs/OWNER_DECISION_CHECKLIST.md` | Keputusan owner |
| `docs/BATCH_01_10_UNFINISHED_AUDIT.md`, `docs/PLANNING_ROADMAP.md`, `docs/CURRICULUM_PRODUCTION_PLAN.md` | Status dan penghitung |
| `docs/PROJECT_MAP.md`, `AGENTS.md`, `CLAUDE.md`, `docs/GITHUB_BRIDGE.md`, `docs/MULTI_AGENT_PROTOCOL.md`, `docs/AGENT_TOKEN_EFFICIENCY_PROTOCOL.md` | Aturan dan navigasi |
| `docs/CURRICULUM_TEMPLATES_CB0.md`, decision sheet, spesifikasi | Kontrak lintas modul |
| `docs/validation/` | Paket validasi bersama |
| `docs/BLUEPRINT_LOCKED.md` | **Tidak pernah** diubah tanpa revisi yang disetujui owner |

Hanya satu tugas yang memegang berkas bersama pada satu waktu. Kontributor
yang membutuhkan perubahan berkas bersama menuliskannya di PR bagian
**"Usulan perubahan berkas bersama"**; integrator menerapkannya.

### 4.3 Usulan lingkup (belum aktif)

Satu subtugas = satu modul = satu reservasi = satu PR (§12). Lingkup
dicatat mesin di `docs/validation/modules_w09_w16.yaml` (`scopes`) dan
diperiksa tanpa irisan prefiks oleh `docs/validation/test_w09_w16.py`.

| Tugas | Agen | Lingkup eksklusif usulan | Berkas dipegang berurutan dalam batch (I54:K-5) | Status |
|---|---|---|---|---|
| CB-3.1–CB-3.4 (W9, W10, W11, W12) | Claude (Contributor A) | `curriculum/mod-w09/` … `curriculum/mod-w12/` (satu folder per subtugas) | `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` | NOT STARTED / NOT AUTHORIZED |
| CB-4.1–CB-4.3 (W13, W14, W15) = CB-4a | Codex (Contributor B) | `curriculum/mod-w13/` … `curriculum/mod-w15/` | `docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md` | NOT STARTED / NOT AUTHORIZED |
| CB-4.4 (W16) = CB-4b | Codex (Contributor B) | `curriculum/mod-w16/` | `docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md` | NOT STARTED / NOT AUTHORIZED; menunggu §3 (I54:K-1) |

Usulan ini tidak beririsan, tetapi tunduk pada dependensi §3 dan gerbang
aktivasi §9.2. Berkas matriks cakupan dimiliki satu agen (I54:K-5) dan dipegang
berurutan oleh subtugas batch-nya; subtugas berikutnya baru memegangnya
setelah PR subtugas sebelumnya merged atau ditutup. Kontrak antarmodul,
templat, keputusan, dan `docs/validation/` tetap berkas bersama (§4.2).

## 5. Isolasi branch dan kepemilikan branch

- **MA-B1** Satu task ID = satu branch aktif dari `main` terbaru = paling
  banyak **satu PR terbuka** ke `main`.
- **MA-B2** Nama branch: `<agen>/<task-id>-<ringkas>` (mis.
  `claude/cb-3-1-w09`). Platform yang menentukan nama branch sendiri (mis.
  sesi Claude Code Cloud) boleh memakai namanya; task ID wajib di judul PR
  dan di pesan commit pertama.
- **MA-B3** Branch tugas dimiliki oleh **agen pemegang tugas saat ini**.
  Hanya pemilik itu yang push ke branch tersebut. Tidak ada push, rebase,
  atau force-push ke branch agen lain atau ke `main`. Kepemilikan hanya
  berpindah lewat handoff §7.1.
- **MA-B4** Sebelum membuka atau memperbarui PR:
  `git diff --name-only origin/main...HEAD` hanya boleh memuat path lingkup
  eksklusif tugas (ditambah berkas bersama khusus untuk tugas `INT`/`MA`).
  Path di luar lingkup → STOP.
- **MA-B5** Bila `main` bergerak: merge `origin/main` ke branch tugas (tanpa
  menulis ulang riwayat), lalu ulangi MA-B4.

## 6. Checkpoint per tugas (persisten sebelum dan sesudah PR ada)

- **MA-C1** Setelah commit pertama, agen push branch dan membuka **draft PR**
  bila platformnya mengizinkan. Checkpoint tugas ditulis di deskripsi draft
  PR dengan field kontrak
  [AGENT_TOKEN_EFFICIENCY_PROTOCOL.md](AGENT_TOKEN_EFFICIENCY_PROTOCOL.md) §3.
- **MA-C2** Bila draft PR belum dapat dibuat, checkpoint ditulis di **badan
  pesan commit** dengan baris awal `Checkpoint MA:` diikuti field yang sama
  (ringkas), lalu di-push.
- **MA-C3** Commit dan push dilakukan pada setiap transisi fase dan sebelum
  pekerjaan panjang berikutnya (TE-07). Hanya yang sudah di-push yang
  bertahan bila sesi berhenti.
- **MA-C5** Draft PR adalah **checkpoint, bukan deliverable**. Membuka atau
  memperbarui draft PR tidak memicu laporan akhir atau STOP; agen
  melanjutkan tugas. STOP terjadi saat deliverable selesai dan PR ditandai
  siap review (`IN_REVIEW`), saat blocker (`BLOCKED`), atau saat handoff
  (§7.1).
- **MA-C4** `HANDOFF_STATE.md` §Checkpoint aktif = keadaan proyek
  terintegrasi; diperbarui hanya lewat integrasi (§8.3). Bukti rinci disimpan
  di berkas dalam lingkup tugas (mis. `review.md` modul).

## 7. Handoff

### 7.1 Handoff antaragen (kepemilikan tugas berpindah)

1. **Otorisasi.** Owner menginstruksikan handoff tugas T dari agen A ke agen
   B (MA-A1).
2. **Penghentian A.** Bila A masih dapat dijalankan: A commit dan push
   pekerjaan terakhir, memperbarui checkpoint (MA-C1/MA-C2) dengan "Sisa",
   "Aksi berikutnya", dan "Bukti verifikasi", lalu STOP dan tidak push lagi
   ke branch itu. Bila A tidak dapat dijalankan (kuota habis, sesi hilang),
   langkah ini dilewati; keadaan yang berlaku = yang terakhir di-push.
3. **Transfer branch.** Bila B punya akses tulis ke branch T: B menjadi
   pemilik branch dan PR yang sama (MA-B3). Reservasi tetap milik tugas
   (MA-R4); owner memperbarui nama agen di Issue reservasi.
4. **Branch pengganti (fallback).** Bila B tidak dapat push ke branch T: B
   membuat branch baru dari head terakhir branch T dengan task ID yang sama.
   PR lama **ditutup** (oleh owner, atau oleh agen atas instruksi owner)
   dengan tautan ke branch pengganti **sebelum** B membuka PR baru, sehingga
   tidak pernah ada dua PR terbuka untuk satu task ID. Branch lama dibekukan
   (tidak di-push, tidak dihapus sampai tugas `DONE` atau `TEST_COMPLETED`).
5. **Pemulihan B.** B membaca `AGENTS.md` → checkpoint terakhir (draft PR
   atau commit `Checkpoint MA:`) → `git log` branch; memverifikasi bahwa isi
   branch cocok dengan checkpoint (TE-12) sebelum melanjutkan.

### 7.2 Handoff kuota (manual/semiotomatis)

Sisa kuota atau token **tidak dapat dideteksi** dari dalam sesi agen, sehingga
ambang otomatis (mis. "berhenti pada 2%") **tidak** dijanjikan.

- Owner memicu handoff secara manual bila platform menampilkan peringatan
  kuota; agen menjalankan §7.1 langkah 2 secepatnya.
- **Batas pemulihan:** pekerjaan dapat dipulihkan **hanya sampai checkpoint
  terakhir yang berhasil di-push** (MA-C1–MA-C3). Pekerjaan yang belum
  di-commit dan di-push hilang; tidak ada jaminan berapa banyak.

### 7.3 Pemulihan sebelum PR ada

Bila sesi berhenti sebelum draft PR dibuat:

1. Owner atau koordinator menemukan branch tugas lewat pola nama MA-B2 atau
   daftar branch yang di-push (task ID di pesan commit pertama).
2. Agen penerus memulihkan dari commit `Checkpoint MA:` terakhir (MA-C2) dan
   `git log`.
3. Bila tidak ada yang di-push, tugas dimulai ulang dari `main` dengan task ID
   yang sama; tidak ada pekerjaan yang dapat dipulihkan.

## 8. Konflik dan integrasi

### 8.1 Pencegahan

- Reservasi lingkup (§2.5), lingkup eksklusif (§4), MA-Q3, dan MA-B4
  mencegah dua tugas menyentuh berkas yang sama, termasuk sebelum PR ada.
- Berkas bersama hanya dipegang oleh satu tugas `INT`/`MA` pada satu waktu.

### 8.2 Bila konflik terjadi

- Konflik merge (git) di branch tugas: agen menyelesaikannya **hanya** untuk
  path dalam lingkupnya; konflik di path lain → STOP dan laporkan.
- Konflik isi (dua tugas menyatakan hal berbeda): tidak diselesaikan sendiri
  oleh agen; dicatat di PR, koordinator mengusulkan penyelesaian, owner
  memutuskan.
- Tidak ada agen yang menimpa, membatalkan (revert), atau me-rebase pekerjaan
  agen lain.

### 8.3 Prosedur integrasi

1. PR tugas di-review (ChatGPT; Gemini sebagai reviewer eksternal opsional
   bila diminta owner) dan di-merge **satu per satu** dengan kalimat otorisasi persis
   (GITHUB_BRIDGE §5).
2. Owner mengotorisasi tugas `INT-NN` secara langsung (MA-A3), atau
   menyatakan bahwa integrasi digabung ke tugas `MA`/`INT` berikutnya yang
   diotorisasi. Integrasi memperbarui `HANDOFF_STATE.md` (antrean,
   checkpoint aktif, riwayat PR), status/penghitung, dan menerapkan "Usulan
   perubahan berkas bersama".
3. Integrasi berjalan dari `main` terbaru, satu PR, lalu STOP seperti tugas
   lain.

### 8.4 Finalisasi checkpoint setelah merge tugas integrasi (tanpa siklus)

PR integrasi tidak dapat mencatat merge dan penerimaannya sendiri: keduanya
terjadi **setelah** isi PR dibekukan. Mewajibkan PR integrasi baru untuk
mencatatnya akan menimbulkan siklus tanpa akhir. Karena itu:

- **MA-I1 Tidak mengklaim lebih dulu.** HANDOFF_STATE di PR integrasi mencatat
  tugas itu sebagai `IN_REVIEW` dan gate yang bergantung padanya dengan status
  efektif saat PR ditulis (mis. `FAIL` atau `NOT RUN`). Target setelah merge
  ditulis terpisah sebagai target, bukan status.
- **MA-I2 Sumber bukti aktual setelah merge.** Sampai integrasi berikutnya,
  status tugas integrasi dan gate terkait ditentukan dari bukti GitHub, bukan
  dari HANDOFF_STATE:
  1. **Status tugas:** PR integrasi `merged: true` dan `merge_commit_sha` (API
     GitHub), ditambah pernyataan penerimaan owner pada Issue reservasinya
     sebelum Issue itu ditutup.
  2. **Sinkronisasi checkpoint (MA-G04):** pemeriksaan baca-saja pada `main`
     setelah merge yang membandingkan HANDOFF_STATE dengan API GitHub. Selisih
     yang diizinkan hanya perubahan yang lahir dari merge itu sendiri (status
     PR integrasi, merge commit, dan Issue reservasinya). Hasilnya dicatat
     owner atau auditor sebagai komentar pada Issue reservasi.
  3. **Review dan penerimaan (MA-G10):** verdict review independen dan
     pernyataan penerimaan owner yang tercatat di GitHub (komentar Issue
     reservasi atau PR).
- **MA-I3 Pencatatan tanpa siklus.** Hasil MA-I2 dibawa ke HANDOFF_STATE oleh
  tugas `INT`/`MA` berikutnya yang memang diotorisasi untuk keperluan lain,
  sebagai catatan historis. Tidak ada tugas integrasi yang dibuat hanya untuk
  mencatat finalisasi integrasi sebelumnya. Selama belum dibawa, catatan
  HANDOFF_STATE dianggap tertinggal (MA-A2) dan bukti GitHub yang berlaku.
- **MA-I4 Tanpa klaim penerimaan.** Tidak ada dokumen yang menyatakan suatu
  penerimaan atau gate PASS sebelum bukti MA-I2-nya ada di GitHub.

## 9. Quality gate MA dan gerbang aktivasi

### 9.1 Gate

| Gate | Isi | Bukti minimum |
|---|---|---|
| MA-G01 | Akses baca ChatGPT ke repositori | Kutipan berkas dari `main` dan dari branch PR, oleh ChatGPT |
| MA-G02 | Verifikasi merge PR #28 | `merged`, SHA merge, `main` = SHA itu |
| MA-G03 | Audit aturan lama | Tabel audit §10 |
| MA-G04 | Sinkronisasi checkpoint | HANDOFF_STATE cocok dengan `main`/GitHub |
| MA-G05 | Konsistensi GitHub Bridge V2 | Peran, STOP, integrasi, checkpoint, otorisasi, dan rujukan bagian sama di semua dokumen |
| MA-G06 | Kepemilikan berkas tanpa overlap | Pemeriksaan prefiks lingkup §4 dan reservasi terbuka §2.5 |
| MA-G07 | Uji handoff | Handoff nyata antara dua agen di platform berbeda (§7.1, termasuk fallback) |
| MA-G08 | Uji pencegahan konflik | Dua branch agen berbeda; MA-B4/MA-Q3 menolak path di luar lingkup; dua reservasi beririsan diselesaikan MA-R3 |
| MA-G09 | Verifikasi akses **berbasis peran** untuk agen wajib (ChatGPT, Claude, Codex) | Tabel §9.3 |
| MA-G10 | Review independen dan penerimaan owner | Verdict reviewer + keputusan owner atas dokumen Bridge V2 |

Status aktual setiap gate dicatat di [HANDOFF_STATE.md](HANDOFF_STATE.md)
§Status gate MA. Status hanya PASS, FAIL, atau NOT RUN (QUALITY_GATES §0). Simulasi atau
pemeriksaan statis di satu sesi **bukan** uji lintas platform; MA-G07–MA-G09
hanya PASS dengan bukti dari platform agen yang bersangkutan.

### 9.2 Dua status yang berbeda

| Status | Syarat | Akibat |
|---|---|---|
| **Dokumen Bridge V2 diterima** | PR MA-01 di-merge dengan kalimat persis + penerimaan owner (MA-G10) | Aturan V2 berlaku; **tidak** mengaktifkan produksi |
| **Kesiapan operasional multi-agent** | **Semua** MA-G01–MA-G10 PASS dengan bukti | Prasyarat aktivasi CB-3/CB-4 |

Aktivasi CB-3 atau CB-4 membutuhkan **ketiganya**: (1) kesiapan operasional
multi-agent, (2) otorisasi owner terpisah untuk tugas itu (MA-A1), dan
(3) quality gate kurikulum yang berlaku (QUALITY_GATES §4,
[CURRICULUM_TEMPLATES_CB0.md](CURRICULUM_TEMPLATES_CB0.md)). Gate MA yang
FAIL atau NOT RUN memblokir aktivasi.

### 9.3 MA-G09 berbasis peran

Agen wajib (keputusan owner MA-04, 2026-12-03): **ChatGPT, Claude, Codex**.
Gemini adalah reviewer eksternal **opsional** dan **bukan** prasyarat MA-G09.

| Agen | Status | Peran | Bukti wajib untuk MA-G09 | Tidak dipersyaratkan |
|---|---|---|---|---|
| ChatGPT | Wajib | Koordinator/auditor | Akses **baca** terverifikasi (kutipan dari `main` dan branch PR) | Akses tulis |
| Claude | Wajib | Contributor A | Akses **tulis**: buat branch, commit + push, buka (draft) PR — bukti URL/SHA | — |
| Codex | Wajib | Contributor B | Akses **tulis**: buat branch, commit + push, buka (draft) PR — bukti URL/SHA | — |
| Gemini | Opsional | Reviewer eksternal | — (bukan bagian MA-G09) | Akses baca dan tulis |

- MA-G09 PASS hanya bila bukti ketiga agen wajib terverifikasi dan revisi
  MA-04 diterima owner. Hasil uji Gemini (mis. RV-01) tidak memengaruhi
  MA-G09 dan tidak diubah secara historis.
- Bila Gemini (atau agen lain) kelak diotorisasi sebagai reviewer atau
  kontributor aktif, aksesnya diverifikasi sesuai perannya (baca untuk
  reviewer, tulis untuk kontributor) sebelum tugasnya `ACTIVE`; verifikasi
  itu tidak membuka ulang MA-G09 kecuali owner menetapkan agen itu wajib.
- Akses baca tidak pernah dihitung sebagai akses tulis.
- Batas: sesi Claude (akses admin teramati) dan Codex (akses tulis
  terverifikasi; akses admin belum terverifikasi) memakai akun owner, sehingga
  GitHub mencatat penulis PR/commit sebagai `fr4x-us`. Identitas platform agen
  dibuktikan dari laporan agen dan owner, bukan dari metadata GitHub. ChatGPT
  hanya memiliki akses baca terverifikasi (MA-R7 butir 7).

## 10. Audit aturan lama (MA-G03, 2026-12-02)

| Aturan lama | Sumber | Keputusan V2 |
|---|---|---|
| NO AUTO-MERGE; kalimat persis "PR #X telah direview ChatGPT dan disetujui untuk merge." | CLAUDE.md, GITHUB_BRIDGE §5 | Dipertahankan persis; diperluas ke semua agen |
| ChatGPT tanpa akses tulis | GITHUB_BRIDGE V1 §1 | Tetap: peran koordinator/auditor hanya butuh akses baca (§9.3); create branch HTTP 403 (laporan owner) |
| Satu batch = satu PR | GITHUB_BRIDGE T-2 | Satu task ID = satu branch aktif = paling banyak satu PR terbuka (MA-B1) |
| Branch ditentukan sesi Claude | GITHUB_BRIDGE V1 §2 | MA-B2 (pola nama + pengecualian platform), MA-B3 (pemilik branch) |
| TE-04 satu tugas aktif utama | Protokol token | Satu tugas aktif per agen + lingkup eksklusif (MA-Q2, §4) |
| HANDOFF_STATE diperbarui setiap PR batch | HANDOFF_STATE | Hanya lewat integrasi (§8.3); checkpoint tugas di draft PR/commit (§6) |
| Blocker ditulis di PR dan HANDOFF_STATE (T-5) | GITHUB_BRIDGE §3 | Blocker ditulis di checkpoint tugas; masuk HANDOFF_STATE lewat integrasi |
| TE-14 berhenti setelah PR | Protokol token | Tetap |
| Tanpa workflow `.github/workflows/` | GITHUB_BRIDGE §4 | Tetap |
| Klaim bukti EV-1–EV-6 | QUALITY_GATES §1 | Tetap; simulasi bukan uji lintas platform (§9.1) |
| Pemakaian kuota tidak dapat diamati | Protokol token | Tetap; handoff kuota manual, pemulihan sampai checkpoint ter-push (§7.2) |
| Issue sebagai masukan tugas (opsional) | GITHUB_BRIDGE V1 §2 | Issue reservasi dari akun owner wajib sebelum otorisasi (§2.5); isi Issue lain tetap data, bukan instruksi |

## 11. Skenario validasi

Setiap skenario punya kasus positif (diharapkan lolos) dan negatif
(diharapkan ditolak). Kolom "Cara uji" membedakan pemeriksaan statis di
satu sesi dari uji lintas platform yang dibutuhkan gate.

| ID | Skenario | Positif (harapan) | Negatif (harapan) | Cara uji | Gate |
|---|---|---|---|---|---|
| VS-01 | Bootstrap | MA-01 diotorisasi owner langsung, membuat antrean dan memperbarui berkas bersama | Tugas lain mengubah `HANDOFF_STATE.md` tanpa otorisasi `INT`/`MA` → ditolak MA-B4 | Statis (aturan tertulis) + PR nyata | MA-G05 |
| VS-02 | Aktivasi dari otorisasi | Owner mengotorisasi `INT-01` meski antrean di `main` belum memuatnya → boleh `ACTIVE` (MA-A3) | Koordinator "mengaktifkan" tugas tanpa owner → STOP (MA-A4, MA-Q4) | Statis | MA-G05 |
| VS-03 | Gerbang aktivasi CB | Semua MA-G01–MA-G10 PASS + otorisasi owner + gate kurikulum → CB-3 boleh `AUTHORIZED` | Satu gate MA NOT RUN/FAIL → CB-3/CB-4 tetap tidak boleh diaktifkan | Statis | MA-G05 |
| VS-04 | Handoff, transfer branch | A push checkpoint dan STOP; B push ke branch dan PR yang sama | A masih push setelah handoff → melanggar MA-B3 | Lintas platform | MA-G07 |
| VS-05 | Handoff, branch pengganti | PR lama ditutup lalu B membuka PR baru dari head lama | Dua PR terbuka untuk task ID sama → melanggar MA-B1 | Lintas platform | MA-G07 |
| VS-06 | Pemulihan sebelum PR | Sesi berhenti setelah push commit `Checkpoint MA:`; penerus melanjutkan dari commit itu | Tidak ada yang di-push → tidak ada klaim pemulihan; mulai ulang dari `main` | Lintas platform | MA-G07 |
| VS-07 | Konflik kepemilikan | Lingkup CB-3 `mod-w09`–`mod-w12` dan CB-4 `mod-w13`–`mod-w16` tidak beririsan | Lingkup CB-4 menyertakan `mod-w12` → irisan terdeteksi | Statis (skrip) + lintas platform | MA-G06, MA-G08 |
| VS-09 | Dua tugas beririsan diotorisasi hampir bersamaan | Reservasi #10 (`mod-w12/`) dan #11 (`mod-w12/`–`mod-w13/`) terbuka: tugas #10 boleh `ACTIVE`; setelah #10 ditutup, tugas #11 dengan reservasi baru boleh `ACTIVE` (tanpa deadlock) | Tugas #11 mulai bekerja selagi #10 terbuka → STOP (MA-R3); tugas tanpa Issue reservasi, atau Issue dibuat akun non-owner → STOP (MA-R1) | Statis (skrip) + lintas platform | MA-G06, MA-G08 |
| VS-10 | Draft PR bukan STOP | Agen membuka draft PR setelah commit pertama lalu melanjutkan; STOP saat PR siap review | Agen berhenti dan melapor "selesai" hanya karena draft PR dibuka → melanggar MA-C5 | Lintas platform | MA-G07 |
| VS-08 | Akses berbasis peran (agen wajib) | ChatGPT membuktikan baca; Claude dan Codex membuktikan branch, push, PR; MA-G09 tidak menunggu Gemini | Bukti baca dipakai untuk Claude/Codex → tidak sah; hasil Gemini dipakai sebagai syarat MA-G09 → tidak sah | Lintas platform | MA-G09 |
| VS-11 | Status pengujian scratch | MA-03.1 `TEST_COMPLETED`/`PASS` (PR ditutup tanpa merge) memenuhi dependensi MA-03.2; reservasi dilepas | Tugas uji ditandai `DONE`; `TEST_COMPLETED`/`FAIL` dipakai sebagai dependensi; hasil historis diubah → ditolak (MA-T2–MA-T5) | Statis | MA-G05 |

## 12. Produksi kurikulum paralel CB-3/CB-4 (INT-02)

Dasar: keputusan owner I54:K-1–K-5 dan revisi I54:K-2 R-A (Issue #54,
[DECISIONS_LOG.md](DECISIONS_LOG.md)); kontrak
[CURRICULUM_INTERMODULE_CONTRACT.md](CURRICULUM_INTERMODULE_CONTRACT.md).
Bagian ini **tidak** mengotorisasi CB-3 atau CB-4; setiap subtugas tetap
butuh otorisasi owner (MA-A1) dan reservasi (MA-R1–MA-R7).

| ID | Aturan |
|---|---|
| MA-P1 Satu PR per modul | Setiap modul W9–W16 adalah satu subtugas (`CB-3.1` = W9 … `CB-3.4` = W12; `CB-4.1` = W13 … `CB-4.4` = W16), satu branch, satu PR. Satu agen paling banyak satu subtugas `ACTIVE` (MA-Q2) |
| MA-P2 Reservasi per subtugas | Owner membuat Issue "Reservasi CB-x.y" per modul sebelum otorisasi, berisi lingkup `curriculum/mod-wNN/` dan, bila subtugas memegangnya, berkas matriks batch (I54:K-5). Reservasi dua aliran tidak beririsan sehingga dapat terbuka bersamaan (MA-R2) |
| MA-P3 Urutan dalam aliran | Claude: W9 → W10 → W11 → W12. Codex: W13 → W14 → W15 → (setelah syarat §3) W16. Subtugas berikutnya dalam aliran yang sama mulai dari `main` setelah PR sebelumnya merged; tidak memakai isi branch yang belum di-merge (§3) |
| MA-P4 Checkpoint | Commit pertama → push → draft PR (MA-C1); checkpoint per fase di deskripsi draft PR (MA-C3); STOP hanya saat PR siap review, blocker, atau handoff (MA-C5) |
| MA-P5 Bukti sebelum siap review | Di branch modul pada commit bersih: `python3 docs/validation/run_all.py --official` exit 0, `python3 docs/validation/check_w09_w16.py --require NN` berstatus **PASS**, `python3 docs/validation/build_matrix_w09_w16.py --write --matrix <matriks batch> --agent <agen pemilik>` dijalankan hanya untuk matriks miliknya lalu mode check `python3 docs/validation/build_matrix_w09_w16.py` lolos (INT02-F01), `git diff --check` bersih, dan daftar berkas berubah hanya di lingkup subtugas (MA-B4). Status `PARTIAL`/`NOT_PRODUCED` tidak boleh dilaporkan sebagai lolos |
| MA-P6 Review independen | Setiap PR modul direview ChatGPT (QC-01–QC-13, CA-01–CA-11, kontrak KA-01–KA-10). Gemini opsional (§9.3). Penerimaan modul hanya oleh owner; merge hanya dengan kalimat persis (GITHUB_BRIDGE §5) |
| MA-P7 Berkas bersama | Subtugas CB tidak mengubah kontrak, templat, keputusan, `docs/validation/`, HANDOFF_STATE, atau dokumen status. Kebutuhan perubahan ditulis di PR bagian "Usulan perubahan berkas bersama" dan diterapkan tugas `INT` berikutnya (§4.2, §8.3) |
| MA-P8 Jangkar penerimaan | PR modul **tidak** menulis penerimaannya sendiri: `module.yaml` tetap `status.owner_accepted: NO` tanpa blok `acceptance.historical` (validator menolak penerimaan tanpa jangkar, TPL-01a, R6-01). Penerimaan dicatat **atomik** oleh tugas `INT` jangkar (MA-P11): baris `WNN-ACC \| OWNER ACCEPTED` di DECISIONS_LOG, jangkar `docs/validation/trust/acceptance_anchors.yaml` (basis = merge commit PR modul, subjek "Merge pull request #N"), dan blok `acceptance` + `owner_accepted: YES` di `module.yaml` modul itu. Setelah berjangkar, validator membandingkan isi modul dengan baseline (TPL-01a) sehingga perubahan isi yang diterima tidak lolos diam-diam |
| MA-P9 Integrasi akhir (CB-R) | Setelah W16 diterima: satu tugas `INT` (CB-R) mencatat jangkar W16 (dan W14 bila belum), memperbarui penghitung 64/64, UW-26/UW-37, rencana produksi, dan HANDOFF_STATE; tidak ada subtugas CB yang mengubah penghitung bersama. CB-R **tidak** menjadi prasyarat W16, sehingga tidak ada dependensi melingkar |
| MA-P10 Konflik | Konflik di berkas bersama tidak diselesaikan di PR modul; PR modul STOP dan melapor (§8.2) |
| MA-P11 Jadwal integrasi jangkar (INT02-F02) | (1) **Antarmodul dalam satu aliran tidak butuh jangkar**: subtugas berikutnya (mis. W10 setelah W9, W14 setelah W13) hanya butuh PR sebelumnya `DONE` (merged) di `main` (§3, MA-P3); validator tidak memeriksa penerimaan modul sebelumnya, jadi tidak ada tugas jangkar di antara modul. (2) **Satu tugas jangkar wajib sebelum W16**: `INT` jangkar (usulan INT-03) dijalankan setelah W9–W12, W13, dan W15 merged dan diterima owner, dan **sebelum** CB-4.4 diotorisasi; validator menolak W16 bila salah satu jangkar itu belum ada (I54:K-1). W14 boleh ikut bila sudah diterima, tetapi bukan prasyarat. (3) Lingkup INT jangkar: `docs/validation/trust/acceptance_anchors.yaml`, `docs/DECISIONS_LOG.md`, `docs/HANDOFF_STATE.md`, dan `curriculum/mod-wNN/module.yaml` modul yang diterima saja; tidak beririsan dengan lingkup CB yang masih aktif, sehingga dapat berjalan oleh agen yang sedang tidak memegang subtugas tanpa menahan aliran lain. (4) INT jangkar tambahan sebelum W16 boleh (mis. setelah pilot W9/W13) tetapi tidak wajib. (5) CB-R (MA-P9) setelah W16 mencatat sisa jangkar; urutan: … → INT-03 → CB-4.4 (W16) → CB-R |
