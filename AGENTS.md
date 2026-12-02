# IT ZERO → HERO — AGENTS.md (titik masuk lintas AI)

Berkas ini untuk **semua** agen AI (ChatGPT, Claude, Codex, Gemini, dan
lainnya). Isinya hanya urutan baca dan rujukan; aturannya tidak diulang di
sini. Bila ada perbedaan, dokumen yang dirujuk yang berlaku.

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

- Pastikan tugas Anda punya task ID, status `AUTHORIZED`, dan lingkup
  eksklusif di antrean; bila tidak, STOP dan laporkan.
- Kerjakan di branch tugas sendiri, ubah hanya path lingkup tugas, buka satu
  PR, laporkan, lalu STOP. Jangan merge tanpa kalimat otorisasi persis dari
  owner (GITHUB_BRIDGE §5).
- Komunikasi dan laporan memakai Bahasa Indonesia.
