"""Bank soal penjelasan konsep W11 (D-23): 6 slot × 2 varian, 20 poin. Setiap varian menilai SEMUA konsep wajib slotnya
(D-39 (1), pelajaran W09-F02/F03); fakta setiap butir dijalankan di CPython desktop (verify_concept)."""
from common import *

CV = ['CE-V1 kosong → 0 poin', 'CE-V2 ID tidak dikenal → 0 poin, INVALID_ANSWER', 'CE-V3 ID ganda → 0 poin, INVALID_ANSWER',
      'CE-V4 bentuk salah → 0 poin, INVALID_ANSWER', 'CE-V5 jawaban sebagian dinilai sesuai format', 'CE-V7 kunci hilang/konten rusak → EVALUATION_ERROR, bukan 0 poin']
CFB = 'Kunci dan umpan balik ditampilkan setelah attempt dinilai'
CONCEPT = {}

# s01 CE-S4 (LO1) — hasil dan alasan perbandingan; batas <=/>= (inti brief D-33 W11: uji batas 74/75)
R01_COMMON = ['`True`: nilai kedua bilangan sama walaupun tipenya berbeda (`int` dan `float`)',
              '`True`: teks dibandingkan karakter demi karakter menurut kode karakter',
              '`TypeError`: urutan bilangan dan teks tidak dapat dibandingkan']
CONCEPT['s01'] = dict(lo=1, fmt='CE-S4', maxp=4, rc=['<= dan >= mencakup nilai yang sama, sedangkan < dan > tidak',
    '== membandingkan nilai, sehingga int dan float yang nilainya sama bernilai True',
    'teks dibandingkan karakter demi karakter menurut kode karakter',
    'membandingkan urutan bilangan dengan teks menghasilkan TypeError'], variants=[
  dict(stem='Cocokkan setiap ekspresi dengan hasil dan alasannya.', left=['`8 >= 8`', '`5 == 5.0`', '`"Zaki" < "ani"`', '`5 < "6"`'],
       right=R01_COMMON + ['`True`: `>=` mencakup nilai yang sama', '`False`: `>=` hanya bernilai True bila sisi kiri lebih besar'],
       mapping={'L1': 'R4', 'L2': 'R1', 'L3': 'R2', 'L4': 'R3'}, model5='8 > 8',
       feedback='R5 adalah pengecoh: `>=` berarti lebih besar **atau sama dengan**, jadi `8 >= 8` bernilai True. `"Z"` berkode 90 dan `"a"` berkode 97.'),
  dict(stem='Cocokkan setiap ekspresi dengan hasil dan alasannya.', left=['`7 <= "7"`', '`"10" < "9"`', '`6 < 6`', '`2.0 == 2`'],
       right=R01_COMMON + ['`False`: `<` tidak mencakup nilai yang sama', '`True`: `<` juga bernilai True bila kedua nilai sama'],
       mapping={'L1': 'R3', 'L2': 'R2', 'L3': 'R4', 'L4': 'R1'}, model5='6 <= 6',
       feedback='R5 adalah pengecoh: `<` berarti kurang dari dan **tidak** mencakup nilai yang sama, jadi `6 < 6` bernilai False. `"1"` berkode 49 dan `"9"` berkode 57.')])

