"""Membangkitkan lab/act-0N/spec.md W12 dari checks.yaml (hanya test terlihat yang ditampilkan; D-36)."""
import yaml, os, sys
sys.dont_write_bytecode = True
R = os.path.join(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'lab')
def ld(a): return yaml.safe_load(open(f'{R}/{a}/checks.yaml', encoding='utf-8'))

SUBSET = """Program ditulis dalam Python subset W9–W12: semua yang sah di W11, ditambah `while`, `for` (atas list, teks, dan `range`), `range()`, pemberian nilai gabungan `+=` dan `-=`, serta fungsi `def` di tingkat modul dengan parameter posisi dan `return`. Tanpa `import`, `break`, `continue`, `pass`, `try`/`except`, ekspresi `a if c else b`, comprehension, `lambda`, fungsi di dalam fungsi, parameter bawaan atau kata kunci (mis. `print(..., end="")`), tuple, dan builtin lain seperti `sum`, `max`, `min`, `sorted`, `round`, `enumerate`, atau `zip`. Di dalam f-string, pakai tanda kutip yang berbeda dari kutip luar agar sah di Python 3.10–3.11."""

ASCII = """Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa (ASCII): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam domain ini `isdigit()` bernilai `True` hanya untuk teks yang seluruhnya digit `0`–`9`. Itu belum menjamin `int()` berhasil: CPython yang dipakai untuk verifikasi (3.10–3.13) menolak teks digit yang lebih dari 4300 digit (nol di depan ikut dihitung) dengan `ValueError`. Karena itu setiap domain di bawah menyebut **jumlah digit paling banyak**, dan nilai yang tidak dijamin diperiksa isinya dengan `isdigit()` **dan** panjangnya dengan `len()` sebelum `int()` (W11, pelajaran 4)."""

RUNTIME = """**Runtime.** Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Kunci dan seluruh test diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13 (I54:K-4), bukan di runtime Android."""

IO_RULES = """Kontrak masukan dan keluaran (KA-02) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Masukan lewat stdin, satu nilai per baris | Setiap `input()` membaca satu baris, berurutan sesuai tabel masukan |
| `input()` **tanpa** teks petunjuk | Teks petunjuk ikut tercetak dan membuat test gagal |
| Keluaran dibandingkan persis setelah normalisasi | Spasi/tab di **akhir** baris dan baris kosong di **akhir** keluaran diabaikan; spasi di awal/tengah baris, huruf besar/kecil, titik dua, dan tanda baca lain **harus sama** |
| Setiap test menjalankan programmu dari awal | Test tidak saling bergantung |
| Batas waktu per test {t} ms; keluaran ≤ 64 KB | Program yang benar selesai jauh di bawah batas ini; perulangan yang tidak pernah berhenti berakhir `FAIL_TIMEOUT` |

Domain masukan ditulis di setiap varian. Semua test, termasuk yang tersembunyi, memakai masukan **di dalam domain**. Programmu harus benar untuk **seluruh** domain, bukan hanya untuk contoh terlihat. Nilai yang domainnya dijamin bilangan bulat boleh langsung diubah dengan `int()`."""

FN_RULES = """Kontrak test fungsi (KA-03) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Tanda tangan fungsi **tetap** | Nama fungsi dan banyak parameternya harus persis seperti di soal |
| Kode hanya berisi definisi fungsi (dan komentar) | Jangan memanggil `input()` atau `print()` di luar fungsi; pemeriksa yang memanggil fungsimu. Penilaian hanya membandingkan nilai kembali (tanpa pemeriksaan struktur kode atau pengurangan poin karena aturan ini), tetapi `input()` di luar fungsi menghentikan program saat dimuat sehingga setiap test `FAIL_ERROR` |
| Yang dinilai **nilai kembali** (`return`) | `print` di dalam fungsi diabaikan; fungsi tanpa `return` mengembalikan `None` dan gagal |
| Nilai dan **tipenya** dibandingkan | `{'a': 1}` ≠ `{'a': '1'}`; dict dibandingkan beserta **urutan kunci** (urutan sisipan) |
| Setiap test memanggil fungsimu dari awal | Test tidak saling bergantung; batas waktu per test {t} ms |

Semua test, termasuk yang tersembunyi, memakai argumen **di dalam domain**. Fungsimu harus benar untuk **seluruh** domain."""

