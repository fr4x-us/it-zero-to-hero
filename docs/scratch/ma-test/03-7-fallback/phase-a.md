# MA-03.7 — VS-05 fallback branch pengganti, fase A (uji, jangan merge)

## Identitas checkpoint

| Field | Nilai |
|---|---|
| Task ID | MA-03.7 (VS-05 — handoff dengan fallback branch pengganti, MA-G07) |
| Fase | A (agen awal) |
| Agen awal / aktif | Claude Code |
| Agen penerus fase B | Codex, hanya setelah otorisasi owner terpisah |
| Reservasi | Issue #47 (`Reservasi MA-03.7`, penulis `fr4x-us`) |
| Lingkup eksklusif | `docs/scratch/ma-test/03-7-fallback/` |
| Branch lama (fase A) | `claude/ma-03-7-fallback` |
| Branch pengganti (fase B) | `codex/ma-03-7-fallback`, dari SHA checkpoint fase A |
| Basis | `main` = `d77303dfb947d7fe559a96f618f2febaf7f64a13` |
| Kode unik handoff | **`HO-MA037-C0A332C6`** |

SHA checkpoint fase A tidak dapat ditulis di berkas ini, karena SHA itu adalah
commit yang memuat berkas ini sendiri. SHA tercatat di deskripsi draft PR
fase A dan di riwayat git branch `claude/ma-03-7-fallback`.

## Hasil pemeriksaan awal (fase A, sebelum commit)

| Pemeriksaan | Hasil |
|---|---|
| Issue #47 terbuka, penulis `fr4x-us`, otorisasi eksplisit Claude fase A | PASS |
| Task ID MA-03.7 belum dipakai issue/PR/branch lain | PASS |
| Dependensi MA-01 DONE (PR #29 merged `d77303d`) | PASS |
| Reservasi terbuka (#47, #45, #32) tanpa irisan lingkup (MA-Q3/MA-R3) | PASS |
| Satu tugas aktif Claude (MA-Q2): MA-03.2 dialihkan ke Codex; MA-04 siap review | PASS |
| Branch dari `main` terbaru; ruleset repository kosong | PASS |

## Fase B (BELUM dikerjakan)

Fase B hanya untuk **Codex**, setelah otorisasi owner terpisah dan setelah owner
mengaktifkan ruleset pada `refs/heads/claude/ma-03-7-fallback`:
1. Codex mencoba push ke branch lama; harapannya ditolak GitHub (GH013).
2. Owner menutup draft PR lama.
3. Codex membuat `codex/ma-03-7-fallback` dari SHA checkpoint fase A.
4. Codex membuat `phase-b.md` yang merujuk kode unik dan SHA checkpoint fase A,
   lalu membuka draft PR baru.

Claude tidak push lagi ke branch ini setelah fase A.
