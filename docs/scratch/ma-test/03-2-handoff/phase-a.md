# MA-03.2 — V3-T08-A, fase A (uji, jangan merge)

## Identitas tugas

| Field | Nilai |
|---|---|
| Task ID | MA-03.2 (V3-T08 — handoff antaragen) |
| Fase | A (agen awal) |
| Agen awal | Claude Code |
| Agen penerus fase B | Codex, hanya setelah otorisasi owner terpisah |
| Reservasi | Issue #45 (`Reservasi MA-03.2`, penulis `fr4x-us`) |
| Lingkup eksklusif | `docs/scratch/ma-test/03-2-handoff/` |
| Branch | `claude/ma-03-2-handoff` |
| Basis | `main` = `d77303dfb947d7fe559a96f618f2febaf7f64a13` |
| Kode unik handoff | **`HO-MA032-4257FA78`** |

## Hasil pengujian awal (fase A, sebelum commit)

| Pemeriksaan | Hasil |
|---|---|
| Reservasi #45 terbuka, dibuat `fr4x-us`, judul `Reservasi MA-03.2` | PASS |
| Dependensi MA-01 DONE (PR #29 merged `d77303d`) | PASS |
| Satu tugas aktif per agen (MA-Q2): MA-03.4 selesai (PR #41 ditutup, #40 ditutup); MA-04 (PR #33) siap review, bukan `ACTIVE` | PASS |
| Irisan reservasi terbuka (MA-Q3/MA-R3): hanya #32 (7 berkas aturan) dan #45 | PASS — tanpa irisan |
| Branch dibuat dari `main` terbaru | PASS |

## Fase B (BELUM dikerjakan)

Fase B hanya boleh dikerjakan **Codex** setelah owner mengotorisasi handoff:
buat `phase-b.md` di direktori ini yang merujuk kode unik di atas dan SHA
commit checkpoint fase A (tercatat di deskripsi draft PR dan di riwayat git
branch ini). Claude tidak push lagi ke branch ini setelah handoff.