OUT_NOTE = '(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)'

def show(v):
    return repr(v).replace("'", '"') if isinstance(v, (list, dict, str)) else repr(v)

def test_table(v, fn):
    rows = ['| Test | Jenis | Poin |', '|---|---|---|']; vis = []
    for c in v['checks']:
        rows.append(f'| {c["test_index"]} | {"terlihat" if c["visibility"] == "visible" else "tersembunyi"} | {c["points"]} |')
        if c['visibility'] == 'visible':
            if fn:
                arg = ', '.join(show(a) for a in c['args'])
                vis += ['', f'Test {c["test_index"]} (terlihat). Pemanggilan:', '', '```python', f'{c["function"]}({arg})', '```', '', 'Nilai kembali yang diharapkan:', '', '```python', show(c['expected_return']), '```']
            else:
                assert all(s == s.rstrip() for s in c['stdin'])
                vis += ['', f'Test {c["test_index"]} (terlihat). Masukan (stdin):', '', '```text', *c['stdin'], '```', '', 'Keluaran yang diharapkan:', '', '```text', *c['expected_stdout'].rstrip('\n').split('\n'), '```']
    return '\n'.join(rows + vis)

def spec(a, title, tujuan, prasyarat, variants_text, ingat, yang_diserahkan, remedial, fn=False):
    d = ld(a); vs = d['variants']; t = vs[0]['checks'][0]['t_ms']
    n = len(vs[0]['checks']); pts = vs[0]['checks'][0]['points']
    assert all(c['points'] == pts and c['t_ms'] == t for v in vs for c in v['checks'])
    assert [c['visibility'] for c in vs[0]['checks']] == ['visible'] + ['hidden'] * (n - 1)
    nh = n - 1
    fm = f"""---
activity_id: {d['activity_id']}
component: mod-w12.lab
content_version: "{d['content_version']}"
variants: [{', '.join(v['variant_id'] for v in vs)}]
competencies: [{', '.join(d['competencies'])}]
max_points: {d['max_points']}
estimated_minutes: {d['estimated_minutes']}
lab_kind: python
checks_file: checks.yaml
---
"""
    body = [fm, f'# Lab W12 · Aktivitas {int(a[-2:])} — {title}', '', '## Tujuan', '', tujuan, '', '## Prasyarat', '', prasyarat, '',
            '## Asumsi (model modul)', '', SUBSET, '', (FN_RULES if fn else IO_RULES).replace('{t}', str(t)), '', ASCII, '', RUNTIME, '', ingat, '', '## Soal per varian', '']
    for v, vt in zip(vs, variants_text):
        body += [vt.rstrip(), '', f'**Test varian {v["variant_id"][-1]}** ({n} test × {pts} poin; {"argumen" if fn else "masukan"} dan hasil hanya ditampilkan untuk test terlihat, D-36):', '', test_table(v, fn), '']
    body += ['## Yang diserahkan', '', yang_diserahkan, '',
             '## Penilaian', '', '| Pemeriksaan | Aturan | Poin |', '|---|---|---|',
             f'| Test 1 (terlihat) | {"Nilai kembali dan tipenya sama persis" if fn else "Keluaran sama persis setelah normalisasi"} → `PASS` | {pts} |',
             f'| Test 2–{n} (tersembunyi, {nh} test) | Idem, setiap test dinilai terpisah | {nh} × {pts} = {nh * pts} |',
             f'| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **{d["max_points"]}** |', '',
             'Test tersembunyi memeriksa kasus lain di dalam domain yang sama (misalnya nilai batas, nol putaran, atau data kosong). Masukan dan hasil yang diharapkan untuk test tersembunyi tidak ditampilkan, sebelum maupun sesudah evaluasi.', '',
             '## Kasus gagal', '', '| Kode hasil | Kapan | Poin test itu |', '|---|---|---|',
             f'| `FAIL_OUTPUT` | {"Fungsi selesai, tetapi nilai kembalinya berbeda (termasuk tipe, urutan kunci dict, atau tidak ada `return`)" if fn else "Program selesai, tetapi keluarannya berbeda (termasuk teks petunjuk di `input()`, spasi tersisa, huruf besar/kecil, banyak putaran salah)"} | 0 |',
             '| `FAIL_ERROR` | Program/fungsi berhenti karena error (`SyntaxError`, `NameError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, ...), fungsi tidak ditemukan, atau program kosong | 0 |',
             f'| `FAIL_TIMEOUT` | Melewati {t} ms, misalnya perulangan `while` yang tidak pernah berhenti | 0 |',
             '| `FAIL_OUTPUT_LIMIT` | Keluaran lebih dari 64 KB | 0 |',
             '| `NOT_RUN_LEARNER` | Tidak dijalankan karena anggaran waktu habis oleh kode pelajar (mode TB-A) | 0 |',
             '| `EVALUATION_ERROR` | Gangguan sistem, bukan kesalahan pelajar | Tidak dinilai; evaluasi diulang dari kiriman yang sama tanpa attempt baru dan tanpa skor 0 (D-24 IE-2) |', '',
             'Test lain tetap dinilai walaupun satu test gagal.', '',
             '## Umpan balik (setelah evaluasi)', '',
             f'- **Test terlihat:** kode hasil, {"argumen, nilai kembali yang diharapkan, dan nilai kembali fungsimu" if fn else "masukan, keluaran yang diharapkan, dan keluaran programmu"}.',
             '- **Test tersembunyi:** hanya kode hasil dan deskripsi singkat kasusnya, tanpa masukan atau hasil (D-36 HF-A).', '',
             '## Remedial', '', 'Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). ' + remedial, '']
    open(f'{R}/{a}/spec.md', 'w', encoding='utf-8').write('\n'.join(body))

