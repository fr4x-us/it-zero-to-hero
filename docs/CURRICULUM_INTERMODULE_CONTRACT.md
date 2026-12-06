# IT ZERO → HERO — Kontrak Antarmodul Kurikulum W9–W16 (INT-02)

Status: **FINAL untuk produksi CB-3/CB-4** setelah PR INT-02 diterima owner ·
dokumentasi saja · tanpa kode aplikasi · tanpa materi W9–W16. Tanggal:
**2026-12-06**. Basis: `main` = `eb86a06` (merge PR #53). Reservasi:
Issue #54. Kode rujukan: `KA:`.

Kontrak ini mengatur **antarmuka** antarmodul W9–W16 agar CB-3 (Claude,
W9–W12) dan CB-4a (Codex, W13–W15) dapat diproduksi paralel, lalu CB-4b
(Codex, W16) memakai keduanya tanpa menebak. Kontrak ini **tidak** menulis
materi, soal, kunci, atau fixture modul mana pun.

## 0. Dasar, batas, dan urutan prioritas

| Sumber | Isi yang dipakai |
|---|---|
| [BLUEPRINT_LOCKED.md](BLUEPRINT_LOCKED.md) | 16 minggu/128 jam; fase 3 Python, fase 4 DB/web/Git/capstone; lab Python offline, SQL, HTML/CSS; test objektif; tanpa AI grading; runtime dan isolasi wajib divalidasi |
| D-31 ([CURRICULUM_CONTENT_DECISION_SHEETS.md](CURRICULUM_CONTENT_DECISION_SHEETS.md) §C) | SQ-1–SQ-9, HV-A + HT-1–HT-5, GS-A + GT-1–GT-4 |
| D-32 (idem §D, §E) | HA-A (jam per kategori), PB-A revisi F-08 (W9/W10) |
| D-33 ([PROJECT_RUBRIC_DECISION_SHEETS.md](PROJECT_RUBRIC_DECISION_SHEETS.md)) | MR-A, brief A.3 W9–W15, capstone CD-1–CD-5, B.1a, CR-1–CR-6, MC-1–MC-4, CG-B, CP-1–CP-6 |
| D-24, D-35, D-36 ([CU6_LAB_SCORING_DECISION_SHEET.md](CU6_LAB_SCORING_DECISION_SHEET.md)) | Kode hasil per test, `Σ tᵢ ≤ 3.000 ms`, isolasi LX-6, umpan balik test tersembunyi HF-A |
| D-39, QC-13 ([CURRICULUM_TEMPLATES_CB0.md](CURRICULUM_TEMPLATES_CB0.md) §3b) | Cakupan konsep wajib hibrida |
| I54:K-1–K-5 + revisi I54:K-2 (R-A) (Issue #54; [DECISIONS_LOG.md](DECISIONS_LOG.md)) | Produksi paralel, kontrak I/O, kontrak topik, CPython/SQLite desktop untuk validasi, matriks terpisah |

**Kode ID.** Keputusan owner Issue #54 ditulis `I54:K-1`–`I54:K-5` dan
`I54:K-2 R-A` (aturan rujukan UW-44, DECISIONS_LOG): `K-1`–`K-5` tanpa kode
di DECISIONS_LOG §Catatan konsistensi adalah ID lama yang berbeda.

Urutan prioritas bila ada pertentangan: instruksi owner > blueprint >
keputusan owner D-xx/K-x > **kontrak ini** > templat CB-0 > catatan penyusun.
Kontrak ini **tidak** mengubah keputusan terkunci; setiap butir yang
melampaui teks keputusan ditandai "rincian kontrak (I54:K-3)" dan hanya
mempersempit atau merinci, tidak memperluas.

**Konflik kebijakan yang ditemukan dan diselesaikan:** rekomendasi awal I54:K-2
("keluaran W9 memakai bilangan bulat atau `//`; float hanya setelah format
W10") bertentangan dengan D-32 (PB-A: W9 memuat `/` dan `float()`) dan D-33
(brief W9 "kalkulator konversi satuan" memakai `float()`). Owner memilih
**R-A** (2026-12-06): D-32/D-33 tidak berubah; keluaran float di W9 diizinkan
dengan fixture yang representasi float-nya sederhana dan diverifikasi
CPython desktop; `round()`/f-string tidak diwajibkan di W9 (KA-02.6).

**Batas verifikasi.** Validasi kontrak dan butir memakai CPython dan SQLite
**desktop** (I54:K-4) sebagai alat review dokumentasi. Itu **bukan** verifikasi
runtime Android: O-04, LB-2, PY:F-01–F-15, mekanisme SQL/WebView/simulator Git
di aplikasi tetap **NOT VERIFIED**.

**Perubahan kontrak.** Hanya lewat tugas `INT`/`MA` yang diotorisasi owner
(MULTI_AGENT_PROTOCOL §4.2). Tugas CB yang membutuhkan perubahan menulisnya di
bagian PR "Usulan perubahan berkas bersama" dan **tidak** menyimpang sendiri.
Versi kontrak: `1.0`; berkas mesin: [`docs/validation/topic_contract.yaml`](validation/topic_contract.yaml)
dan [`docs/validation/modules_w09_w16.yaml`](validation/modules_w09_w16.yaml);
konsistensi dokumen ↔ berkas mesin diperiksa otomatis (`test_w09_w16.py`).

## 1. Matriks KA-01–KA-10

| ID | Kontrak | Pemasok → pemakai | Dasar | Diperiksa otomatis oleh |
|---|---|---|---|---|
| KA-01 | Subset Python per minggu (sintaks, builtin, metode) dan larangan global | W9→W10→W11→W12→W16 | D-32 PB-A; I54:K-3 | `w916_lib.python_topic_errors` (AST) pada solusi acuan dan blok `code` |
| KA-02 | Kontrak I/O lab Python: stdin, normalisasi stdout, `input()` tanpa prompt, float (R-A) | W9–W12, W16 | I54:K-2 (revisi R-A); D-24 §5; D-36 | `normalize_stdout`, `float_token_errors`, eksekusi solusi acuan CPython |
| KA-03 | Kontrak test fungsi (pemanggilan, nilai kembali, tipe) | W12→W16 | I54:K-2; D-33 CR-2 | `run_python_call` + perbandingan nilai dan tipe |
| KA-04 | Fitur SQL wajib diajarkan W13 dan format pemeriksaan SQL | W13→W16 | D-31 SQ-1–SQ-9; D-33 CD-2/B.1a | `sql_check_errors` (SQLite desktop), deteksi tie-break |
| KA-05 | GS-A: subset perintah, nama branch/berkas, aturan keadaan | W15→W16 | D-31 GT-1–GT-4; D-33 CD-4/CR-5 | Simulator `GitModel` + aturan keadaan |
| KA-06 | Jembatan notasi W8 (`A[i]` mulai 1, `←`) → Python (indeks 0, `=`) | W8→W9/W10 | D-01 M-02; W8 `module.yaml` `notation` | Pemeriksaan keberadaan jembatan di pelajaran (STRUKTUR) |
| KA-07 | Pemetaan Boolean W6 → `True`/`False`, `and`/`or`/`not` | W6→W10/W11 | D-32 (W10 `bool`, W11 kondisi) | Pemeriksaan keberadaan jembatan di pelajaran (STRUKTUR) |
| KA-08 | Pesan error: nama tipe + nomor baris; tanpa `try`/`except`; versi Python tidak dikunci | W9–W12, W16 | D-32; D-33 CD-1; O-04 OPEN | AST (larangan `Try`), pemindai teks pesan error spesifik versi |
| KA-09 | Glosarium istilah Indonesia–Inggris bersama | W9–W16 | CC-03 (CA-07) | Glosarium pelajaran memakai istilah kanonik (STRUKTUR) |
| KA-10 | Antarmuka capstone: fungsi, tipe kembali, urutan laporan, cakupan validasi tanggal | W10/W11/W12/W13/W15→W16 | D-33 CD-1–CD-5, CR-1–CR-6; I54:K-3 | Pemeriksaan rubrik W16 + AST topik W9–W12 |

Bagian berikut adalah isi normatif; "wajib" berarti PR modul ditolak bila
tidak dipenuhi.

## 2. KA-01 — Subset Python per minggu

Topik **kumulatif**: setiap minggu boleh memakai semua yang sah di minggu
sebelumnya. Butir **bernilai** (teori, concept, lab, proyek) dan solusi acuan
hanya boleh memakai topik minggu itu atau sebelumnya (CCD-AC-10). Pelajaran
boleh **menyebut** konsep berikutnya sebagai pratinjau tanpa menilainya.

| Minggu | Sintaks yang sah (baru) | Builtin baru | Metode baru | Dasar |
|---|---|---|---|---|
| W9 | Pernyataan ekspresi, pemberian nilai `=`, nama variabel, literal `int`/`float`/`str`, operator `+ - * / // % **` dan unary `-`/`+`, komentar `#` | `print`, `input`, `int`, `float` | — | PB-A W9 topik 1–7 |
| W10 | Indeks dan slicing `[ ]`, literal list `[...]` dan dict `{k: v}`, f-string (termasuk penentu format `:.Nf` sebagai bagian f-string), operator keanggotaan `in` | `type`, `str`, `bool`, `len` | `upper`, `strip`, `split`, `isdigit`, `append`, `keys`, `values` | PB-A W10 topik 1–7 |
| W11 | `if`, `if`–`else`, `if`–`elif`–`else`, kondisi bersarang; perbandingan `== != < <= > >=`; logika `and`, `or`, `not`; `not in` | — | — | Kerangka W11 "Kondisi" (D-01 M-02); rincian kontrak (I54:K-3) |
| W12 | `while`, `for` (atas list, string, `range`), pemberian nilai gabungan `+=`/`-=`, fungsi `def` tingkat modul dengan parameter posisi dan `return`; debugging (membaca traceback, penelusuran dengan `print`, kasus uji) | `range` | — | Kerangka W12 "Loop, fungsi, debugging" (D-01 M-02); brief W12 (D-33); rincian kontrak (I54:K-3) |
| W13–W15 | Tidak ada Python baru (SQL, HTML/CSS, Git) | — | — | Kerangka fase 4 |
| W16 | Gabungan W9–W12; **tanpa** topik Python baru | — | — | D-33 CD-1; CP-5 |

**Larangan global W9–W16** (butir bernilai dan solusi acuan): `try`/`except`/
`finally`/`raise` (D-32, CD-1), `import`/`from … import`, `lambda`,
comprehension (list/dict/set/generator), `class`, `with`, `global`/`nonlocal`,
`assert`, `break`, `continue`, `pass`, ekspresi kondisional `a if c else b`,
fungsi bersarang, argumen kata kunci/default/`*args`, `del`, `is`/`is not`,
literal `None` (tidak diajarkan), builtin lain (`sum`, `max`,
`min`, `sorted`, `round`, `abs`, `enumerate`, `zip`, `open`, `eval`, `exec`,
dst.), dan metode lain (`lower`, `join`, `get`, `items`, `sort`, `format`,
dst.). `round()` **tidak** termasuk subset W9–W16 (R-A); pembulatan tampilan
memakai penentu format f-string mulai W10.

**Blok kode di butir.** Kode Python lebih dari satu baris di butir bernilai
ditulis di field `code` (string) agar dapat diperiksa AST; kode di `stem`
hanya boleh satu ekspresi pendek. Kode yang sengaja salah (soal menemukan
kesalahan) ditandai `code_intentionally_invalid: true` dan dikecualikan dari
pemeriksaan sintaks, tetapi tetap tidak boleh memakai topik di luar minggu.

**Blok kode di pelajaran.** Blok ```` ```python ```` di pelajaran diperiksa
terhadap subset minggu itu. Pratinjau topik berikutnya ditandai komentar
`# KA-PRATINJAU` dan contoh yang sengaja salah ditandai `# SENGAJA-SALAH`;
keduanya dikecualikan dari pemeriksaan subset.

Berkas mesin: `topic_contract.yaml` → `python.weeks` dan `python.forbidden_nodes`.

## 3. KA-02 — Kontrak I/O lab Python (I54:K-2, revisi R-A)

| ID | Aturan |
|---|---|
| KA-02.1 | Program menerima input lewat **stdin**, satu nilai per baris. Test menulis `stdin` sebagai daftar baris; setiap baris diakhiri `\n` saat dijalankan |
| KA-02.2 | Lab dan proyek **bernilai** memanggil `input()` **tanpa argumen prompt**. Pelajaran boleh menunjukkan `input("Nama: ")` sebagai contoh tidak dinilai dan wajib menjelaskan bahwa teks prompt ikut tercetak ke output |
| KA-02.3 | Normalisasi stdout sebelum dibandingkan (pelajar dan acuan diperlakukan sama): `\r\n` dan `\r` → `\n`; spasi/tab di **akhir setiap baris** dibuang; baris kosong di **akhir** keluaran dibuang. Spasi di awal dan di tengah baris, huruf besar/kecil, dan tanda baca **signifikan**. Lalu dibandingkan persis dengan `expected_stdout` (juga dinormalisasi) |
| KA-02.4 | stderr tidak dibandingkan. Error runtime/sintaks = `FAIL_ERROR`; batas waktu = `FAIL_TIMEOUT`; > 64 KB = `FAIL_OUTPUT_LIMIT` (CU-6 §5, D-24); tidak ada kode hasil baru |
| KA-02.5 | Setiap test lab kode memiliki `test_index` (1..n, berurutan, deterministik), `visibility` (`visible`/`hidden`), `t_ms` (bilangan bulat > 0) dengan `Σ t_ms ≤ 3.000` per varian aktivitas (D-24/D-35), dan `points` bilangan bulat ≥ 1. Test `hidden` wajib `case_description` yang tidak memuat baris stdin atau baris output yang diharapkan (D-36 HF-A) |
| KA-02.6 | **Float (R-A).** Keluaran float diizinkan sejak W9. Fixture dipilih agar setiap bilangan desimal pada output yang diharapkan berbentuk sederhana: tanpa notasi eksponen dan **paling banyak 3 angka di belakang titik** (mis. `150.0`, `2.5`, `0.125`; bukan `98.60000000000001`). Kesesuaian dibuktikan dengan **menjalankan solusi acuan di CPython desktop** (I54:K-4) dan membandingkan hasilnya dengan `expected_stdout`. `round()` dan f-string **tidak** diwajibkan di W9; f-string (termasuk `:.Nf`) mulai W10; `round()` tidak termasuk subset (KA-01) |
| KA-02.7 | Tanpa keacakan, waktu nyata, berkas, atau jaringan dalam lab bernilai (LB-5, D-08). Lab kode tidak memakai `import` (KA-01) |
| KA-02.8 | Setiap test memiliki solusi acuan (`reference_solution`, khusus penilai, V-E) yang lulus semua test bernilainya di CPython desktop; dan setiap varian memiliki minimal satu `negative_examples` (program salah yang masuk akal) yang **gagal** pada minimal satu test bernilai, agar test tidak lolos untuk program yang hanya mencetak nilai tetap |
| KA-02.9 | Konten benar di mode TB-B dan TB-A (LX-6): setiap test menjalankan program dari awal dengan stdin sendiri; test tidak bergantung pada test lain |

Format: Lampiran A.1.

## 4. KA-03 — Kontrak test fungsi (W12, W16)

| ID | Aturan |
|---|---|
| KA-03.1 | Lab/proyek berbasis fungsi menetapkan **tanda tangan tetap** (`nama(param1, param2)`) di instruksi pelajar. Kode pelajar hanya berisi definisi fungsi (dan komentar); tanpa `input()`/`print` di tingkat modul |
| KA-03.2 | Test memanggil fungsi dengan argumen literal (`args`: daftar nilai YAML: bilangan bulat, desimal, teks, boolean, list, dict) dan membandingkan **nilai kembali** dengan `expected_return` memakai kesamaan nilai **dan** tipe (bilangan bulat ≠ desimal ≠ boolean; `True` ≠ `1`); list dibandingkan berurutan dan dict dibandingkan **beserta urutan kunci** (urutan sisipan, KA-10.3) |
| KA-03.3 | Keluaran `print` di dalam fungsi diabaikan untuk test fungsi; fungsi yang tidak mengembalikan nilai (mengembalikan `None`) gagal bila `expected_return` bukan `null` |
| KA-03.4 | Setiap test fungsi juga tunduk pada KA-02.4, KA-02.5, KA-02.8, KA-02.9 |
| KA-03.5 | Test fungsi membuktikan **perilaku**, bukan pemakaian konstruksi tertentu (CB-0 §4; CR-2) |

## 5. KA-04 — SQL W13 → W16

**Fitur wajib diajarkan dan dinilai di W13** (subset SQ-1): `SELECT`, `FROM`,
alias kolom `AS`, `WHERE` dengan `= <> < <= > >=`, `AND`/`OR`/`NOT`,
`IS NULL`/`IS NOT NULL`, `ORDER BY` beberapa kunci `ASC`/`DESC`, `LIMIT`,
`DISTINCT`, agregat `COUNT`/`SUM`/`AVG`/`MIN`/`MAX`, `GROUP BY`, `HAVING`,
`INNER JOIN`, `LEFT JOIN`, `ROUND(ekspresi, n)` (SQ-6), `INSERT`, `UPDATE`,
`DELETE`, `CREATE TABLE` sederhana.

**Kebutuhan capstone (D-33 CD-2) yang harus sudah dinilai di W13:** `SUM` +
`GROUP BY` + alias (Q1), `LEFT JOIN … WHERE … IS NULL` (Q2), `ORDER BY` dua
kunci dengan arah berbeda + `LIMIT` dengan tie-break (Q3).

| ID | Aturan |
|---|---|
| KA-04.1 | Dialek SQLite; fitur di luar daftar ditolak (window function, `RIGHT`/`FULL JOIN`, `WITH`, `UNION`, subquery, `ATTACH`, `PRAGMA`, trigger/view/index) (SQ-1, SQ-9) |
| KA-04.2 | Fixture W13 bertema toko (SQ-2): `pelanggan`, `produk`, `pesanan`, `item_pesanan`, ≤ 50 baris per tabel, memuat `NULL`, duplikat, dan baris tanpa pasangan; fixture terlihat dan tersembunyi berbeda data, skema sama (SQ-3) |
| KA-04.3 | Fixture capstone memakai skema B.1a (`modul`, `sesi`) persis; nilai bilangan bulat (D-33) |
| KA-04.4 | Perbandingan hasil: jumlah dan urutan kolom; nama kolom hanya bila soal meminta alias (SQ-4); berurutan bila `order_required: true`, multiset bila tidak (SQ-5); `NULL` = `NULL`, kelas nilai dibedakan, real hanya lewat `ROUND` dan dibandingkan sebagai teks dengan tepat `n` desimal (SQ-6) |
| KA-04.5 | `order_required: true` wajib memakai `ORDER BY` dengan urutan penuh. Validator menjalankan ulang query acuan dengan **urutan penyimpanan baris dibalik** (nilai kolom sama, `PRIMARY KEY` dilepas, `reverse_unordered_selects` aktif); hasil yang berubah = tie-break kurang (SQ-5, ditolak). Deteksi ini empiris: tie yang tidak muncul pada fixture tetap wajib diperiksa reviewer |
| KA-04.6 | DML dinilai dari keadaan tabel setelah eksekusi pada database latihan yang di-reset (SQ-8) |
| KA-04.7 | Setiap pemeriksaan memiliki query acuan dan minimal satu `negative_examples` (query salah yang masuk akal) yang menghasilkan hasil berbeda pada minimal satu fixture |

Format: Lampiran A.2.

## 6. KA-05 — Git GS-A W15 → W16

| ID | Aturan |
|---|---|
| KA-05.1 | Model GS-A (D-31): working tree, staging, commit, branch, `HEAD`; bukan Git asli; tanpa jaringan |
| KA-05.2 | Subset perintah identik W15 dan W16 (GT-2): `git init`, `git status`, `git add <berkas>`, `git add .`, `git commit -m "<pesan>"`, `git log`, `git branch <nama>`, `git switch <nama>`, `git merge <nama>`; menyunting isi berkas adalah aksi terpisah (`edit`). Perintah lain ditolak |
| KA-05.3 | Nama branch utama `main`; branch fitur bernama `fitur` (W15 brief A.3) kecuali soal menyebut nama lain; nama berkas teks `README.txt`, program capstone `program.py` (D-33 CR-5) |
| KA-05.4 | Merge: fast-forward bila `HEAD` leluhur sumber; tiga arah bila bercabang; konflik bila kedua sisi mengubah berkas yang sama secara berbeda dari basis → penanda `<<<<<<< HEAD`, `=======`, `>>>>>>> <nama>`; penyelesaian = `edit` + `add` + `commit` (commit merge berinduk dua) |
| KA-05.5 | Penilaian berdasarkan **keadaan akhir** (GT-3), bukan teks perintah: jumlah commit yang dapat dicapai dari branch, keberadaan branch, branch fitur punya commit sendiri, branch di-merge, tidak ada penanda konflik, isi berkas pada commit ujung |
| KA-05.6 | GitHub (remote, push, pull, PR) hanya konsep dan simulasi tanpa jaringan; tidak dinilai sebagai interaksi nyata (GT-4) |
| KA-05.7 | Setiap pemeriksaan memiliki urutan langkah acuan yang memenuhinya dan minimal satu urutan negatif yang gagal |

Format: Lampiran A.4.

## 7. KA-06 — Jembatan notasi W8 → Python

W8 memakai notasi kertas `A[i]` **mulai 1** dan `←` untuk pemberian nilai
(`curriculum/mod-w08/module.yaml`, field `notation`). Python memakai indeks
**mulai 0** dan `=`. Wajib:

| ID | Aturan |
|---|---|
| KA-06.1 | Pelajaran W9 yang memperkenalkan pemberian nilai menjelaskan `←` (W8) = `=` (Python) dan bahwa `=` bukan perbandingan |
| KA-06.2 | Pelajaran W10 yang memperkenalkan indeks list/string menjelaskan perbedaan `A[1]` (W8, elemen pertama) dan `a[0]` (Python, elemen pertama) dengan contoh berdampingan |
| KA-06.3 | Butir bernilai W10–W12 tidak memakai notasi W8 tanpa menyebut konversinya |
| KA-06.4 | Front matter pelajaran yang memuat jembatan mencantumkan `bridges: [KA-06]` agar dapat diperiksa |

## 8. KA-07 — Jembatan Boolean W6 → Python

| ID | Aturan |
|---|---|
| KA-07.1 | Pelajaran W10 (`bool`) memetakan nilai W6 1/0 dan BENAR/SALAH ke `True`/`False` |
| KA-07.2 | Pelajaran W11 memetakan operator W6 (AND, OR, NOT; tabel kebenaran) ke `and`, `or`, `not` dan menegaskan prioritas `not` > `and` > `or` |
| KA-07.3 | Tidak ada format jawaban ekspresi Boolean bebas baru (entri Boolean OPEN, catatan CB-2); jawaban memakai format TF/CE yang ada atau test kode |
| KA-07.4 | Front matter pelajaran yang memuat jembatan mencantumkan `bridges: [KA-07]` |

## 9. KA-08 — Error, exception, dan versi Python

| ID | Aturan |
|---|---|
| KA-08.1 | Tidak ada `try`/`except`/`finally`/`raise` di W9–W16, termasuk capstone (D-32, CD-1). `ValueError` dari konversi gagal **dibaca**, tidak ditangani (PB-A W10) |
| KA-08.2 | Materi dan butir tentang pesan error hanya menilai **nama tipe** (`SyntaxError`, `NameError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, `ZeroDivisionError`) dan **nomor baris**; teks lengkap pesan yang berbeda antarversi (mis. saran "Did you mean") tidak dinilai |
| KA-08.3 | Versi Python aplikasi belum ditetapkan (O-04 OPEN; rencana menyebut 3.10–3.15). Konten harus benar di CPython ≥ 3.10; validator mencatat versi CPython desktop yang dipakai |
| KA-08.4 | Validasi masukan di capstone dan W10–W12 memakai pemeriksaan sebelum konversi (`isdigit`, `len`, perbandingan) sehingga konversi tidak gagal (KA-10) |

## 10. KA-09 — Glosarium bersama

Istilah kanonik (Indonesia — Inggris) yang **wajib** dipakai seragam oleh
CB-3 dan CB-4. Istilah baru boleh ditambah di glosarium pelajaran, tetapi
istilah di bawah tidak boleh diterjemahkan berbeda.

| Indonesia | Inggris |
|---|---|
| program | program |
| penerjemah (interpreter) | interpreter |
| variabel | variable |
| pemberian nilai | assignment |
| tipe data | data type |
| bilangan bulat | integer (`int`) |
| bilangan desimal | floating-point number (`float`) |
| teks (string) | string (`str`) |
| nilai Boolean | Boolean value (`bool`) |
| konversi tipe | type conversion |
| daftar (list) | list |
| kamus (dict) | dictionary (`dict`) |
| kunci | key |
| indeks | index |
| kondisi | condition |
| percabangan | branching |
| perulangan | loop |
| fungsi | function |
| parameter | parameter |
| argumen | argument |
| nilai kembali | return value |
| galat (error) | error |
| penelusuran balik | traceback |
| awakutu (debugging) | debugging |
| kasus uji | test case |
| kueri | query |
| tabel | table |
| baris | row |
| kolom | column |
| kunci primer | primary key |
| penggabungan tabel | join |
| elemen | element |
| atribut | attribute |
| selektor | selector |
| deklarasi | declaration |
| repositori | repository |
| area staging | staging area |
| commit | commit |
| cabang Git (branch) | branch (Git) |
| penggabungan cabang (merge) | merge |
| konflik | conflict |

Glosarium pelajaran (TPL-04, tabel `| Istilah | Bahasa Inggris | Arti |`) memakai
pasangan di atas bila istilahnya muncul; pembanding mengabaikan huruf besar/kecil
dan keterangan dalam kurung (mis. "Teks" = "teks (string)"). Istilah yang sudah dipakai W1–W8
dipertahankan: "pemberian nilai" (W8), "nilai Boolean" (W6), "perulangan"
(W7/W8), "kasus uji" (W7), "variabel" (W5). "Cabang" pada flowchart W8 berarti
cabang keputusan; cabang Git selalu ditulis "cabang Git (branch)". Validator
memeriksa: bila baris glosarium memakai istilah Inggris kanonik, istilah
Indonesianya harus kanonik (dan sebaliknya).

## 11. KA-10 — Antarmuka capstone W16

D-33 menetapkan tema, deliverable, rubrik, dan nama fungsi. Rincian berikut
(I54:K-3) menetapkan **tipe dan perilaku** agar W10–W12 mengajarkan semua yang
dibutuhkan dan W16 tidak memakai topik baru.

| ID | Aturan |
|---|---|
| KA-10.1 | `parse_line(baris)` → `dict` dengan kunci `"tanggal"`, `"modul"`, `"menit"` bernilai **teks** apa adanya (setelah `strip`) bila `baris.split(";")` menghasilkan tepat 3 bagian; selain itu → `{}` (dict kosong). Tanpa `None` (tidak diajarkan) |
| KA-10.2 | `validasi(record)` → `bool`. `True` hanya bila record tidak kosong; `tanggal` berbentuk `YYYY-MM-DD` (panjang 10, karakter ke-5 dan ke-8 `-`, bagian lain angka menurut `isdigit`); `modul` berbentuk `W01`–`W16`; `menit` angka menurut `isdigit` dan nilainya > 0. **Hanya format**; validitas kalender (mis. 30 Februari) **tidak** diperiksa |
| KA-10.3 | `total_per_modul(records)` → `dict` modul → total menit (`int`) dari record yang valid saja, dengan urutan kunci = **urutan kemunculan pertama** (urutan sisipan dict, diajarkan W10). Tidak memakai `sorted` |
| KA-10.4 | `buat_laporan(records)` → `list` berisi `str`, satu baris per modul dalam urutan KA-10.3; isi baris dibentuk dengan f-string atau penggabungan teks (W10). Bila tidak ada record valid → list kosong `[]`. Bentuk teks baris ditetapkan W16 dan wajib sama di instruksi dan test |
| KA-10.5 | Pengecekan dan akumulasi memakai `if k in d` / pemberian nilai (W10–W11) dan perulangan `for` (W12); tanpa `get`, `items`, `sum`, `max`, `sorted` (KA-01) |
| KA-10.6 | Kasus CR-3 (baris kosong, kolom kurang, menit bukan angka, tanggal salah format, data kosong) diuji lewat KA-10.1–KA-10.4 tanpa exception |
| KA-10.7 | SQL CD-2 (Q1–Q3) memakai skema B.1a dan fitur KA-04; Git CD-4/CR-5 memakai KA-05 |
| KA-10.8 | Topik yang dibutuhkan capstone dan modul yang wajib menilainya: `split`, `strip`, `isdigit`, `len`, indeks/slicing teks, dict, list, `append`, f-string (W10); kondisi dan `and`/`or`/`not` (W11); `for`, `def`/`return` (W12); `SUM`/`GROUP BY`/`LEFT JOIN`/`IS NULL`/`ORDER BY`/`LIMIT` (W13); GS-A (W15). W16 diproduksi hanya setelah modul pemasok ini `DONE` (merged) dan diterima (I54:K-1) |

## 12. Ketergantungan produksi (I54:K-1) dan kepemilikan (I54:K-5)

| Tugas | Agen | Lingkup eksklusif | Boleh mulai | Bergantung pada kontrak |
|---|---|---|---|---|
| CB-3.1–CB-3.4 (W9–W12) | Claude | `curriculum/mod-w09/`–`mod-w12/`, `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` | Setelah INT-02 merged + otorisasi owner + reservasi per subtugas | KA-01–KA-03, KA-06–KA-09; KA-10.8 (W10–W12 wajib mengajarkan kebutuhan capstone) |
| CB-4.1–CB-4.3 (W13–W15) | Codex | `curriculum/mod-w13/`–`mod-w15/`, `docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md` | Sama; **paralel** dengan CB-3 (I54:K-1) | KA-04, KA-05, KA-09; tidak mengasumsikan pengetahuan Python |
| CB-4.4 (W16, CB-4b) | Codex | `curriculum/mod-w16/`, `docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md` | Hanya setelah W9–W12, W13, dan W15 **DONE** (merged), diterima owner, dan dijangkarkan INT-03 (I54:K-1, MA-P11) | KA-01–KA-05, KA-08, KA-10 |

Prosedur reservasi, satu PR per modul, checkpoint, review, dan integrasi:
[MULTI_AGENT_PROTOCOL.md](MULTI_AGENT_PROTOCOL.md) §12.

**Jadwal integrasi jangkar penerimaan (INT02-F02, MA-P8/MA-P11):**

```
Claude: CB-3.1 W9 → CB-3.2 W10 → CB-3.3 W11 → CB-3.4 W12 ─┐
Codex:  CB-4.1 W13 → CB-4.2 W14 → CB-4.3 W15 ─────────────┼─► INT-03 jangkar (W9–W13, W15; W14 opsional) ─► CB-4.4 W16 ─► CB-R (jangkar W16 [+W14], 64/64)
```

- Antarmodul dalam satu aliran hanya butuh PR sebelumnya merged, **tanpa** jangkar.
- PR modul tidak menulis penerimaannya; INT-03 mencatat penerimaan atomik (DECISIONS_LOG + jangkar + `module.yaml`).
- W16 ditolak validator sampai jangkar W9–W12, W13, W15 ada; CB-R sesudah W16, bukan prasyaratnya (tanpa siklus).

## 13. Kontrak validasi dokumentasi (I54:K-4)

| Status modul (validator) | Arti | Boleh diklaim |
|---|---|---|
| `NOT_PRODUCED` | Folder modul belum ada | Tidak ada klaim isi atau cakupan |
| `PARTIAL` | Folder ada tetapi berkas wajib, solusi acuan, test negatif, atau data cakupan belum lengkap; pemeriksaan hanya berjalan pada bagian yang ada | Bukan PASS; tidak boleh diajukan siap review |
| `FAIL` | Ada pemeriksaan yang gagal | Bukan PASS |
| `PASS` | Semua berkas wajib ada, semua pemeriksaan STRUKTUR/HITUNG lulus, dan data cakupan QC-13 lengkap dengan semua konsep PASS | Lolos pemeriksaan **dokumentasi penulis**; bukan review independen, bukan penerimaan owner, bukan verifikasi runtime |

Hanya `PASS` yang boleh disebut "lolos validator". Penerimaan modul tetap
butuh review independen dan penerimaan owner (CA-11, TPL-01a).

## Lampiran A — Format pemeriksaan (khusus penilai, V-E)

Semua field di bawah ada di `lab/act-NN/checks.yaml` atau
`project/rubric.yaml`, kelas V-E (CB-0 §1a). Satu pemeriksaan bernilai =
satu entri `checks[]` dengan `check_id` sesuai konvensi CB-0 §2.

### A.1 Python I/O (`kind: python_io`) dan fungsi (`kind: python_call`)

```yaml
lab_kind: python                 # di tingkat berkas aktivitas
variants:
  - variant_id: mod-wNN.lab.act-NN.vA
    reference_solution: |        # V-E; lulus semua test (KA-02.8)
      ...
    negative_examples:           # ≥ 1; masing-masing gagal ≥ 1 test bernilai
      - {name: "...", code: "..."}
    checks:
      - check_id: mod-wNN.lab.act-NN.vA.c01
        kind: python_io          # atau python_call
        test_index: 1
        visibility: visible      # atau hidden
        t_ms: 500
        points: 5
        stdin: ["4", "2.5"]      # python_io
        expected_stdout: "10.0\n"
        # python_call: function: parse_line, args: ["2026-01-05;W09;30"], expected_return: {...}
        case_description: "..." # wajib bila hidden
```

### A.2 SQL (`kind: sql_query`, `kind: sql_state`)

```yaml
lab_kind: sql
variants:
  - variant_id: ...
    schema_sql: |                # CREATE TABLE ...
    fixtures:                    # daftar pernyataan INSERT, satu per entri
      visible: ["INSERT INTO ... VALUES (...)", "..."]
      hidden: ["INSERT INTO ... VALUES (...)", "..."]
    checks:
      - check_id: ...
        kind: sql_query
        points: 10
        reference_query: "SELECT ..."
        order_required: true
        column_names: null       # atau daftar alias bila soal meminta alias (SQ-4)
        round_decimals: null     # n bila hasil real lewat ROUND(…, n) (SQ-6)
        expected_rows: {visible: [[...]], hidden: [[...]]}
        negative_examples: ["SELECT ..."]
      # sql_state: reference_query (DML, boleh beberapa pernyataan) + check_table + expected_rows
```

### A.3 HTML/CSS (`kind: html_rules`, W14; HV-A)

```yaml
lab_kind: html
variants:
  - variant_id: ...
    reference_solution: |        # dokumen HTML dengan <style>
    negative_examples: [{name: "...", code: "..."}]
    checks:
      - check_id: ...
        kind: html_rules
        points: 5
        rules:                   # semua harus terpenuhi
          - {type: doctype}
          - {type: html_lang}
          - {type: element_count, tag: h1, op: "==", value: 1}
          - {type: attribute_nonempty, tag: img, attribute: alt}
          - {type: descendant_count, parent: nav, tag: a, op: ">=", value: 3}
          - {type: css_declaration, selector: ".kartu", property: padding}
          - {type: css_declaration, selector: ".wadah", property: display, value: flex}
```

Pratinjau tidak dinilai (HT-5); penilaian hanya properti struktur dan
deklarasi (HT-2, HT-3).

### A.4 Git GS-A (`kind: git_state`)

```yaml
lab_kind: git
variants:
  - variant_id: ...
    reference_steps:             # urutan acuan yang memenuhi semua pemeriksaan
      - git init
      - {edit: {file: README.txt, content: "..."}}
      - git add README.txt
      - git commit -m "awal"
    negative_steps: [[...]]      # ≥ 1 urutan yang gagal ≥ 1 pemeriksaan
    checks:
      - check_id: ...
        kind: git_state
        points: 10
        rule: {type: commit_count, branch: main, op: ">=", value: 4}
        # jenis lain: branch_exists, branch_own_commits, merged, no_conflict_markers, file_equals
```

Pemeriksaan historis berikut membaca keadaan yang tersimpan di model
GS-A. Aturan lama dan subset perintah GT-2 tetap berlaku.

| `rule.type` | Field | Kondisi lulus |
|---|---|---|
| `historical_file_equals` | `branch`, `first_parent_index`, `file`, `content` | Urutkan jalur induk pertama dari commit akar ke ujung branch. Commit pada indeks berbasis satu harus ada dan berisi berkas dengan teks yang diminta. CRLF dinormalkan menjadi LF seperti pada `file_equals`. |
| `branch_origin` | `branch`, `source`, opsional `first_parent_index` | Saat `branch` dibuat, `source` adalah branch aktif dan commit basisnya tercatat. Jika indeks diberikan, basis itu harus sama dengan commit pada indeks tersebut di jalur induk pertama `source`. Nama dan commit basis diperiksa terpisah. |
| `conflict_resolved` | `branch` (penerima), `source`, `file` | Ujung penerima memiliki dua induk. Induk kedua adalah ujung sumber. Kedua induk memiliki keadaan berbeda untuk berkas yang sama dan keduanya berbeda dari basis gabung yang dipilih GS-A. Berkas hasil harus ada pada snapshot ujung penerima dan bebas penanda konflik. Isi kesepakatan dapat diperiksa terpisah dengan `file_equals`. |

Indeks kosong atau di luar jalur dan riwayat yang hanya fast-forward gagal
ketika bukti historis atau struktural yang diminta tidak ada. Uji negatif
harus membedakan keadaan salah walau snapshot ujung tampak benar. Periksa
graf dan isi commit, tanpa mengunci pesan commit atau langkah yang setara.

### A.5 Rubrik proyek W9–W15 dan capstone W16 (INT02-F04)

| ID | Aturan (validator: FAIL bila dilanggar, PARTIAL bila bukti belum ada) |
|---|---|
| RB-1 | W9–W15: `project_kind` wajib sama dengan jenis modul (W9–W12 `python`, W13 `sql`, W14 `html`, W15 `git`; brief D-33 A.3). Belum ditetapkan = PARTIAL; tidak sesuai = FAIL |
| RB-2 | Setiap kriteria MR-A (K1 60, K2 20, K3 10, K4 10) wajib ada dan punya butir bernilai; ID unik; `points` bilangan bulat ≥ 1; Σ butir = anggaran (MR-8, A.2a). Kriteria tanpa butir = FAIL |
| RB-3 | K1 wajib memuat minimal satu pemeriksaan berjenis (`kind`) sesuai `project_kind`; butir non-kode K2/K3 wajib `rule`; K4 wajib kunci di antara opsi |
| RB-4 | Setiap pemeriksaan berjenis wajib terdefinisi lengkap: `python_io` (`stdin` daftar, `expected_stdout` tidak kosong), `python_call` (`function`, `args` daftar, `expected_return` bukan `null`), `sql_*` (`expected_rows` visible + hidden; `sql_state` + `check_table`), `html_rules` (`rules` tidak kosong), `git_state` (`rule`) |
| RB-5 | Capstone: `criteria` tepat CR-1–CR-6 dengan poin D-33; setiap butir di unit `python`/`sql`/`git` dan di `criteria` wajib `criterion`; Σ poin per kriteria = D-33 (kriteria tanpa butir = 0 = FAIL). Komposisi persis D-33 B.2: CR-1 = 7 test `buat_laporan` × 5 poin; CR-2 = test fungsi `parse_line` 4, `validasi` 4, `total_per_modul` 4, `buat_laporan` 3; CR-3 = Python 5 kasus × 2 poin + SQL query 1/2/3 = 3/4/3; CR-4 = 5 field README × 2 poin; CR-5 = Git 3 + 3 + 2 + 2; MC-1–MC-4 terisi |
| RB-6 | Unit capstone tanpa test = FAIL; unit yang belum ditulis = PARTIAL |

## Lampiran B — Audit dokumen di luar lingkup Issue #54 (INT02-F05)

Audit baca-saja pada `main` `eb86a06`. Berkas ini **tidak** diubah INT-02
(di luar reservasi #54). Kelas: **A** konflik normatif yang memblokir
aktivasi paralel; **B** ketertinggalan informasional yang tidak memblokir
(sumber berprioritas lebih tinggi sudah menyelesaikannya); **C** tindak lanjut
setelah produksi. Prioritas sumber: CLAUDE.md (owner > blueprint > CLAUDE.md
+ GITHUB_BRIDGE §5 > keputusan owner > spesifikasi > audit/roadmap > dokumen
agen).

| # | Kelas | Path, bagian | Kutipan singkat | Dampak | Usulan perubahan |
|---|---|---|---|---|---|
| B16-01 | B | `docs/PLANNING_ROADMAP.md` §9 (jalur kritis) | "W9–W12 (CB-3, runtime NOT VERIFIED) → W13–W16 (CB-4, capstone)" | Menyiratkan CB-4 setelah CB-3; tidak berlaku karena I54:K-1 (keputusan owner) dan MULTI_AGENT_PROTOCOL §3 menggantikan urutan itu secara eksplisit | Ganti menjadi "W9–W12 (CB-3) ∥ W13–W15 (CB-4a) → INT-03 jangkar → W16 (CB-4b) → CB-R", rujuk I54:K-1 dan MA-P11 |
| B16-02 | B | `docs/PLANNING_ROADMAP.md` §16 (status) | "protokol multi-agent) dalam review; CB-3/CB-4 tetap NOT STARTED" | Status MA-01 basi (PR #29 merged; kesiapan 10/10 diterima, Issue #52) | Tambah butir status INT-01 ACCEPTED, 10/10, INT-02 |
| B16-03 | B | `docs/GITHUB_BRIDGE.md` §1 (baris Codex) | "calon penanggung jawab **CB-4** (W13–W16, belum diotorisasi)" | Tetap benar (CB-4a dan CB-4b sama-sama Codex), tetapi tidak menyebut pembagian CB-4a/CB-4b dan dependensi W16 | Tambah "(CB-4a W13–W15 paralel dengan CB-3; CB-4b W16 setelah INT-03, I54:K-1)" |
| B16-04 | B | `CLAUDE.md` §Multi-agent (MA-01) | "CB-3/CB-4 activation requires all MA-G01–MA-G10 PASS, separate owner authorization, and curriculum quality gates" | Konsisten; belum merujuk kontrak antarmodul, MA-P1–MA-P11, dan reservasi per subtugas | Tambah satu butir: produksi W9–W16 mengikuti `docs/CURRICULUM_INTERMODULE_CONTRACT.md` dan MULTI_AGENT_PROTOCOL §12 (satu PR per modul, `check_w09_w16.py --require NN` = PASS) |
| B16-05 | B | `AGENTS.md` §Urutan baca butir 4 | "task ID, antrean, dependensi, kepemilikan berkas, branch, handoff, konflik, integrasi" | Konsisten; tidak menyebut §12 dan kontrak | Tambah "produksi kurikulum paralel (§12)" dan rujukan kontrak untuk tugas CB |
| B16-06 | B | `docs/CURRICULUM_TEMPLATES_CB0.md` TPL-19 | "CQ-01–CQ-20 dan QC-01–QC-12 (§3b)" | Inkonsistensi internal: §3b sendiri menyatakan "TPL-19 … mencakup CQ-01–CQ-20 **dan** QC-01–QC-13"; review W5–W8 sudah memuat QC-13; validator W9–W16 mewajibkan QC-13 | Ubah menjadi "QC-01–QC-13" |
| B16-07 | B | `docs/CURRICULUM_TEMPLATES_CB0.md` §3b baris QC-13 (kolom bukti) | "Baris matriks cakupan per konsep … ([CURRICULUM_COVERAGE_MATRIX_W01_W08.md]…)" | Hanya menyebut matriks W1–W8; bila diikuti harfiah, agen CB dapat menyunting matriks W1–W8 (berkas bersama). I54:K-5 (keputusan owner, prioritas lebih tinggi), MA-P7, dan §13 kontrak menetapkan matriks W9–W12/W13–W16 | Tambah "W9–W16: matriks batch milik agen (I54:K-5), `docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md` / `…_W13_W16.md`" |
| B16-08 | B | `docs/CURRICULUM_TEMPLATES_CB0.md` TPL-10 | "`t_ms` per test (lab kode) … `hidden_test_feedback` … `case_description`" | Konsisten; belum memuat field wajib Lampiran A (`lab_kind`, `kind`, `reference_solution`, `negative_examples`, `stdin`/`expected_stdout`, `function`/`args`/`expected_return`, SQL/HTML/Git). Lampiran A hanya menambah field (tidak mengubah arti field lama) | Tambah baris "Lab kode/SQL/HTML/Git W9–W16: field Lampiran A kontrak antarmodul" |
| B16-09 | B | `docs/CU6_LAB_SCORING_DECISION_SHEET.md` §5 | "`PASS` \| Output cocok dengan keluaran yang diharapkan" | "Cocok" tidak didefinisikan; KA-02.3 menetapkan normalisasi sesuai I54:K-2 (keputusan owner); tidak ada kode hasil baru | Tambah rujukan "cocok = setelah normalisasi KA-02.3" |
| B16-10 | B | `docs/CURRICULUM_CONTENT_DECISION_SHEETS.md` §E.1 | "metode umum (`upper`, `strip`, `split`, `isdigit`)"; "f-string" | KA-01 membaca daftar W10 sebagai tertutup dan memasukkan penentu format `:.Nf` sebagai bagian f-string; W11/W12 dirinci kontrak (I54:K-3) | Tambah rujukan "rincian W9–W12: KA-01" |
| B16-11 | B | `docs/PROJECT_RUBRIC_DECISION_SHEETS.md` §B.1–B.2 | "`buat_laporan(records)`"; "CR-1 … (7 test × 5 poin)"; heading "(usulan)" | Tipe kembali dan urutan laporan belum tertulis (KA-10 merinci, I54:K-3); komposisi B.2 kini diperiksa persis (RB-5); heading "(usulan)" basi sejak D-33 | Tambah rujukan KA-10 dan RB-5; ubah "(usulan)" menjadi "(D-33)" |
| B16-12 | B | `docs/OWNER_DECISION_CHECKLIST.md` §Ringkasan dan bagian keputusan | Ringkasan hanya D-01–D-11; tidak ada MA-02, kesiapan 10/10, I54:K-1–K-5, R-A; §D-02 "DECISIONS_LOG K-1" | Keputusan lengkap ada di DECISIONS_LOG (sumber setara); "K-1" di §D-02 merujuk ID lama, kini dibedakan dengan kode `I54:` | Tambah bagian keputusan MA-02, kesiapan 10/10, I54:K-1–K-5 + R-A; tulis rujukan lama sebagai "DECISIONS_LOG §Catatan konsistensi K-1" |
| B16-13 | C | `docs/OWNER_DECISION_CHECKLIST.md`, `docs/PLANNING_ROADMAP.md` (UW-26, UW-37, jalur P) | Penerimaan sampai W08-ACC; "UW-26, UW-37 OPEN" | Baris W09-ACC–W16-ACC dan penghitung 64/64 baru ada setelah modul diterima | Dicatat INT-03 (jangkar) dan CB-R (MA-P9) |
| B16-14 | C | `docs/CURRICULUM_TEMPLATES_CB0.md` §5 | "CB0-AC-08 \| Diterima owner \| — \| **Belum**" | Tidak terkait produksi W9–W16; status CB-0 global | Ditinjau saat CB-R |

**Hasil:** 0 temuan kelas A, 12 kelas B, 2 kelas C. Tidak ada konflik normatif
yang memblokir aktivasi paralel karena setiap ketertinggalan B diselesaikan
oleh sumber berprioritas lebih tinggi (keputusan owner I54:K-1–K-5) atau oleh
kontrak/protokol yang lebih baru. Penyelarasan kelas B butuh **perluasan
lingkup** (berkas di atas tidak termasuk Issue #54): diusulkan satu tugas
`INT` terpisah (mis. INT-04, reservasi baru dari owner) sebelum atau
bersamaan dengan CB-3.1/CB-4.1 — lingkupnya tidak beririsan dengan lingkup
CB, sehingga tidak menahan paralelisme.