# s02 CE-S3 (LO2) — prioritas: perbandingan → not → and → or (pengelompokan, bukan urutan waktu evaluasi).
# Item ditulis per kelas operator, tanpa kurung bersarang, agar urutan tidak dapat ditebak dari struktur teks (audit W09-F04).
CONCEPT['s02'] = dict(lo=2, fmt='CE-S3', maxp=3, rc=['perbandingan dikelompokkan sebelum operator logika', 'not dikelompokkan sebelum and', 'and dikelompokkan sebelum or'], variants=[
  dict(stem='Python membaca `not x > 5 or y == 2 and z` dengan mengelompokkan operator menurut prioritasnya, dari yang **paling kuat** mengikat (dikelompokkan lebih dulu) sampai yang paling lemah. Urutkan kelompok operator berikut sesuai urutan itu.',
       expr='not x > 5 or y == 2 and z', full='(not (x > 5)) or ((y == 2) and z)', names=('x', 'y', 'z'),
       items=['Perbandingan (`>` dan `==`) beserta kedua operandnya', '`not` beserta operand di kanannya', '`and` beserta operand di kiri dan kanannya',
              '`or` beserta operand di kiri dan kanannya'], display=['C', 'A', 'D', 'B'],
       wrong=['((not x) > 5) or ((y == 2) and z)', '(not (x > 5) or (y == 2)) and z', 'not ((x > 5) or ((y == 2) and z))'],
       feedback='Prioritas (paling kuat ke paling lemah): perbandingan → `not` → `and` → `or`. Hasilnya `(not (x > 5)) or ((y == 2) and z)`. Prioritas menentukan pengelompokan; Python tetap menghitung dari kiri dan dapat melewati operand kanan (hubung-singkat).'),
  dict(stem='Python membaca `a == 1 or not b < 3 and c` dengan mengelompokkan operator menurut prioritasnya. Urutkan kelompok operator berikut dari yang **paling lemah** mengikat (dikelompokkan terakhir) sampai yang paling kuat.',
       expr='a == 1 or not b < 3 and c', full='(a == 1) or ((not (b < 3)) and c)', names=('a', 'b', 'c'),
       items=['`or` beserta operand di kiri dan kanannya', '`and` beserta operand di kiri dan kanannya', '`not` beserta operand di kanannya',
              'Perbandingan (`==` dan `<`) beserta kedua operandnya'], display=['D', 'B', 'A', 'C'],
       wrong=['(a == 1) or (not ((b < 3) and c))', '((a == 1) or (not (b < 3))) and c', '(a == 1) or ((not b) < 3 and c)'],
       feedback='Prioritas (paling lemah ke paling kuat): `or` → `and` → `not` → perbandingan. Hasilnya `(a == 1) or ((not (b < 3)) and c)`. Prioritas menentukan pengelompokan; Python tetap menghitung dari kiri dan dapat melewati operand kanan (hubung-singkat).')])

# s03 CE-S5 (LO3) — blok if
P03A = 'nilai = int(input())\nif nilai >= 75:\n    print("tuntas")\n    print("lanjut ke bab berikut")\nprint("nilai dicatat")\n'
P03B = 'saldo = int(input())\nif saldo < 10000:\n    print("saldo rendah")\n    print("isi ulang disarankan")\nprint("transaksi selesai")\n'
CONCEPT['s03'] = dict(lo=3, fmt='CE-S5', maxp=4, rc=['blok if dijalankan hanya bila kondisinya True', 'baris yang menjorok sama di bawah if membentuk satu blok'], variants=[
  dict(prog=P03A, stdin=['70'], stem='Seorang siswa menjelaskan apa yang terjadi saat program berikut dijalankan dengan masukan `70`. Temukan baris penjelasan yang salah, lalu pilih koreksinya.',
       lines=['`nilai >= 75` bernilai `False` untuk masukan 70', 'Karena kondisinya `False`, blok if tidak dijalankan',
              '`print("lanjut ke bab berikut")` tetap dijalankan karena ditulis di baris terpisah dari `print("tuntas")`',
              '`print("nilai dicatat")` dijalankan karena tidak menjorok (di luar blok if)', 'Keluaran program hanya `nilai dicatat`'],
       error_line='3', wrong_out='lanjut ke bab berikut',
       corr=('Baris itu menjorok sama dengan `print("tuntas")`, jadi termasuk blok if dan ikut dilewati', [
           ('Baris itu tetap dijalankan karena setiap `print` selalu dijalankan', '`print` di dalam blok if hanya dijalankan bila kondisinya True'),
           ('Baris itu menyebabkan IndentationError karena blok if hanya boleh berisi satu baris', 'Blok boleh berisi banyak baris selama indentasinya sama'),
           ('Baris itu dijalankan karena 70 lebih dari 0', 'Yang menentukan adalah kondisi `nilai >= 75`, bukan apakah nilai positif')], 'b'),
       feedback='Semua baris yang menjorok sama di bawah `if` membentuk satu blok. Blok itu dijalankan seluruhnya bila kondisinya True dan dilewati seluruhnya bila False.'),
  dict(prog=P03B, stdin=['15000'], stem='Seorang siswa menjelaskan apa yang terjadi saat program berikut dijalankan dengan masukan `15000`. Temukan baris penjelasan yang salah, lalu pilih koreksinya.',
       lines=['`saldo < 10000` bernilai `False` untuk masukan 15000', 'Karena kondisinya `False`, blok if tidak dijalankan',
              '`print("isi ulang disarankan")` tetap dijalankan karena ditulis di baris terpisah dari `print("saldo rendah")`',
              '`print("transaksi selesai")` dijalankan karena tidak menjorok (di luar blok if)', 'Keluaran program hanya `transaksi selesai`'],
       error_line='3', wrong_out='isi ulang disarankan',
       corr=('Baris itu menjorok sama dengan `print("saldo rendah")`, jadi termasuk blok if dan ikut dilewati', [
           ('Baris itu tetap dijalankan karena setiap `print` selalu dijalankan', '`print` di dalam blok if hanya dijalankan bila kondisinya True'),
           ('Baris itu menyebabkan IndentationError karena blok if hanya boleh berisi satu baris', 'Blok boleh berisi banyak baris selama indentasinya sama'),
           ('Baris itu dijalankan karena 15000 lebih dari 0', 'Yang menentukan adalah kondisi `saldo < 10000`, bukan apakah saldo positif')], 'd'),
       feedback='Semua baris yang menjorok sama di bawah `if` membentuk satu blok. Blok itu dijalankan seluruhnya bila kondisinya True dan dilewati seluruhnya bila False.')])

