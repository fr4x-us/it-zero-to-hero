"""Membangkitkan lab/act-0N/spec.md W11 dari checks.yaml (hanya test terlihat yang ditampilkan; D-36)."""
import yaml, os, sys
sys.dont_write_bytecode = True
R = os.path.join(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'lab')
def ld(a): return yaml.safe_load(open(f'{R}/{a}/checks.yaml', encoding='utf-8'))

COMMON_ASUMSI = """Program ditulis dalam Python subset W9–W11: semua yang sah di W10, ditambah `if`, `if`–`else`, `if`–`elif`–`else`, `if` bersarang, perbandingan `==` `!=` `<` `<=` `>` `>=` (termasuk perbandingan berantai), `and`, `or`, `not`, dan `not in`. Tanpa `import`, perulangan, fungsi buatan sendiri, ekspresi `a if c else b`, `try`/`except`, atau `round()`. Di dalam f-string, pakai tanda kutip yang berbeda dari kutip luar (mis. `f"{'a' in kata}"`) agar sah di Python 3.10–3.11.

Kontrak masukan dan keluaran (KA-02) yang dipakai pemeriksa otomatis:

| Aturan | Arti untukmu |
|---|---|
| Masukan lewat stdin, satu nilai per baris | Setiap `input()` membaca satu baris, berurutan sesuai tabel masukan |
| `input()` **tanpa** teks petunjuk | Teks petunjuk ikut tercetak dan membuat test gagal |
| Keluaran dibandingkan persis setelah normalisasi | Spasi/tab di **akhir** baris dan baris kosong di **akhir** keluaran diabaikan; spasi di awal/tengah baris, huruf besar/kecil, titik dua, dan tanda baca lain **harus sama** |
| Setiap test menjalankan programmu dari awal | Test tidak saling bergantung |
| Batas waktu per test {t} ms; keluaran ≤ 64 KB | Program W11 yang benar selesai jauh di bawah batas ini |

Domain masukan ditulis di setiap varian. Semua test, termasuk yang tersembunyi, memakai masukan **di dalam domain**. Programmu harus benar untuk **seluruh** domain, bukan hanya untuk contoh terlihat. Nilai yang domainnya dijamin bilangan bulat boleh langsung diubah dengan `int()`; nilai yang domainnya **tidak** dijamin harus diperiksa dulu dengan `if`: isinya dengan `isdigit()` **dan** panjangnya dengan `len()` (validasi otomatis, pelajaran 4).

Semua masukan hanya memuat karakter yang dapat diketik di keyboard biasa (ASCII): huruf Latin, digit `0`–`9`, spasi, dan tanda baca. Dalam domain ini, `isdigit()` bernilai `True` hanya untuk teks yang seluruhnya digit `0`–`9`; di luar ASCII tidak demikian (`"²".isdigit()` bernilai `True`, tetapi `int("²")` menghasilkan `ValueError`; W10, pelajaran 4). Teks digit ASCII pun belum tentu dapat diubah: CPython yang dipakai untuk verifikasi (3.10–3.13) menolak teks digit yang lebih dari 4300 digit (nol di depan ikut dihitung) dengan `ValueError`. Karena itu setiap domain di bawah menyebut **jumlah digit paling banyak**, dan nilai yang tidak dijamin juga diperiksa panjangnya dengan `len()` sebelum `int()` (pelajaran 4).

**Runtime.** Runtime Python aplikasi (O-04, LB-2) belum terverifikasi. Kunci dan seluruh test diverifikasi dengan menjalankan solusi acuan di CPython desktop 3.10–3.13 (I54:K-4), bukan di runtime Android."""

CONTOH = """**Contoh format (0 poin, soal lain):** program yang membaca satu bilangan bulat lalu mencetak `genap` atau `ganjil` dengan format `jenis: ...`.

```python
n = int(input())
if n % 2 == 0:
    print("jenis: genap")
else:
    print("jenis: ganjil")
```

Masukan (stdin):

```text
7
```

Keluaran yang diharapkan:

```text
jenis: ganjil
```

Perhatikan: tidak ada teks petunjuk di `input()`, dan label `jenis:` diikuti tepat satu spasi."""

