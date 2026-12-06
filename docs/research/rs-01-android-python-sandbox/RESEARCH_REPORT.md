# RS-01 — Kelayakan runtime Python offline di Android

## Checkpoint awal

- Tugas dan lingkup: RS-01, Codex Contributor B, reservasi owner [#70](https://github.com/fr4x-us/it-zero-to-hero/issues/70), hanya `docs/research/rs-01-android-python-sandbox/`.
- Versi kerja: `codex/rs-01-android-python-sandbox` dari main `1da98590fe96abf4f966eadba61dd365bc2449b8`.
- Selesai: preflight MA-Q2, MA-Q3 dan MA-R3. PR #53, #55 dan #65 merged serta leluhur main, #64 ditutup, dan MA-G01–MA-G10 PASS tercatat di HANDOFF_STATE. PR terbuka #69 dan reservasi #68 milik jalur Claude; lingkupnya tidak beririsan.
- Fase: ACTIVE, kajian sumber primer. Sisa: perbandingan kandidat, threat model, rencana validasi dan register bukti.
- Keputusan kerja: jadikan kajian sebelumnya sebagai titik awal. Periksa pemuatan interpreter dalam layanan terisolasi, wewenang penghentian, kanal jaringan tak langsung, dan kelayakan TB-B terlebih dahulu.
- Blocker riset atau pendekatan gagal: tidak ada saat preflight. Pengujian runtime tetap belum diotorisasi.
- Aksi berikutnya: lengkapi lima dokumen, periksa scope dan diff, lalu siapkan satu PR untuk review independen. Berhenti setelah siap review atau bila ditemukan konflik kebijakan.