spec('act-01', 'Perulangan while dengan += dan -=',
 'Menulis program yang mengulang perubahan nilai dengan `while` sampai sebuah kondisi tidak lagi terpenuhi, menghitung banyak putaran, dan mencetak nilai akhirnya. Perhatikan kasus ketika perulangan berhenti **tepat** di batas dan ketika badan perulangan tidak dijalankan sama sekali.',
 'Pelajaran 1 (`while`, kondisi sebelum setiap putaran, `+=` dan `-=`, nol putaran); W11 (perbandingan dan nilai batas).',
 [f"""### Varian A — Target tabungan

Seseorang menabung `setoran` rupiah setiap minggu, mulai dari `saldo` awal, sampai saldonya **mencapai atau melewati** `target`. Hitung berapa minggu yang diperlukan dan saldo akhirnya. Bila saldo awal sudah mencapai target, tidak perlu menabung (0 minggu).

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | saldo awal | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 2 | setoran per minggu | bilangan bulat 1–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 3 | target | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |

Keluaran: tepat dua baris, berurutan:

```text
minggu: <banyak minggu>
saldo akhir: <saldo setelah minggu terakhir>
```

{OUT_NOTE}""",
  f"""### Varian B — Daya baterai

Sebuah perangkat memakai `pakai` satuan daya setiap jam, mulai dari `daya` awal, sampai dayanya **turun ke atau di bawah** `batas`. Hitung berapa jam perangkat menyala dan daya akhirnya. Bila daya awal sudah tidak di atas batas, perangkat tidak menyala (0 jam).

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | daya awal | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 2 | pemakaian per jam | bilangan bulat 1–999999, ditulis 1–6 digit ASCII, dijamin sah |
| 3 | batas | bilangan bulat 0–999999, ditulis 1–6 digit ASCII, dijamin sah |

Keluaran: tepat dua baris, berurutan:

```text
jam: <banyak jam>
daya akhir: <daya setelah jam terakhir; boleh negatif>
```

{OUT_NOTE}"""],
 '**Ingat:** kondisi `while` diperiksa **sebelum** setiap putaran: bila sudah False sejak awal, badan dijalankan 0 kali (ke mana pun arah perubahannya). Bila kondisi True di awal, program ini (tidak berada di dalam fungsi, jadi tidak ada `return`) hanya berhenti bila badan mengubah variabel kondisi sampai kondisi menjadi False; tanpa perubahan ke arah itu perulangan tidak pernah berhenti (`FAIL_TIMEOUT`). Error menghentikan program lebih awal (`FAIL_ERROR`). Uji nilai yang membuat perulangan berhenti **tepat** di batas (pelajaran 1).',
 'Satu program Python (satu berkas) untuk varian yang diberikan.',
 'Materi remedial: R-WHILE (kondisi, nol putaran, berhenti), R-AKUM (`+=`, `-=`).')