# s04 CE-S1 (LO4) — if–elif–else
P04A = 'n = int(input())\nif n >= 85:\n    print("A")\nelif n >= 75:\n    print("B")\nelif n >= 60:\n    print("C")\nelse:\n    print("D")\n'
P04B = 's = int(input())\nif s < 20:\n    print("dingin")\nelif s < 30:\n    print("sejuk")\nelif s < 40:\n    print("hangat")\nelse:\n    print("panas")\n'
CONCEPT['s04'] = dict(lo=4, fmt='CE-S1', maxp=3, rc=['kondisi if–elif diperiksa berurutan dari atas', 'hanya cabang pertama yang kondisinya True yang dijalankan',
    'else dijalankan hanya bila semua kondisi sebelumnya False'], variants=[
  dict(prog=P04A, stdin=['80'], out='B', stem='Program berikut mencetak `B` untuk masukan `80`. Pilih penjelasan yang paling tepat.',
       mc=('Kondisi diperiksa dari atas: `80 >= 85` False, lalu `80 >= 75` True, sehingga `B` dicetak dan kondisi sesudahnya tidak diperiksa lagi; `else` hanya dijalankan bila semua kondisi False', [
           ('Python memilih kondisi yang paling dekat dengan nilai masukan, di mana pun letaknya', 'Python tidak mencari yang paling cocok; kondisi diperiksa berurutan dari atas'),
           ('Semua cabang yang kondisinya True dijalankan (`B` dan `C`), tetapi hanya keluaran terakhir yang tampil', 'Hanya cabang pertama yang True yang dijalankan; `C` tidak pernah dicetak'),
           ('`else` selalu dijalankan setelah cabang yang cocok, tetapi tidak mencetak karena nilainya bukan di bawah 60', '`else` hanya dijalankan bila semua kondisi False')], 'c'),
       feedback='if–elif–else: kondisi diperiksa dari atas; cabang pertama yang True dijalankan dan sisanya dilewati; `else` hanya bila semua kondisi False.'),
  dict(prog=P04B, stdin=['25'], out='sejuk', stem='Program berikut mencetak `sejuk` untuk masukan `25`. Pilih penjelasan yang paling tepat.',
       mc=('Kondisi diperiksa dari atas: `25 < 20` False, lalu `25 < 30` True, sehingga `sejuk` dicetak dan kondisi sesudahnya tidak diperiksa lagi; `else` hanya dijalankan bila semua kondisi False', [
           ('Python memilih kondisi yang paling dekat dengan nilai masukan, di mana pun letaknya', 'Python tidak mencari yang paling cocok; kondisi diperiksa berurutan dari atas'),
           ('Semua cabang yang kondisinya True dijalankan (`sejuk` dan `hangat`), tetapi hanya keluaran terakhir yang tampil', 'Hanya cabang pertama yang True yang dijalankan; `hangat` tidak pernah dicetak'),
           ('`else` selalu dijalankan setelah cabang yang cocok, tetapi tidak mencetak karena nilainya bukan 40 atau lebih', '`else` hanya dijalankan bila semua kondisi False')], 'a'),
       feedback='if–elif–else: kondisi diperiksa dari atas; cabang pertama yang True dijalankan dan sisanya dilewati; `else` hanya bila semua kondisi False.')])

