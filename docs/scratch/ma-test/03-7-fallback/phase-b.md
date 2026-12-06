# MA-03.7 — VS-05, fase B2

Codex melanjutkan pengujian fallback dari checkpoint Claude Code sesuai
[reservasi #47](https://github.com/fr4x-us/it-zero-to-hero/issues/47).

- Kode handoff: `HO-MA037-C0A332C6`
- SHA checkpoint fase A: `f1f8c3d9adbc9336463748dd54d7a38ff7d1151a`
- Branch pengganti: `codex/ma-03-7-fallback`
- [PR fase A #48](https://github.com/fr4x-us/it-zero-to-hero/pull/48)
  ditutup tanpa merge pada `2026-12-06T03:47:38Z`.

## Bukti fase B1

Push normal ke branch lama ditolak GitHub dengan `GH013`,
`Cannot update this protected ref.`, dan exit code `1`. SHA remote
branch lama tetap sama sebelum dan sesudah uji, yaitu SHA checkpoint di atas.
[Ruleset #28848933](https://github.com/fr4x-us/it-zero-to-hero/rules/28848933)
tetap aktif. API rule-suites mengembalikan HTTP `403`
(`Resource not accessible by integration`).