def test_table(v):
    rows = ['| Test | Jenis | Poin |', '|---|---|---|']
    vis = []
    for c in v['checks']:
        rows.append(f'| {c["test_index"]} | {"terlihat" if c["visibility"] == "visible" else "tersembunyi"} | {c["points"]} |')
        if c['visibility'] == 'visible':
            assert all(s == s.rstrip() for s in c['stdin']), 'stdin terlihat tanpa spasi akhir (git diff --check)'
            vis += ['', f'Test {c["test_index"]} (terlihat). Masukan (stdin):', '', '```text', *c['stdin'], '```', '', 'Keluaran yang diharapkan:', '', '```text', *c['expected_stdout'].rstrip('\n').split('\n'), '```']
    return '\n'.join(rows + vis)

def spec(a, title, tujuan, prasyarat, variants_text, ingat, yang_diserahkan, remedial):
    d = ld(a); vs = d['variants']; t = vs[0]['checks'][0]['t_ms']
    n = len(vs[0]['checks']); pts = vs[0]['checks'][0]['points']
    assert all(c['points'] == pts and c['t_ms'] == t for v in vs for c in v['checks'])
    assert [c['visibility'] for c in vs[0]['checks']] == ['visible'] + ['hidden'] * (n - 1)
    nh = n - 1
    fm = f"""---
activity_id: {d['activity_id']}
component: mod-w11.lab
content_version: "{d['content_version']}"{CVNOTE[a]}
variants: [{', '.join(v['variant_id'] for v in vs)}]
competencies: [{', '.join(d['competencies'])}]
max_points: {d['max_points']}
estimated_minutes: {d['estimated_minutes']}
lab_kind: python
checks_file: checks.yaml
---
"""
    body = [fm, f'# Lab W11 · Aktivitas {int(a[-2:])} — {title}', '', '## Tujuan', '', tujuan, '', '## Prasyarat', '', prasyarat, '',
            '## Asumsi (model modul)', '', COMMON_ASUMSI.replace('{t}', str(t)), '', CONTOH, '', ingat, '', '## Soal per varian', '']
    for v, vt in zip(vs, variants_text):
        body += [vt.rstrip(), '', f'**Test varian {v["variant_id"][-1]}** ({n} test × {pts} poin; masukan dan keluaran hanya ditampilkan untuk test terlihat, D-36):', '', test_table(v), '']
    body += ['## Yang diserahkan', '', yang_diserahkan, '',
             '## Penilaian', '', '| Pemeriksaan | Aturan | Poin |', '|---|---|---|',
             f'| Test 1 (terlihat) | Keluaran sama persis setelah normalisasi → `PASS` | {pts} |',
             f'| Test 2–{n} (tersembunyi, {nh} test) | Idem, setiap test dinilai terpisah | {nh} × {pts} = {nh * pts} |',
             f'| **Maksimum aktivitas** | Kredit per test (LW-B); tidak ada nilai sebagian di dalam satu test | **{d["max_points"]}** |', '',
             'Test tersembunyi memeriksa kasus lain di dalam domain yang sama (misalnya nilai batas). Masukan dan keluaran yang diharapkan untuk test tersembunyi tidak ditampilkan, sebelum maupun sesudah evaluasi.', '',
             '## Kasus gagal', '', '| Kode hasil | Kapan | Poin test itu |', '|---|---|---|',
             '| `FAIL_OUTPUT` | Program selesai, tetapi keluarannya berbeda (termasuk teks petunjuk di `input()`, spasi tersisa, huruf besar/kecil, cabang yang salah) | 0 |',
             '| `FAIL_ERROR` | Program berhenti karena error (`SyntaxError`, `NameError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, ...) atau program kosong | 0 |',
             f'| `FAIL_TIMEOUT` | Melewati {t} ms | 0 |',
             '| `FAIL_OUTPUT_LIMIT` | Keluaran lebih dari 64 KB | 0 |',
             '| `NOT_RUN_LEARNER` | Tidak dijalankan karena anggaran waktu habis oleh kode pelajar (mode TB-A) | 0 |',
             '| `EVALUATION_ERROR` | Gangguan sistem, bukan kesalahan pelajar | Tidak dinilai; evaluasi diulang dari kiriman yang sama tanpa attempt baru dan tanpa skor 0 (D-24 IE-2) |', '',
             'Test lain tetap dinilai walaupun satu test gagal.', '',
             '## Umpan balik (setelah evaluasi)', '',
             '- **Test terlihat:** kode hasil, masukan, keluaran yang diharapkan, dan keluaran programmu.',
             '- **Test tersembunyi:** hanya kode hasil dan deskripsi singkat kasusnya (misalnya "nilai batas"), tanpa masukan atau keluaran (D-36 HF-A).', '',
             '## Remedial', '', 'Varian lain menurut VA-1–VA-6 (pemakaian paling sedikit → bukan varian attempt sebelumnya → indeks terkecil); attempt lab mencakup seluruh komponen (RA-1). ' + remedial, '']
    open(f'{R}/{a}/spec.md', 'w', encoding='utf-8').write('\n'.join(body))

