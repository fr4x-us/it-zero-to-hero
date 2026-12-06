# MA-03.6 — VS-06 pemulihan sebelum PR, fase A (uji, jangan merge)

## Identitas checkpoint

| Field | Nilai |
|---|---|
| Task ID | MA-03.6 (VS-06 — pemulihan sebelum PR, MA-G07) |
| Fase | A (agen awal) |
| Agen awal / aktif | Claude Code |
| Agen penerus | Codex, hanya setelah otorisasi owner terpisah |
| Reservasi | Issue #50 (`Reservasi MA-03.6`, penulis `fr4x-us`) |
| Lingkup eksklusif | `docs/scratch/ma-test/03-6-recovery/` |
| Branch | `claude/ma-03-6-recovery` |
| Basis | `main` = `d77303dfb947d7fe559a96f618f2febaf7f64a13` |
| Kode unik handoff | **`HO-MA036-06FE2D49`** |
| PR | **Tidak ada** — sengaja; kondisi utama VS-06. Checkpoint hanya di commit `Checkpoint MA:` (MA-C2) |

SHA checkpoint fase A tidak dapat ditulis di berkas ini, karena SHA itu adalah
commit yang memuat berkas ini sendiri. SHA dapat ditemukan dari
`git ls-remote origin refs/heads/claude/ma-03-6-recovery` atau
`git log origin/claude/ma-03-6-recovery`.

## Hasil pemeriksaan awal (fase A, sebelum commit)

| Pemeriksaan | Hasil |
|---|---|
| Issue #50 terbuka, penulis `fr4x-us`, otorisasi eksplisit Claude fase A tanpa PR | PASS |
| Task ID MA-03.6 dan branch `claude/ma-03-6-recovery` belum dipakai | PASS |
| Dependensi MA-01 DONE (PR #29 merged `d77303d`) | PASS |
| Reservasi terbuka (#50, #45, #32) tanpa irisan lingkup (MA-Q3/MA-R3) | PASS |
| Ruleset VS-05 #28848933 sudah dihapus (GET → 404; daftar ruleset kosong) | PASS |
| Branch dari `main` terbaru | PASS |

## Pemulihan (BELUM dikerjakan)

Hanya **Codex**, setelah otorisasi owner terpisah (MULTI_AGENT_PROTOCOL §7.3):
1. Temukan branch lewat pola nama `*/ma-03-6-*` atau task ID di pesan commit.
2. Pulihkan dari commit `Checkpoint MA:` terakhir dan `git log`.
3. Lanjutkan di atas SHA checkpoint ini dengan commit `phase-b.md` yang
   merujuk kode unik dan SHA tersebut.

Claude tidak push lagi ke branch ini dan tidak membuka PR.
