# IT ZERO → HERO — AGENTS.md (titik masuk lintas AI)

Berkas ini untuk **semua** agen AI. Agen wajib: ChatGPT, Claude, Codex;
Gemini reviewer eksternal opsional; agen lain hanya bila diotorisasi owner.
Isinya hanya urutan baca dan rujukan; aturannya tidak diulang di sini. Bila ada perbedaan, dokumen yang dirujuk yang berlaku.

## Urutan baca

1. [`CLAUDE.md`](CLAUDE.md) — aturan proyek yang tidak dapat ditawar. Berlaku
   untuk **semua agen**, bukan hanya Claude.
2. [`docs/BLUEPRINT_LOCKED.md`](docs/BLUEPRINT_LOCKED.md) — keputusan produk
   terkunci (baca bagian yang relevan sebelum mengusulkan perubahan).
3. [`docs/GITHUB_BRIDGE.md`](docs/GITHUB_BRIDGE.md) — peran tiap agen (§1),
   alur tugas (§2), dan **NO AUTO-MERGE + kalimat otorisasi merge** (§5).
4. [`docs/MULTI_AGENT_PROTOCOL.md`](docs/MULTI_AGENT_PROTOCOL.md) — task ID,
   antrean, dependensi, kepemilikan berkas, branch, handoff, konflik,
   integrasi.
5. [`docs/PROJECT_MAP.md`](docs/PROJECT_MAP.md) — peta dokumen dan rute
   tugas R-01–R-10.
6. [`docs/HANDOFF_STATE.md`](docs/HANDOFF_STATE.md) — §Checkpoint aktif dan
   §Antrean multi-agent.
7. Spesifikasi tugas yang Anda terima, lalu hanya berkas dalam lingkup tugas.

Protokol efisiensi token TE-01–TE-14:
[`docs/AGENT_TOKEN_EFFICIENCY_PROTOCOL.md`](docs/AGENT_TOKEN_EFFICIENCY_PROTOCOL.md).
Standar bukti: [`docs/QUALITY_GATES.md`](docs/QUALITY_GATES.md) §1 (EV-1–EV-6).

## Sebelum mengubah apa pun

- Pastikan instruksi **owner** menyebut task ID, agen (Anda), lingkup
  eksklusif, dependensi, dan nomor Issue reservasi (MULTI_AGENT_PROTOCOL
  §2.1, §2.5). Pastikan Issue reservasi dibuat akun owner dan tidak kalah
  dari reservasi terbuka lain yang beririsan; periksa juga antrean di `main`
  dan PR terbuka (MA-Q3). Bila tidak
  terpenuhi, STOP dan laporkan.
- Kerjakan di branch tugas sendiri dan ubah hanya path lingkup tugas. Push
  setelah commit pertama, buka draft PR bila bisa, dan perbarui checkpoint di
  setiap transisi fase (MULTI_AGENT_PROTOCOL §6); sebelum PR ada, pakai commit
  `Checkpoint MA:`. Draft PR bukan akhir tugas. Paling banyak satu PR
  terbuka per tugas.
- Setelah deliverable selesai dan PR siap review: laporkan, lalu STOP. Jangan merge tanpa kalimat otorisasi
  persis dari owner (GITHUB_BRIDGE §5). Jangan mengubah `HANDOFF_STATE.md`
  atau berkas bersama lain kecuali tugas Anda `INT`/`MA` yang diotorisasi.
- Jangan membuat, mengubah, atau menutup Issue reservasi, dan jangan
  mengubah ruleset atau pengaturan keamanan repository; itu hanya dilakukan
  owner (keputusan MA-02, MULTI_AGENT_PROTOCOL MA-R7). Sesi Claude (akses
  admin teramati) dan Codex (akses tulis terverifikasi; akses admin belum
  terverifikasi) memakai kredensial akun owner, jadi larangan ini prosedural:
  GitHub tidak mencegahnya secara teknis. ChatGPT hanya memiliki akses baca
  terverifikasi.
- Komunikasi dan laporan memakai Bahasa Indonesia.