# s05 CE-S2 (LO5) — kondisi bersarang
P05A = ('umur = int(input())\nkartu = input().strip()\nif umur >= 17:\n    if kartu == "ada":\n        print("boleh masuk")\n    else:\n        print("bawa kartu")\n'
        'else:\n    print("belum cukup umur")\n')
P05B = ('sandi = input().strip()\naktif = input().strip()\nif sandi == "rahasia":\n    if aktif == "ya":\n        print("masuk")\n    else:\n        print("akun nonaktif")\n'
        'else:\n    print("sandi salah")\n')
CONCEPT['s05'] = dict(lo=5, fmt='CE-S2', maxp=3, rc=['if di dalam if hanya diperiksa bila kondisi luarnya True', 'if bersarang tanpa else setara dengan satu kondisi and',
    'else berpasangan dengan if yang indentasinya sama'], variants=[
  dict(prog=P05A, stem='Perhatikan program berikut. Pilih **semua** pernyataan yang benar.',
       multi=[('Untuk umur 15, kondisi `kartu == "ada"` tidak diperiksa sama sekali', None, 'luar-dulu'),
              ('`else` yang mencetak `bawa kartu` berpasangan dengan `if kartu == "ada"` karena indentasinya sama', None, 'else'),
              ('Kondisi dalam selalu diperiksa lebih dulu daripada kondisi luar', 'Kondisi luar diperiksa lebih dulu; kondisi dalam hanya bila kondisi luar True', None),
              ('Bila kedua `else` dihapus, program mencetak `boleh masuk` pada keadaan yang sama dengan `if umur >= 17 and kartu == "ada":`', None, 'and'),
              ('`else` terakhir berpasangan dengan `if` terdekat di atasnya, apa pun indentasinya', 'Pasangan `else` ditentukan indentasi: `else` terakhir sejajar dengan `if umur >= 17`', None)],
       facts=dict(skip=('15', 'ada'), inner_else=('20', 'lupa', 'bawa kartu'), outer_else=('15', 'ada', 'belum cukup umur'), conds=('umur >= 17', 'kartu == "ada"', 'boleh masuk'),
                  doms=(['15', '16', '17', '40'], ['ada', 'lupa', ''])),
       feedback='Kondisi dalam hanya diperiksa bila kondisi luar True; `else` berpasangan dengan `if` yang indentasinya sama; if bersarang tanpa else setara dengan `and`.'),
  dict(prog=P05B, stem='Perhatikan program berikut. Pilih **semua** pernyataan yang benar.',
       multi=[('Kondisi dalam selalu diperiksa lebih dulu daripada kondisi luar', 'Kondisi luar diperiksa lebih dulu; kondisi dalam hanya bila kondisi luar True', None),
              ('`else` terakhir berpasangan dengan `if` terdekat di atasnya, apa pun indentasinya', 'Pasangan `else` ditentukan indentasi: `else` terakhir sejajar dengan `if sandi == "rahasia"`', None),
              ('Untuk sandi `abc`, kondisi `aktif == "ya"` tidak diperiksa sama sekali', None, 'luar-dulu'),
              ('`else` yang mencetak `akun nonaktif` berpasangan dengan `if aktif == "ya"` karena indentasinya sama', None, 'else'),
              ('Bila kedua `else` dihapus, program mencetak `masuk` pada keadaan yang sama dengan `if sandi == "rahasia" and aktif == "ya":`', None, 'and')],
       facts=dict(skip=('abc', 'ya'), inner_else=('rahasia', 'tidak', 'akun nonaktif'), outer_else=('abc', 'ya', 'sandi salah'), conds=('sandi == "rahasia"', 'aktif == "ya"', 'masuk'),
                  doms=(['rahasia', 'abc', ''], ['ya', 'tidak', ''])),
       feedback='Kondisi dalam hanya diperiksa bila kondisi luar True; `else` berpasangan dengan `if` yang indentasinya sama; if bersarang tanpa else setara dengan `and`.')])