OUT_NOTE = '(`<...>` diganti nilainya; tanda `<` `>` tidak ditulis.)'
CVNOTE = {'act-01': '   # TPL-17 minor: jumlah digit domain dan batas int() pada teks digit panjang (W11-F05)',
          'act-02': '   # TPL-17 minor: jumlah digit domain dan batas int() pada teks digit panjang (W11-F05)',
          'act-03': '   # TPL-17 mayor: aturan baris sah memuat batas panjang bagian angka sebelum int() (W11-F05); 3.0: test terlihat memuat bagian angka bernol di depan yang melebihi panjang domain (W11-F05 batch 2)'}

spec('act-01', 'Tarif dengan if–else dan Perbandingan',
 'Menulis program yang memilih satu dari dua tarif dengan `if`–`else` berdasarkan sebuah ambang, lalu memberi potongan bila kode yang dimasukkan **sama persis** (setelah dinormalisasi) dengan kode yang berlaku.',
 'Pelajaran 1 (perbandingan, `==` pada teks, normalisasi), Pelajaran 3 (`if`–`else`, nilai batas).',
 [f"""### Varian A — Tiket wahana

Wahana permainan menjual tiket anak (usia di bawah 12 tahun) seharga 20000 dan tiket dewasa (usia 12 tahun ke atas) seharga 35000. Pengunjung yang menyebut kode promo `HEMAT` mendapat potongan 5000. Petugas mengetik kode apa adanya: kadang huruf kecil, kadang dengan spasi di tepi.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | usia | bilangan bulat 0–99, ditulis dengan 1–2 digit ASCII, dijamin sah |
| 2 | kode promo | teks ASCII apa pun (boleh kosong, huruf kecil, atau berspasi di tepi); promo berlaku hanya bila kode, setelah spasi tepi dibuang dan diubah ke huruf besar, **sama persis** dengan `HEMAT` |

Keluaran: tepat dua baris, berurutan:

```text
tiket: <anak atau dewasa>
harga: <harga setelah potongan bila promo berlaku>
```

{OUT_NOTE}""",
  f"""### Varian B — Ongkos kirim

Jasa kirim membedakan paket ringan (berat di bawah 5 kg) dengan ongkir 9000 dan paket berat (5 kg ke atas) dengan ongkir 16000. Pelanggan yang menyebut kode `KIRIM` mendapat potongan 4000. Petugas mengetik kode apa adanya: kadang huruf kecil, kadang dengan spasi di tepi.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | berat (kg) | bilangan bulat 1–50, ditulis dengan 1–2 digit ASCII, dijamin sah |
| 2 | kode diskon | teks ASCII apa pun (boleh kosong, huruf kecil, atau berspasi di tepi); diskon berlaku hanya bila kode, setelah spasi tepi dibuang dan diubah ke huruf besar, **sama persis** dengan `KIRIM` |

Keluaran: tepat dua baris, berurutan:

```text
paket: <ringan atau berat>
ongkir: <ongkir setelah potongan bila diskon berlaku>
```

{OUT_NOTE}"""],
 '**Ingat:** "di bawah 12" berarti `< 12`, jadi usia 12 sudah dewasa; uji nilai batas dan nilai tepat di bawahnya (pelajaran 3). `==` membandingkan teks persis, sedangkan `in` memeriksa potongan teks: `"HEMAT" in "HEMAT10"` bernilai `True`, padahal kodenya berbeda (pelajaran 1).',
 'Satu program Python (satu berkas) untuk varian yang diberikan.',
 'Materi remedial: R-COMPARE (perbandingan dan normalisasi teks), R-IF (`if`–`else`, batas).')