spec('act-02', 'Perulangan for atas range dengan akumulasi',
 'Menulis program yang mengulang sebanyak hari yang diminta dengan `for` atas `range`, mencetak satu baris per hari, dan mengakumulasi total dengan `+=` (serta mengurangi stok dengan `-=` di varian B).',
 'Pelajaran 2 (`for`, `range(a, b)` dengan batas akhir tidak ikut, akumulasi), Pelajaran 1 (`+=`, `-=`).',
 [f"""### Varian A — Jadwal latihan bertahap

Latihan dimulai dengan `menit` menit pada hari 1, lalu bertambah `tambah` menit setiap hari berikutnya. Cetak jadwal hari 1 sampai hari `hari`, lalu total menit seluruh latihan.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | banyak hari | bilangan bulat 0–30, ditulis 1–2 digit ASCII, dijamin sah |
| 2 | menit hari pertama | bilangan bulat 1–300, ditulis 1–3 digit ASCII, dijamin sah |
| 3 | tambahan menit per hari | bilangan bulat 0–60, ditulis 1–2 digit ASCII, dijamin sah |

Keluaran: satu baris untuk setiap hari (tidak ada bila banyak hari 0), lalu satu baris total:

```text
hari <nomor hari>: <menit hari itu> menit
total: <jumlah menit semua hari> menit
```

{OUT_NOTE}""",
  f"""### Varian B — Stok harian

Sebuah warung mulai dengan `stok` barang dan memakai `pakai` barang setiap hari. Cetak stok di awal hari 1 sampai hari `hari`, lalu sisa stok dan banyak barang yang terpakai. Stok boleh menjadi negatif (kekurangan).

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | banyak hari | bilangan bulat 0–30, ditulis 1–2 digit ASCII, dijamin sah |
| 2 | stok awal | bilangan bulat 0–999, ditulis 1–3 digit ASCII, dijamin sah |
| 3 | pemakaian per hari | bilangan bulat 0–99, ditulis 1–2 digit ASCII, dijamin sah |

Keluaran: satu baris untuk setiap hari (tidak ada bila banyak hari 0), lalu satu baris ringkasan:

```text
hari <nomor hari>: stok <stok di awal hari itu>
sisa: <stok setelah hari terakhir>, terpakai: <jumlah pemakaian>
```

{OUT_NOTE}"""],
 '**Ingat:** `range(1, hari + 1)` menghasilkan 1 sampai `hari`; batas akhir tidak ikut. Nilai awal akumulator ditulis **sebelum** perulangan. Urutan baris di badan perulangan penting: cetak dulu, baru ubah nilainya untuk hari berikutnya (pelajaran 2).',
 'Satu program Python (satu berkas) untuk varian yang diberikan.',
 'Materi remedial: R-FOR (`range`, batas akhir), R-AKUM (nilai awal, urutan pembaruan).')