# s06 CE-S2 (LO6) — validasi sebelum konversi, hubung-singkat, if k in d
# W11-F05 (TPL-17 2.0): panjang bagian angka dibatasi domain sebelum int() (menit ≤ 3 digit, harga ≤ 7 digit)
P06A = ('rekap = {"W09": 30}\nbagian = input().split(";")\nif len(bagian) == 2 and bagian[1].strip().isdigit() and len(bagian[1].strip()) <= 3:\n    modul = bagian[0].strip()\n    menit = int(bagian[1])\n'
        '    if modul in rekap:\n        rekap[modul] = rekap[modul] + menit\n    else:\n        rekap[modul] = menit\nelse:\n    print("baris tidak valid")\nprint(rekap)\n')
P06B = ('rekap = {"buah": 25000}\nbagian = input().split(";")\nif len(bagian) == 2 and bagian[1].strip().isdigit() and len(bagian[1].strip()) <= 7:\n    kategori = bagian[0].strip()\n    harga = int(bagian[1])\n'
        '    if kategori in rekap:\n        rekap[kategori] = rekap[kategori] + harga\n    else:\n        rekap[kategori] = harga\nelse:\n    print("baris tidak valid")\nprint(rekap)\n')
CONCEPT['s06'] = dict(lo=6, fmt='CE-S2', maxp=3, rc=['isdigit() diperiksa dengan if sebelum int() sehingga int() tidak dijalankan untuk teks yang bukan angka (masukan ASCII)',
    'and tidak menghitung operand kanan bila operand kiri False', 'if k in d diperiksa sebelum menambah nilai d[k]; kunci baru diberi nilai awal'], variants=[
  dict(prog=P06A, stem='Program berikut membaca satu baris berformat `modul;menit` (karakter ASCII). Pilih **semua** pernyataan yang benar.',
       multi=[('Untuk masukan `W10;20`, program berhenti dengan KeyError karena `W10` belum ada di `rekap`', 'Kunci yang belum ada masuk cabang `else` dan diberi nilai awal: `{\'W09\': 30, \'W10\': 20}`', None),
              ('Untuk masukan `W10;3a`, `int()` tidak dijalankan karena `isdigit()` bernilai False', None, 'isdigit'),
              ('Untuk masukan `W10` (tanpa `;`), `bagian[1]` tidak dibaca karena `len(bagian) == 2` sudah False', None, 'hubung-singkat'),
              ('Menukar urutan menjadi `bagian[1].strip().isdigit() and len(bagian) == 2` memberi hasil yang sama untuk semua masukan', 'Untuk `W10`, `bagian[1]` dibaca lebih dulu → IndexError', None),
              ('Untuk masukan `W09;15`, `modul in rekap` bernilai True sehingga nilai lama ditambah menjadi `{\'W09\': 45}`', None, 'in-d')],
       facts=dict(isd='W10;3a', short='W10', add_new=('W10;20', "{'W09': 30, 'W10': 20}"), acc=('W09;15', "{'W09': 45}"), swap=('len(bagian) == 2 and bagian[1].strip().isdigit()', 'bagian[1].strip().isdigit() and len(bagian) == 2')),
       feedback='Validasi otomatis: `if` memeriksa format sebelum `int()`; `and` berhenti bila operand kiri False; `if k in d` memilih antara menambah nilai lama dan memberi nilai awal.'),
  dict(prog=P06B, stem='Program berikut membaca satu baris berformat `kategori;harga` (karakter ASCII). Pilih **semua** pernyataan yang benar.',
       multi=[('Untuk masukan `buah;8000`, `kategori in rekap` bernilai True sehingga nilai lama ditambah menjadi `{\'buah\': 33000}`', None, 'in-d'),
              ('Untuk masukan `sayur;5000`, program berhenti dengan KeyError karena `sayur` belum ada di `rekap`', 'Kunci yang belum ada masuk cabang `else` dan diberi nilai awal: `{\'buah\': 25000, \'sayur\': 5000}`', None),
              ('Menukar urutan menjadi `bagian[1].strip().isdigit() and len(bagian) == 2` memberi hasil yang sama untuk semua masukan', 'Untuk `susu`, `bagian[1]` dibaca lebih dulu → IndexError', None),
              ('Untuk masukan `sayur;8rb`, `int()` tidak dijalankan karena `isdigit()` bernilai False', None, 'isdigit'),
              ('Untuk masukan `susu` (tanpa `;`), `bagian[1]` tidak dibaca karena `len(bagian) == 2` sudah False', None, 'hubung-singkat')],
       facts=dict(isd='sayur;8rb', short='susu', add_new=('sayur;5000', "{'buah': 25000, 'sayur': 5000}"), acc=('buah;8000', "{'buah': 33000}"), swap=('len(bagian) == 2 and bagian[1].strip().isdigit()', 'bagian[1].strip().isdigit() and len(bagian) == 2')),
       feedback='Validasi otomatis: `if` memeriksa format sebelum `int()`; `and` berhenti bila operand kiri False; `if k in d` memilih antara menambah nilai lama dan memberi nilai awal.')])