spec('act-02', 'Kategori dengan if–elif–else, and, dan not',
 'Menulis program yang menentukan satu kategori dari empat dengan rantai `if`–`elif`–`else` yang urutannya benar, lalu menentukan sebuah peringatan dengan kondisi gabungan `and` dan `not`.',
 'Pelajaran 2 (`and`, `not`, prioritas), Pelajaran 3 (`if`–`elif`–`else`, urutan kondisi, nilai batas).',
 [f"""### Varian A — Indikator baterai

Aplikasi menampilkan level baterai dan memberi peringatan bila baterai hampir habis **dan** ponsel **tidak** sedang diisi.

| Level | Aturan |
|---|---|
| `penuh` | persen 80 atau lebih |
| `sedang` | persen 40 sampai 79 |
| `rendah` | persen 15 sampai 39 |
| `kritis` | persen di bawah 15 |

Peringatan `ya` bila persen di bawah 20 **dan** tidak sedang mengisi; selain itu `tidak`.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | persen baterai | bilangan bulat 0–100, ditulis dengan 1–3 digit ASCII, dijamin sah |
| 2 | sedang mengisi | `ya` atau `tidak`, huruf kecil, boleh berspasi di tepi |

Keluaran: tepat dua baris, berurutan:

```text
level: <penuh, sedang, rendah, atau kritis>
peringatan: <ya atau tidak>
```

{OUT_NOTE}""",
  f"""### Varian B — Tandon air

Sensor tandon menampilkan status air dan menyarankan isi ulang bila air hampir habis **dan** pompa **tidak** sedang menyala.

| Status | Aturan |
|---|---|
| `penuh` | persen 90 atau lebih |
| `cukup` | persen 50 sampai 89 |
| `rendah` | persen 20 sampai 49 |
| `kosong` | persen di bawah 20 |

Isi ulang `ya` bila persen di bawah 30 **dan** pompa tidak aktif; selain itu `tidak`.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | persen air | bilangan bulat 0–100, ditulis dengan 1–3 digit ASCII, dijamin sah |
| 2 | status pompa | `aktif` atau `mati`, huruf kecil, boleh berspasi di tepi |

Keluaran: tepat dua baris, berurutan:

```text
status: <penuh, cukup, rendah, atau kosong>
isi ulang: <ya atau tidak>
```

{OUT_NOTE}"""],
 '**Ingat:** kondisi `elif` diperiksa dari atas dan hanya cabang pertama yang True yang dijalankan, jadi mulailah dari ambang **terbesar** (pelajaran 3). Hasil perbandingan dapat disimpan di variabel, mis. `mengisi = status == "ya"`, lalu dipakai dengan `not` (pelajaran 1–2). Strip status sebelum dibandingkan.',
 'Satu program Python (satu berkas) untuk varian yang diberikan.',
 'Materi remedial: R-ELIF (urutan kondisi, batas), R-LOGIC (`and`, `not`, prioritas).')