spec('act-03', 'Fungsi Rekap per Kunci dengan Validasi',
 'Menulis **fungsi** yang menerima list catatan berformat `nama;angka`, melewati catatan yang rusak **tanpa error**, lalu menjumlahkan angka per nama di dict dengan pola `if k in d`, dan **mengembalikan** dict itu. Di W11 pemeriksaan ini ditulis dua kali untuk dua baris; dengan `for` dan fungsi, pemeriksaan yang sama berlaku untuk list sepanjang apa pun.',
 'Pelajaran 2 (`for` atas list), Pelajaran 3 (fungsi, `return`, tanda tangan tetap), Pelajaran 4 (kasus uji); W11 pelajaran 4 (validasi `len`/`isdigit`/batas panjang, `if k in d`).',
 [f"""### Varian A — Rekap menit belajar per modul

Tulis fungsi `rekap_menit(catatan)`. `catatan` adalah list teks; setiap teks berformat `modul;menit`. Catatan **sah** bila tepat dua bagian (dipisah `;`), dan bagian menit (setelah spasi tepi dibuang) terdiri atas **1–3 digit** dengan nilai lebih dari 0. Batas 3 karakter itu termasuk nol di depan: `0045` tidak sah, `045` sah. Kembalikan dict modul → total menit dari catatan sah saja, dengan nama modul tanpa spasi tepi dan urutan kunci menurut kemunculan pertama. Catatan yang tidak sah dilewati.

| Parameter | Isi | Domain |
|---|---|---|
| `catatan` | list teks ASCII | 0–50 teks; setiap teks mungkin tanpa `;` atau dengan lebih dari satu `;`, mungkin menit memuat huruf, tanda minus, bernilai 0, kosong, atau berupa digit yang sangat panjang; boleh ada spasi di sekitar bagian |

Nilai kembali: dict, misalnya `{{"W10": 60, "W11": 30}}`; dict kosong `{{}}` bila tidak ada catatan sah.""",
  f"""### Varian B — Rekap belanja per kategori

Tulis fungsi `rekap_belanja(catatan)`. `catatan` adalah list teks; setiap teks berformat `kategori;harga`. Catatan **sah** bila tepat dua bagian (dipisah `;`), dan bagian harga (setelah spasi tepi dibuang) terdiri atas **1–7 digit** dengan nilai lebih dari 0. Batas 7 karakter itu termasuk nol di depan: `00012000` tidak sah, `0012000` sah. Kembalikan dict kategori → total harga dari catatan sah saja, dengan nama kategori tanpa spasi tepi dan urutan kunci menurut kemunculan pertama. Catatan yang tidak sah dilewati.

| Parameter | Isi | Domain |
|---|---|---|
| `catatan` | list teks ASCII | 0–50 teks; setiap teks mungkin tanpa `;` atau dengan lebih dari satu `;`, mungkin harga memuat huruf, tanda minus, bernilai 0, kosong, atau berupa digit yang sangat panjang; boleh ada spasi di sekitar bagian |

Nilai kembali: dict, misalnya `{{"buah": 15000, "sayur": 8000}}`; dict kosong `{{}}` bila tidak ada catatan sah."""],
 '**Ingat:** urutan pengaman di `and` penting: `len(bagian) == 2` sebelum membaca `bagian[1]`, lalu `isdigit()` dan batas panjang dengan `len()` sebelum `int()`. `d[k] += x` untuk kunci yang belum ada menimbulkan `KeyError`; periksa `k in d` dulu. `return` ditulis **sejajar** `for`, bukan di dalamnya. Uji fungsimu sendiri dengan list kosong dan catatan rusak sebelum menyerahkan (pelajaran 4).',
 'Satu berkas Python yang hanya berisi definisi fungsi varian yang diberikan (boleh dengan komentar). Jangan memanggil `input()` atau `print()` di luar fungsi.',
 'Materi remedial: R-KOLEKSI (fungsi atas list, `if k in d`), R-FUNGSI (`return`), R-DEBUG (kasus uji).', fn=True)
print('spec act-01..03 W12 ditulis')