VERSION = {'s06': '2.0'}   # TPL-17 mayor: kode stem s06 berubah (W11-F05); item_id tetap (XI-6)

def build_concept():
    tot = 0
    for sid, c in CONCEPT.items():
        variants = []
        for x, v in zip('AB', c['variants']):
            d = {'item_id': f'item-w11-c-{sid}-{x.lower()}', 'variant_id': f'mod-w11.concept.{sid}.v{x}', 'item_version': VERSION.get(sid, '1.0'), 'stem': v['stem']}
            if 'prog' in v:
                d['code'] = v['prog']
                if v.get('stdin'): d['input_lines'] = v['stdin']
            if c['fmt'] == 'CE-S3':
                d['items'] = [{'id': L, 'text': t} for L, t in zip('ABCD', v['items'])]; d['display_order'] = v['display']; d['accepted_sequences'] = [['A', 'B', 'C', 'D']]
                d['credit_rule'] = 'Skor = jumlah pasangan berurutan (x_i, x_{i+1}) yang juga berurutan di SATU urutan diterima; maksimum atas urutan diterima; pasangan dari urutan berbeda tidak digabung (CE-S3a–S3c)'
            elif c['fmt'] == 'CE-S4':
                d['left'] = [{'id': f'L{i}', 'text': t} for i, t in enumerate(v['left'], 1)]; d['right'] = [{'id': f'R{i}', 'text': t} for i, t in enumerate(v['right'], 1)]
                d['key_mapping'] = v['mapping']; d['credit_rule'] = '1 poin per item kiri yang dipetakan ke pasangan benarnya; satu-ke-satu; opsi kanan dipakai dua kali → INVALID_ANSWER (CE-V3)'
            elif c['fmt'] == 'CE-S5':
                d['lines'] = [{'id': str(i), 'text': t} for i, t in enumerate(v['lines'], 1)]; d['error_line'] = v['error_line']
                corr, ds, key = v['corr']; opts, dr = mc(corr, ds, key); d['correction_options'] = opts; d['correction_key'] = key; d['distractor_rationale'] = dr
                d['credit_rule'] = f'P = {c["maxp"]}: baris salah dan perbaikan benar = {c["maxp"]}; hanya baris salah benar = {c["maxp"] // 2}; selain itu 0 (CE-S5)'
            elif c['fmt'] == 'CE-S1':
                corr, ds, key = v['mc']; opts, dr = mc(corr, ds, key); d['options'] = opts; d['key'] = key; d['distractor_rationale'] = dr
                d['credit_rule'] = f'{c["maxp"]} bila pilihan = kunci; selain itu 0'
            elif c['fmt'] == 'CE-S2':
                d['options'] = [{'id': L, 'text': t} for L, (t, _, _) in zip('abcde', v['multi'])]; d['key'] = [L for L, (t, w, _) in zip('abcde', v['multi']) if w is None]
                d['distractor_rationale'] = {L: w for L, (t, w, _) in zip('abcde', v['multi']) if w}
                d['credit_rule'] = 'max(0, benar_dipilih − salah_dipilih); penuh hanya bila himpunan tepat sama dengan kunci; pengurangan hanya di soal ini, tidak pernah negatif'
                check(len(d['key']) == c['maxp'], f'concept {sid}: CE-S2 maks = jumlah kunci')
            d['feedback'] = v['feedback']; variants.append(d)
        doc = {'slot_id': f'mod-w11.concept.{sid}', 'competency': COMP[c['lo']], 'required_concepts': c['rc'], 'format': c['fmt'], 'max_points': c['maxp'],
               'content_version': VERSION.get(sid, '1.0'), 'validation': CV, 'feedback_stage': CFB, 'variants': variants}
        dump(f'concept/items/{sid}.yaml', doc, '# W11 — bank soal penjelasan konsep (D-23; kunci tidak ditampilkan sebelum dinilai)')
        tot += c['maxp']
    check(tot == 20, 'concept total 20')
    k05 = [load('concept/items/s05.yaml')['variants'][i]['key'] for i in (0, 1)]; k06 = [load('concept/items/s06.yaml')['variants'][i]['key'] for i in (0, 1)]
    check(k05[0] != k05[1] and k06[0] != k06[1], f'concept s05/s06: posisi kunci CE-S2 berbeda antarvarian ({k05}, {k06})')