spec('act-03', 'Rekap Dua Baris Data dengan Validasi dan if k in d',
 'Menulis program yang membaca dua baris data berformat `nama;angka`, menolak baris yang rusak **tanpa error** (validasi otomatis sebelum konversi), lalu menjumlahkan angka per nama di dict dengan pola `if k in d`.',
 'Pelajaran 2 (hubung-singkat), Pelajaran 4 (validasi otomatis, pengaman `len`/`isdigit`, batas panjang sebelum `int()`, `if k in d`); W10 (`split`, `strip`, dict).',
 [f"""### Varian A — Rekap menit belajar per modul

Program dimulai dengan `rekap = {{"W09": 60}}` (tulis baris ini di programmu). Setiap baris masukan berformat `modul;menit`. Baris **sah** bila tepat dua bagian (dipisah `;`), dan bagian menit (setelah spasi tepi dibuang) terdiri atas **1–3 digit** dengan nilai lebih dari 0. Batas 3 karakter itu termasuk nol di depan: bagian menit seperti `1000` atau `0045` membuat baris tidak sah, sedangkan `045` sah (bernilai 45). Baris sah menambahkan menitnya ke modul itu: modul yang sudah ada ditambah nilainya, modul baru diberi nilai awal. Baris yang tidak sah dihitung.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | catatan pertama | teks ASCII; mungkin tanpa `;`, mungkin menit memuat huruf, bernilai 0, atau berupa digit yang sangat panjang (ribuan digit); boleh ada spasi di sekitar bagian |
| 2 | catatan kedua | idem |

Keluaran: tepat dua baris, berurutan:

```text
rekap: <isi dict rekap seperti dicetak Python>
baris tidak valid: <banyak baris yang tidak sah, 0–2>
```

{OUT_NOTE} Nama modul di dict ditulis tanpa spasi tepi.""",
  f"""### Varian B — Rekap belanja per kategori

Program dimulai dengan `rekap = {{"buah": 25000}}` (tulis baris ini di programmu). Setiap baris masukan berformat `kategori;harga`. Baris **sah** bila tepat dua bagian (dipisah `;`), dan bagian harga (setelah spasi tepi dibuang) terdiri atas **1–7 digit** dengan nilai lebih dari 0. Batas 7 karakter itu termasuk nol di depan: bagian harga seperti `10000000` atau `00005000` membuat baris tidak sah, sedangkan `0005000` sah (bernilai 5000). Baris sah menambahkan harganya ke kategori itu: kategori yang sudah ada ditambah nilainya, kategori baru diberi nilai awal. Baris yang tidak sah dihitung.

| Baris masukan | Isi | Domain |
|---|---|---|
| 1 | catatan pertama | teks ASCII; mungkin tanpa `;`, mungkin harga memuat huruf, bernilai 0, atau berupa digit yang sangat panjang (ribuan digit); boleh ada spasi di sekitar bagian |
| 2 | catatan kedua | idem |

Keluaran: tepat dua baris, berurutan:

```text
rekap: <isi dict rekap seperti dicetak Python>
baris tidak valid: <banyak baris yang tidak sah, 0–2>
```

{OUT_NOTE} Nama kategori di dict ditulis tanpa spasi tepi."""],
 '**Ingat:** tanpa perulangan, pemeriksaan ditulis dua kali (sekali per baris); W12 akan menyederhanakannya. Urutan pengaman di `and` penting: `len(...) == 2` sebelum membaca bagian kedua, lalu `isdigit()` dan batas panjang dengan `len()` sebelum `int()` (pelajaran 2 dan 4). Tanpa batas panjang, bagian angka berisi ribuan digit membuat `int()` berhenti dengan `ValueError`. `d[k] = d[k] + x` untuk kunci yang belum ada menimbulkan `KeyError`; periksa `k in d` dulu. Programmu tidak boleh berhenti dengan error untuk masukan apa pun di dalam domain.',
 'Satu program Python (satu berkas) untuk varian yang diberikan.',
 'Materi remedial: R-VALIDATE (validasi otomatis, pengaman), R-NESTED (`if k in d`, kondisi bersarang).')
print('spec act-01..03 W11 ditulis')