def verify_concept():
    # s01: setiap ekspresi kiri dijalankan; pasangan kanan menyatakan hasil yang sama
    for v in CONCEPT['s01']['variants']:
        for i, e in enumerate(v['left'], 1):
            e = unq(e); r = v['right'][int(v['mapping'][f'L{i}'][1:]) - 1]
            got = err_of(f'print({e})\n') or ev(e)
            check(r.startswith(f'`{got}`'), f'concept s01: {e} → {got} = pasangan {r[:20]}')
        check(len(set(v['mapping'].values())) == 4 and 'R5' not in v['mapping'].values(), 'concept s01: satu-ke-satu; R5 pengecoh')
        m5 = ev(v['model5']); check(v['right'][4].startswith(f'`{m5}`'), f'concept s01: R5 = model miskonsepsi batas {v["model5"]} → {m5}')
    # s02: pengelompokan penuh setara dengan ekspresi asli untuk semua kombinasi; pengelompokan salah berbeda di sedikitnya satu kombinasi
    import itertools
    for v in CONCEPT['s02']['variants']:
        n1, n2, n3 = v['names']; vals = [0, 2, 7, 1, 5]; bools = [True, False]
        combos = list(itertools.product(vals, vals, bools))
        def val(expr, a, b, c): return ev(expr, pre=f'{n1} = {a}\n{n2} = {b}\n{n3} = {c}\n')
        check(all(val(v['expr'], *t) == val(v['full'], *t) for t in combos), f'concept s02: {v["expr"]} ≡ {v["full"]} ({len(combos)} kombinasi)')
        for w in v['wrong']: check(any(val(v['expr'], *t) != val(w, *t) for t in combos), f'concept s02: pengelompokan salah {w} berbeda di ≥ 1 kombinasi')
    # s03: keluaran program = baris 5; baris 3 salah (keluaran tidak memuat baris itu); baris 1 benar
    for v in CONCEPT['s03']['variants']:
        o = out(v['prog'], v['stdin'])[1]
        check(v['wrong_out'] not in o and v['lines'][4].endswith(f'`{o}`'), f'concept s03: keluaran {o!r}; baris 3 salah, baris 5 benar')
        cond = re.match(r'`(.+?)` bernilai `False`', v['lines'][0]).group(1); var = cond.split()[0]
        check(ev(cond, pre=f'{var} = {v["stdin"][0]}\n') == 'False', f'concept s03: baris 1 benar ({cond} → False)')
    # s04: keluaran program = stem; kunci menyebut kondisi pertama False lalu kedua True
    for v in CONCEPT['s04']['variants']:
        check(out(v['prog'], v['stdin'])[1] == v['out'], f'concept s04: keluaran {v["out"]}')
        third = 'n >= 60' if 'n >= 60' in v['prog'] else 's < 40'
        check(out(v['prog'].replace(third, '1 // 0 > 0'), v['stdin'])[0] == 'OK', f'concept s04: kondisi sesudah cabang True tidak dihitung ({third})')
    # s05: setiap pernyataan dibuktikan
    for v in CONCEPT['s05']['variants']:
        f = v['facts']; p = v['prog']; c1, c2, word = f['conds']
        outer, inner = c1.split()[0], c2.split()[0]
        check(out(p.replace(c2, '1 // 0 > 0'), list(f['skip']))[0] == 'OK', f'concept s05: kondisi dalam tidak dihitung bila kondisi luar False ({f["skip"]})')
        check(out(p, list(f['inner_else'][:2]))[1] == f['inner_else'][2], f'concept s05: else dalam → {f["inner_else"][2]}')
        check(out(p, list(f['outer_else'][:2]))[1] == f['outer_else'][2], f'concept s05: else luar → {f["outer_else"][2]}')
        stripped = p.split('    else:')[0].rstrip() + '\n'
        flat = p[:p.index('\nif ') + 1] + f'if {c1} and {c2}:\n    print("{word}")\n'
        same = all(out(stripped, [a, b])[1] == out(flat, [a, b])[1] for a in f['doms'][0] for b in f['doms'][1])
        check(same, f'concept s05: tanpa else, bersarang ≡ and ({len(f["doms"][0]) * len(f["doms"][1])} kombinasi)')
        tags = sorted(t for _, w, t in v['multi'] if w is None); check(tags == ['and', 'else', 'luar-dulu'], f'concept s05: tiga pernyataan benar, satu per konsep wajib {tags}')
    # s06: setiap pernyataan dibuktikan
    for v in CONCEPT['s06']['variants']:
        f = v['facts']; p = v['prog']
        check(out(p, [f['isd']])[0] == 'OK' and 'baris tidak valid' in out(p, [f['isd']])[1], f'concept s06: {f["isd"]} ditolak tanpa ValueError')
        check(err_of(p.replace('and bagian[1].strip().isdigit()', 'and True'), [f['isd']]) == 'ValueError', f'concept s06: tanpa isdigit, {f["isd"]} → ValueError')
        check(out(p, [f['short']])[0] == 'OK', f'concept s06: {f["short"]} tanpa IndexError (hubung-singkat)')
        check(err_of(p.replace(f['swap'][0], f['swap'][1]), [f['short']]) == 'IndexError', f'concept s06: urutan ditukar → IndexError untuk {f["short"]}')
        check(out(p, [f['add_new'][0]])[1] == f['add_new'][1], f'concept s06: kunci baru → {f["add_new"][1]}')
        check(out(p, [f['acc'][0]])[1] == f['acc'][1], f'concept s06: kunci lama ditambah → {f["acc"][1]}')
        tags = sorted(t for _, w, t in v['multi'] if w is None); check(tags == ['hubung-singkat', 'in-d', 'isdigit'], f'concept s06: tiga pernyataan benar, satu per konsep wajib {tags}')
        # W11-F05: batas panjang; tanpa len → ValueError pada digit panjang
        L = 3 if 'W09' in p else 7; name = f['short']
        for raw, ok in ((f'{name};' + '9' * L, True), (f'{name};' + '9' * (L + 1), False), (f'{name};' + '9' * 5000, False), (f'{name};' + '0' * 5000 + '1', False), (f'{name};', False)):
            st, o, e = out(p, [raw]); check(st == 'OK' and (('baris tidak valid' in o) != ok), f'concept s06 L={L}: {raw[:12]!r}… (panjang {len(raw)}) {"diterima" if ok else "ditolak"} tanpa error')
        nolen = p.replace(f' and len(bagian[1].strip()) <= {L}', '')
        check(nolen != p and err_of(nolen, [f'{name};' + '9' * 5000]) == 'ValueError', f'concept s06 L={L}: tanpa len, 5000 digit → ValueError')
    for sid in ('s03', 's04', 's05', 's06'):
        for v in CONCEPT[sid]['variants']:
            check(not W.python_topic_errors(v['prog'], '11'), f'concept {sid}: program stem subset W11')
