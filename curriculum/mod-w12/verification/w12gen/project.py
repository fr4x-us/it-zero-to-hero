"""Mini-project W12 "Rekap Nilai dan Perbaikan Bug" (D-33 A.3: program dengan fungsi dan loop; program rusak yang diperbaiki;
evaluasi K1 = test fungsi dan test regresi bug), MR-A. Semua test K1 berjenis python_call (KA-03)."""
import time
from common import *
from lab import call, decode

PREF = ('# Rekap nilai dan perbaikan bug\n'
        'def nilai_valid(teks):\n    t = teks.strip()\n    return t.isdigit() and len(t) <= 3 and int(t) <= 100\n\n'
        'def rekap_nilai(daftar):\n    hasil = {"valid": 0, "tidak_valid": 0, "total": 0, "tertinggi": 0, "lulus": 0}\n    for teks in daftar:\n'
        '        if nilai_valid(teks):\n            n = int(teks)\n            hasil["valid"] += 1\n            hasil["total"] += n\n'
        '            if n > hasil["tertinggi"]:\n                hasil["tertinggi"] = n\n            if n >= 75:\n                hasil["lulus"] += 1\n'
        '        else:\n            hasil["tidak_valid"] += 1\n    return hasil\n\n'
        'def hitung_remedial(daftar_nilai, batas):\n    jumlah = 0\n    for n in daftar_nilai:\n        if n < batas:\n            jumlah += 1\n    return jumlah\n')
# Versi rusak yang diberikan kepada pelajar (spec): dua bug — elemen pertama dilewati dan batas memakai <=
BUGGY = ('def hitung_remedial(daftar_nilai, batas):\n    jumlah = 0\n    for i in range(1, len(daftar_nilai)):\n        if daftar_nilai[i] <= batas:\n'
         '            jumlah += 1\n    return jumlah\n')
FIX_PART = PREF.split('def hitung_remedial')[0]
# Bentuk setara yang diterima (dinilai lewat nilai kembali, D-33 CR-2): validasi bersarang, while, indeks, tertinggi dari elemen sah pertama
PALT = ('def nilai_valid(teks):\n    t = teks.strip()\n    if len(t) == 0 or len(t) > 3:\n        return False\n    if not t.isdigit():\n        return False\n    return int(t) <= 100\n\n'
        'def rekap_nilai(daftar):\n    valid = 0\n    total = 0\n    tertinggi = 0\n    lulus = 0\n    i = 0\n    while i < len(daftar):\n        if nilai_valid(daftar[i]):\n'
        '            n = int(daftar[i])\n            valid += 1\n            total += n\n            if valid == 1 or n > tertinggi:\n                tertinggi = n\n            if not n < 75:\n                lulus += 1\n        i += 1\n'
        '    return {"valid": valid, "tidak_valid": len(daftar) - valid, "total": total, "tertinggi": tertinggi, "lulus": lulus}\n\n'
        'def hitung_remedial(daftar_nilai, batas):\n    jumlah = 0\n    for i in range(len(daftar_nilai)):\n        if daftar_nilai[i] < batas:\n            jumlah += 1\n    return jumlah\n')
PTESTS = [('nilai_valid', [' 100 '], 'visible', None, 2),
          ('nilai_valid', ['000'], 'hidden', 'nilai 0 (batas bawah) ditulis dengan nol di depan dalam batas panjang', 2),
          ('nilai_valid', ['0085'], 'hidden', 'nilai bernol di depan yang melebihi panjang domain', 2),
          ('nilai_valid', ['101'], 'hidden', 'nilai satu di atas batas atas', 2),
          ('nilai_valid', ['+5'], 'visible', None, 2),
          ('rekap_nilai', [['80', ' 75 ', '74', '8O']], 'visible', None, 6),
          ('rekap_nilai', [[]], 'hidden', 'daftar kosong', 6),
          ('rekap_nilai', [['60', '100', '075', '0', '101', '', '-5', '0085', '+5', '90']], 'hidden', 'lima nilai sah (batas bawah dan atas, nol di depan tepat pada batas lulus, tertinggi tidak di awal maupun di akhir) dan lima teks tidak sah (di atas batas, kosong, bertanda minus dan plus, nol di depan melebihi panjang)', 6),
          ('hitung_remedial', [[40, 95, 78, 70, 99], 100], 'hidden', 'regresi bug: nilai di bawah batas berada di posisi pertama; batas sama dengan batas atas domain dan lima nilai', 5),
          ('hitung_remedial', [[90, 60, 61, 59], 60], 'hidden', 'regresi bug: nilai tepat sama dengan batas tidak termasuk remedial; nilai di bawah batas di posisi terakhir; batas selain 75 dan empat nilai', 5),
          # W12 putaran 3 (N06–N08, L-5; opsi A owner): fixture bernilai tambahan dengan ID stabil c13–c16 (c11/c12 tetap F2/F3)
          ('nilai_valid', ['-5'], 'hidden', 'teks bertanda minus (bilangan negatif)', 2),
          ('nilai_valid', ['085'], 'hidden', 'nilai sah bernol di depan dengan panjang tepat sama dengan batas panjang domain', 2),
          ('hitung_remedial', [[], 75], 'hidden', 'daftar nilai kosong', 4),
          ('hitung_remedial', [[0, 80, 50], 0], 'hidden', 'batas sama dengan batas bawah domain; nilai tepat sama dengan batas di posisi pertama', 4)]
# test_index 1–14 berurutan (KA-02.5); ID: test_index 1–10 → c01–c10, 11–14 → c13–c16
PID = lambda i: f'mod-w12.project.K1.c{i if i <= 10 else i + 2:02d}'
NEGS = [('nilai_valid tanpa pemeriksaan panjang (nol di depan melebihi panjang diterima)', PREF.replace('t.isdigit() and len(t) <= 3 and int(t) <= 100', 't.isdigit() and int(t) <= 100')),
        ('nilai_valid tanpa batas atas 100', PREF.replace(' and int(t) <= 100', '')),
        ('nilai_valid tanpa strip (nilai berspasi ditolak)', PREF.replace('    t = teks.strip()\n', '    t = teks\n')),
        ('rekap_nilai dengan return di dalam perulangan', PREF.replace('            hasil["tidak_valid"] += 1\n    return hasil\n', '            hasil["tidak_valid"] += 1\n        return hasil\n')),
        ('rekap_nilai memakai > 75 untuk lulus', PREF.replace('if n >= 75:', 'if n > 75:')),
        ('rekap_nilai: tertinggi diperbarui untuk setiap nilai (tanpa perbandingan)', PREF.replace('            if n > hasil["tertinggi"]:\n                hasil["tertinggi"] = n\n', '            hasil["tertinggi"] = n\n')),
        ('hitung_remedial versi rusak (dua bug) tidak diperbaiki', FIX_PART + BUGGY),
        ('hitung_remedial: hanya range yang diperbaiki (<= tetap)', PREF.replace('        if n < batas:', '        if n <= batas:')),
        ('hitung_remedial: hanya batas yang diperbaiki (elemen pertama tetap dilewati)', FIX_PART + BUGGY.replace('<= batas', '< batas')),
        ('hitung_remedial mengembalikan jumlah nilai lulus, bukan remedial', PREF.replace('        if n < batas:', '        if n >= batas:')),
        # W12-R01/R02 dan audit mandiri: model miskonsepsi tambahan yang sebelumnya dapat lolos semua test bernilai
        ('nilai_valid menolak semua nilai bernol di depan (085 dianggap tidak sah)', PREF.replace('t.isdigit() and len(t) <= 3', 't.isdigit() and (t[0] != "0" or t == "0") and len(t) <= 3')),
        ('nilai_valid menghitung panjang sebelum strip', PREF.replace('t.isdigit() and len(t) <= 3', 't.isdigit() and len(teks) <= 3')),
        ('hitung_remedial mengabaikan parameter batas (konstanta 75)', PREF.replace('        if n < batas:', '        if n < 75:')),
        ('nilai_valid tanpa isdigit (teks bertanda minus diterima)', PREF.replace('t.isdigit() and len(t) <= 3 and int(t) <= 100', 'len(t) >= 1 and len(t) <= 3 and int(t) <= 100')),
        ('nilai_valid menolak batas 0 dan 100 (0 < nilai < 100)', PREF.replace('int(t) <= 100', '0 < int(t) < 100')),
        ('nilai_valid menerima tanda plus ("+5" sah)', PREF.replace('    t = teks.strip()\n    return', '    t = teks.strip()\n    if len(t) > 1 and t[0] == "+":\n        t = t[1:]\n    return')),
        ('hitung_remedial melewati elemen terakhir', PREF.replace('    for n in daftar_nilai:\n        if n < batas:', '    for i in range(len(daftar_nilai) - 1):\n        n = daftar_nilai[i]\n        if n < batas:')),
        # putaran 3 (N06–N08): model yang lolos semua fixture bernilai di cb40e2a bila fungsi lain divalidasi mandiri
        ('nilai_valid menerima teks bertanda minus ("-5" sah)', PREF.replace('t.isdigit() and len(t) <= 3', '(t.isdigit() or (len(t) > 1 and t[0] == "-" and t[1:].isdigit())) and len(t) <= 3')),
        ('nilai_valid menolak nol di depan pada nilai bukan nol (085 tidak sah, 000 sah)', PREF.replace('t.isdigit() and len(t) <= 3', 't.isdigit() and (t[0] != "0" or int(t) == 0) and len(t) <= 3')),
        ('hitung_remedial mengganti batas 0 dengan 75', PREF.replace('    jumlah = 0\n    for n in daftar_nilai:', '    if batas == 0:\n        batas = 75\n    jumlah = 0\n    for n in daftar_nilai:')),
        ('hitung_remedial tanpa nilai kembali untuk daftar kosong', PREF.replace('    jumlah = 0\n    for n in daftar_nilai:', '    if len(daftar_nilai) == 0:\n        return\n    jumlah = 0\n    for n in daftar_nilai:'))]
F2_CODE = 'data = [12, 7, 9]\ni = 0\ntotal = 0\nwhile i <= len(data):\n    total += data[i]\n    i += 1\nprint(total)\n'
F3_CODE = 'x = 1\nlangkah = 0\nwhile x < 40:\n    x = x * 3\n    langkah += 1\nprint(x, langkah)\n'

def build_project():
    coded = []
    for i, (fn, args, vis, desc, pts) in enumerate(PTESTS, 1):
        st, val = W.run_python_call(PREF, fn, args, 10); check(st == 'OK', f'proyek test {i} berjalan')
        coded.append(dict(id=PID(i), **call(i, vis, fn, args, decode(val), pts, 200, desc)))
    # putaran 3: anggaran test fungsi K1 = 50 (MR-A K1 60 − F2 5 − F3 5); nilai_valid 7 × 2, rekap_nilai 3 × 6, regresi 2 × 5, hitung_remedial tambahan 2 × 4
    PTS = {}
    for c in coded: PTS[c['function']] = PTS.get(c['function'], 0) + c['points']
    check(sum(PTS.values()) == 50 and PTS == {'nilai_valid': 14, 'rekap_nilai': 18, 'hitung_remedial': 18}, f'proyek: poin test fungsi = 50 (14/18/18) {PTS}')
    check(all(type(c['points']) is int and c['points'] >= 1 for c in coded) and len({c['id'] for c in coded}) == 14, 'proyek: 14 test, poin bilangan bulat positif, ID unik')
    check([c['id'][-3:] for c in coded if c['visibility'] == 'visible'] == ['c01', 'c05', 'c06'], 'proyek: tiga contoh terlihat tetap c01, c05, c06')
    # bukan program berkeluaran tetap: setiap fungsi punya ≥ 2 hasil berbeda, dan model "selalu mengembalikan nilai yang sama" DIJALANKAN dan gagal
    for fn in ('nilai_valid', 'rekap_nilai', 'hitung_remedial'):
        outs_ = [c['expected_return'] for c in coded if c['function'] == fn]
        check(len({str(o) for o in outs_}) >= 2, f'proyek: {fn} memiliki ≥ 2 hasil test berbeda')
        for o in outs_:
            const = PREF.replace(f'def {fn}(', f'def {fn}_asli(') + f'\ndef {fn}(*a):\n    return {o!r}\n'
            check(any(W.python_check_result(const, c) != 'PASS' for c in coded if c['function'] == fn), f'proyek: {fn} yang selalu mengembalikan {o!r} gagal ≥ 1 test')
    check(sum(c['t_ms'] for c in coded) == 2800 <= 3000, 'proyek: Σ t_ms = 14 × 200 = 2800 ≤ 3000 (D-24/D-35)')
    check(not W.python_topic_errors(PREF, '12') and not W.python_topic_errors(PALT, '12') and not W.python_topic_errors(BUGGY, '12'), 'proyek: acuan, bentuk setara, dan versi rusak subset W12')
    check(not W.module_level_io_errors(PREF) and not W.input_prompt_errors(PREF), 'proyek: tanpa input/print di tingkat modul (KA-03.1)')
    t0 = time.perf_counter(); [W.python_check_result(PREF, c) for c in coded]; TIMING['ms'] = round((time.perf_counter() - t0) / len(coded) * 1000)
    # hand-written expectations (ditulis tangan lebih dulu, lalu dibandingkan dengan CPython)
    HAND = [True, True, False, False, False, {'valid': 3, 'tidak_valid': 1, 'total': 229, 'tertinggi': 80, 'lulus': 2},
            {'valid': 0, 'tidak_valid': 0, 'total': 0, 'tertinggi': 0, 'lulus': 0}, {'valid': 5, 'tidak_valid': 5, 'total': 325, 'tertinggi': 100, 'lulus': 3}, 5, 1,
            False, True, 0, 0]
    check([c['expected_return'] for c in coded] == HAND, 'proyek: nilai kembali CPython = harapan tulisan tangan (14 test)')
    check(all(type(c['expected_return']) is type(h) for c, h in zip(coded, HAND)), 'proyek: tipe nilai kembali sesuai (bool/dict/int)')
    check(all(W.python_check_result(PALT, c) == 'PASS' for c in coded), 'proyek: bentuk setara (validasi bersarang, while, indeks) lulus semua test')
    for nm, cd in NEGS:
        check(cd != PREF and not W.python_topic_errors(cd, '12'), f'proyek: contoh negatif "{nm}" berbeda dan subset W12')
        fails = {c['id'][-3:]: W.python_check_result(cd, c) for c in coded if W.python_check_result(cd, c) != 'PASS'}
        check(fails, f'proyek: contoh negatif "{nm}" gagal ≥ 1 test {fails}'); NEGF[nm] = fails
    # regresi bug: versi rusak gagal kedua test regresi; perbaikan sebagian gagal tepat satu
    check(NEGF['hitung_remedial versi rusak (dua bug) tidak diperbaiki'] == {'c09': 'FAIL_OUTPUT', 'c10': 'FAIL_OUTPUT'}, 'proyek: versi rusak gagal c09 dan c10 (test regresi)')
    check(NEGF['hitung_remedial: hanya range yang diperbaiki (<= tetap)'] == {'c10': 'FAIL_OUTPUT', 'c16': 'FAIL_OUTPUT'}, 'proyek: perbaikan sebagian (<=) gagal c10 (regresi) dan c16 (nilai tepat di batas 0); tidak gagal c09')
    check(NEGF['hitung_remedial: hanya batas yang diperbaiki (elemen pertama tetap dilewati)'] == {'c09': 'FAIL_OUTPUT'}, 'proyek: perbaikan sebagian (range) gagal tepat c09')
    check(NEGF['nilai_valid tanpa pemeriksaan panjang (nol di depan melebihi panjang diterima)'] == {'c03': 'FAIL_OUTPUT', 'c08': 'FAIL_OUTPUT'}, 'proyek: tanpa batas panjang → c03, c08 FAIL_OUTPUT')
    check(NEGF['rekap_nilai memakai > 75 untuk lulus'] == {'c06': 'FAIL_OUTPUT', 'c08': 'FAIL_OUTPUT'}, 'proyek: > 75 → c06, c08 (nilai tepat 75)')
    check(NEGF['nilai_valid menolak semua nilai bernol di depan (085 dianggap tidak sah)'] == {'c02': 'FAIL_OUTPUT', 'c08': 'FAIL_OUTPUT', 'c14': 'FAIL_OUTPUT'}, 'proyek (R01/N07): menolak semua nol di depan → c02, c14 (nilai_valid) dan c08 (rekap_nilai) FAIL_OUTPUT')
    check(NEGF['nilai_valid menghitung panjang sebelum strip'] == {'c01': 'FAIL_OUTPUT', 'c06': 'FAIL_OUTPUT'}, 'proyek: panjang sebelum strip → c01, c06 FAIL_OUTPUT')
    check(set(NEGF['nilai_valid tanpa isdigit (teks bertanda minus diterima)']) == {'c05', 'c06', 'c08', 'c13'} and NEGF['nilai_valid tanpa isdigit (teks bertanda minus diterima)']['c13'] == 'FAIL_OUTPUT', 'proyek (audit/N06): nilai_valid tanpa isdigit → c05, c13 (nilai_valid langsung), c06, c08')
    check(NEGF['nilai_valid menerima teks bertanda minus ("-5" sah)'] == {'c08': 'FAIL_OUTPUT', 'c13': 'FAIL_OUTPUT'}, 'proyek (N06): minus diterima → c13 (nilai_valid langsung) dan c08')
    check(NEGF['nilai_valid menolak nol di depan pada nilai bukan nol (085 tidak sah, 000 sah)'] == {'c08': 'FAIL_OUTPUT', 'c14': 'FAIL_OUTPUT'}, 'proyek (N07): nol depan nonnol ditolak → c14 (nilai_valid langsung) dan c08')
    check(NEGF['hitung_remedial mengganti batas 0 dengan 75'] == {'c16': 'FAIL_OUTPUT'}, 'proyek (N08): batas 0 diganti 75 → tepat c16')
    check(NEGF['hitung_remedial tanpa nilai kembali untuk daftar kosong'] == {'c15': 'FAIL_OUTPUT'}, 'proyek (N08): daftar kosong tanpa nilai kembali → tepat c15')
    check(NEGF['nilai_valid tanpa batas atas 100'] == {'c04': 'FAIL_OUTPUT', 'c08': 'FAIL_OUTPUT'} and NEGF['nilai_valid tanpa strip (nilai berspasi ditolak)'] == {'c01': 'FAIL_OUTPUT', 'c06': 'FAIL_OUTPUT'}, 'proyek: tanpa batas atas → c04, c08; tanpa strip → c01, c06')
    check(NEGF['nilai_valid menolak batas 0 dan 100 (0 < nilai < 100)'] == {'c01': 'FAIL_OUTPUT', 'c02': 'FAIL_OUTPUT', 'c08': 'FAIL_OUTPUT'}, 'proyek (N02): 0 < nilai < 100 → c01, c02 (nilai_valid langsung) dan c08')
    check(NEGF['nilai_valid menerima tanda plus ("+5" sah)'] == {'c05': 'FAIL_OUTPUT', 'c08': 'FAIL_OUTPUT'}, 'proyek: tanda plus → c05 (nilai_valid langsung) dan c08')
    check(NEGF['hitung_remedial melewati elemen terakhir'] == {'c09': 'FAIL_OUTPUT', 'c10': 'FAIL_OUTPUT'}, 'proyek (audit): elemen terakhir dilewati → c09, c10 FAIL_OUTPUT')
    check(NEGF['hitung_remedial mengembalikan jumlah nilai lulus, bukan remedial'] == {'c09': 'FAIL_OUTPUT', 'c10': 'FAIL_OUTPUT', 'c16': 'FAIL_OUTPUT'}, 'proyek: menghitung yang lulus → c09, c10, c16')
    # setiap fungsi punya ≥ 1 test bernilai yang memanggilnya langsung untuk setiap sifat domain nilai_valid (audit mandiri)
    nv = {c['args'][0]: c['expected_return'] for c in coded if c['function'] == 'nilai_valid'}
    check(nv == {' 100 ': True, '000': True, '0085': False, '101': False, '+5': False, '-5': False, '085': True}, f'proyek (N02/N06/N07): test nilai_valid langsung = spasi + batas atas inklusif, nol depan sah + batas bawah inklusif, panjang, batas atas, plus, minus, nol depan sah bukan nol {nv}')
    check(NEGF['hitung_remedial mengabaikan parameter batas (konstanta 75)'] == {'c09': 'FAIL_OUTPUT', 'c10': 'FAIL_OUTPUT', 'c16': 'FAIL_OUTPUT'}, 'proyek (R02): konstanta 75 → c09, c10, c16 FAIL_OUTPUT')
    # R02: setiap test regresi tetap mengisolasi satu bug, dan setiap test hitung_remedial memakai batas berbeda atau panjang list berbeda
    hr = [c for c in coded if c['function'] == 'hitung_remedial' and c['case_description'].startswith('regresi bug')]
    check([c['id'][-3:] for c in hr] == ['c09', 'c10'] and all(c['points'] == 5 for c in hr), 'proyek (L-5): dua test regresi tetap terpisah (c09, c10), masing-masing 5 poin')
    check(all(c['args'][1] != 75 for c in hr) and len({c['args'][1] for c in hr}) == 2 and len({len(c['args'][0]) for c in hr}) == 2, 'proyek (R02): dua test regresi dengan batas berbeda dari 75 (100, 60) dan panjang list berbeda (5, 4)')
    ex = {c['id'][-3:]: c['args'] for c in coded if c['function'] == 'hitung_remedial' and c not in hr}
    check(ex == {'c15': [[], 75], 'c16': [[0, 80, 50], 0]}, f'proyek (N08): fixture bernilai daftar kosong dan batas 0 {ex}')
    for nm, cd in NGF:
        st, val = W.run_python_call(PREF, nm, cd[0], 10); check(st == 'OK' and decode(val) == cd[1], f'proyek test tidak dinilai {nm}{tuple(cd[0])} = {cd[1]} (acuan)')
        for bn, bc in (('versi rusak', FIX_PART + BUGGY), ('konstanta 75', PREF.replace('        if n < batas:', '        if n < 75:'))):
            st2, v2 = W.run_python_call(bc, nm, cd[0], 10); NGF_RES.setdefault(bn, []).append(st2 == 'OK' and decode(v2) == cd[1])
    check(not all(NGF_RES['konstanta 75']) and not all(NGF_RES['versi rusak']), f'proyek: test tidak dinilai juga membedakan konstanta 75 dan versi rusak {NGF_RES}')
    st, o, e = out(F2_CODE); tline = e.strip().splitlines()[-1].split(':')[0]; ln = [int(x) for x in re.findall(r'line (\d+)', e)]
    check(tline == 'IndexError' and ln[-1] == 5, f'proyek F2: IndexError di baris 5 ({tline}, {ln})')
    check(out(F3_CODE)[1] == '81 4' and out(F3_CODE.replace('while x < 40:', 'while x * 3 < 40:'))[1] == '27 3', 'proyek F3 = 81 4; model "berhenti sebelum melewati" = 27 3')
    K4 = [('comp-w12-collection-01', 'Mengapa `nilai_valid` menulis `t.isdigit() and len(t) <= 3 and int(t) <= 100` dengan `int(t)` di operand paling kanan?',
           {'a': 'Karena `and` selalu menghitung semua operand dari kiri ke kanan, jadi urutan operand di sini hanya soal gaya penulisan',
            'b': 'Karena `and` berhenti pada operand pertama yang False, sehingga `int(t)` dilewati jika cek digit atau panjang gagal',
            'c': 'Karena `len(t) <= 3` lebih dulu mengubah teks menjadi bilangan tiga digit, lalu `int(t)` hanya merapikannya',
            'd': 'Karena aturan Python mewajibkan `int(t)` ditulis di akhir ekspresi, apa pun operand yang ada sebelumnya'}, 'b',
           'Hubung-singkat `and` dan batas panjang sebelum `int()` (W11, pelajaran 3).'),
          ('comp-w12-func-01', 'Mengapa `return hasil` di `rekap_nilai` ditulis sejajar `for`, bukan di dalam perulangan?',
           {'a': 'Karena `return` yang ditulis di dalam perulangan selalu menyebabkan SyntaxError ketika program mulai dibaca',
            'b': 'Karena `return` hanya boleh ditulis di baris terakhir berkas, sesudah semua perulangan selesai',
            'c': 'Karena hasilnya sama saja; letak `return` di dalam atau di luar perulangan hanya soal kerapian',
            'd': 'Karena `return` langsung menghentikan fungsi, sehingga di dalam perulangan hanya teks pertama yang dihitung'}, 'd',
           '`return` menghentikan fungsi dan mengirim nilai kembali (pelajaran 3).'),
          ('comp-w12-accum-01', 'Mengapa nilai awal `"tertinggi": 0` aman di proyek ini, padahal untuk data yang semuanya negatif nilai awal 0 memberi hasil salah?',
           {'a': 'Karena semua nilai sah berada di 0–100 (tidak ada yang negatif), dan aturan proyek menetapkan 0 bila tidak ada nilai sah',
            'b': 'Karena Python selalu memulai setiap variabel bilangan dari 0, berapa pun nilai yang ditulis sebagai nilai awal',
            'c': 'Karena perulangan `for` otomatis mencari nilai terbesar, sehingga nilai awal yang ditulis tidak pernah dipakai',
            'd': 'Karena nilai 0 tidak pernah muncul di daftar nilai mana pun, sehingga tidak ada nilai sah yang lebih kecil dari nilai awal itu'}, 'a', 'Nilai awal pencarian terbesar harus aman untuk seluruh domain data (pelajaran 2).'),
          ('comp-w12-debug-01', 'Kasus uji mana yang menunjukkan bug "elemen pertama dilewati" pada `hitung_remedial` versi rusak, tanpa ikut terpengaruh bug `<=`?',
           {'a': '`hitung_remedial([80, 60, 70], 75)`', 'b': '`hitung_remedial([], 75)`',
            'c': '`hitung_remedial([50, 90, 80], 75)`', 'd': '`hitung_remedial([90, 75, 74], 75)`'}, 'c',
           'Kasus uji yang baik mengisolasi satu bug: nilai pertama di bawah batas, tanpa nilai tepat di batas (pelajaran 4).'),
          ('comp-w12-debug-01', 'Mengapa perbaikan `hitung_remedial` memakai `n < batas`, bukan `n <= batas`?',
           {'a': 'Karena operator `<=` tidak boleh dipakai di dalam perulangan `for` yang membaca list bilangan',
            'b': 'Karena nilai yang tepat sama dengan `batas` sudah lulus, sedangkan `<=` ikut menghitungnya sebagai remedial',
            'c': 'Karena `<` dihitung lebih cepat daripada `<=`, sehingga perulangan selesai lebih awal untuk list yang sangat panjang',
            'd': 'Karena untuk bilangan bulat `n < batas` selalu sama dengan `n <= batas`, jadi pilihan operator bebas'}, 'b',
           'Uji nilai tepat di batas untuk memastikan operator perbandingan sesuai aturan (pelajaran 4).')]
    # N05: K4.q4 diturunkan dengan menjalankan dua perbaikan sebagian pada setiap opsi (bukan klaim tangan)
    import ast as _ast
    rng_only, le_only = FIX_PART + BUGGY.replace('<= batas', '< batas'), PREF.replace('        if n < batas:', '        if n <= batas:')
    q4 = K4[3]
    for oid, txt in q4[2].items():
        m_ = re.search(r'hitung_remedial\((\[.*?\]), (\d+)\)', txt); args = [_ast.literal_eval(m_.group(1)), int(m_.group(2))]
        r = {nm: decode(W.run_python_call(code, 'hitung_remedial', args, 10)[1]) for nm, code in (('benar', PREF), ('range', rng_only), ('le', le_only))}
        isolates = r['range'] != r['benar'] and r['le'] == r['benar']
        check(isolates == (oid == q4[3]), f'proyek K4.q4 opsi {oid}: menunjukkan bug elemen pertama tanpa bug <= = {isolates} ({r})')
    # W12-N14: kebenaran akademik K4.q1 (kunci b) DIJALANKAN: int() pada nilai_valid acuan diinstrumentasi (int bayangan yang
    # menghitung pemanggilan). Klaim kunci: int(t) dilewati TEPAT bila cek digit atau panjang gagal; bila keduanya lolos,
    # int(t) dijalankan sekali walaupun hasilnya False (mis. "101", "999"). Redaksi lama ("tidak dijalankan untuk teks yang
    # tidak sah") salah untuk "101"/"999".
    calls = int_calls(PREF, list(N14_WANT) + N14_EXTRA)
    check({t: calls[t] for t in N14_WANT} == N14_WANT, f'proyek (N14) K4.q1: instrumentasi int() {[(t, calls[t]) for t in N14_WANT]} = {list(N14_WANT.items())}')
    check(all(calls[t][0] == (1 if (t.strip().isdigit() and len(t.strip()) <= 3) else 0) for t in calls), f'proyek (N14) K4.q1: int() dipanggil ⇔ cek digit DAN panjang lolos, untuk {len(calls)} teks {calls}')
    check(any(calls[t] == (1, False) for t in calls), 'proyek (N14) K4.q1: ada teks tidak sah yang tetap menjalankan int() (redaksi lama terbukti salah)')
    q1b = K4[0][2]['b']; check('dilewati jika cek digit atau panjang gagal' in q1b and 'tidak sah' not in q1b and K4[0][3] == 'b', f'proyek (N14) K4.q1: redaksi kunci b = klaim yang dijalankan ({q1b})')
    # audit mandiri putaran 4: kunci K4 bukan opsi terpanjang maupun terpendek yang unik (panjang opsi tidak menunjukkan kunci)
    for i, (lo, st_, op, k, fb) in enumerate(K4, 1):
        Ls = sorted(len(t) for t in op.values()); kl = len(op[k])
        check(not (kl == Ls[-1] and Ls.count(kl) == 1) and not (kl == Ls[0] and Ls.count(kl) == 1), f'proyek K4.q{i}: panjang kunci {kl} bukan terpanjang/terpendek unik {Ls}')
    items = [{'id': f'mod-w12.project.K4.q{i}', 'lo': lo, 'stem': st_, 'options': op, 'key': k, 'points': 2, 'feedback': fb} for i, (lo, st_, op, k, fb) in enumerate(K4, 1)]
    rb = {'component': 'mod-w12.project', 'content_version': '6.0',   # TPL-17 mayor: 2.0 fixture dan contoh negatif (W12-R01/R02); 3.0 fixture dan pembagian test nilai_valid/rekap_nilai/hitung_remedial (N02), K4.q4/q5 (N05); 4.0 fixture c13–c16 dan poin per fixture (putaran 3: N06–N08, L-5); 5.0 aturan nilai F2 tanpa int() dan bentuk ketat F3 (putaran 4: N12, N13); 6.0 redaksi kunci K4.q1 (putaran 5: N14)
           'max_points': 100, 'project_kind': 'python',
          'functions': ['nilai_valid', 'rekap_nilai', 'hitung_remedial'],
          'reference_solution': PREF, 'buggy_program_given': BUGGY, 'equivalent_solution_example': PALT, 'negative_examples': [{'name': nm, 'code': cd} for nm, cd in NEGS],
          'nongraded_function_tests': {'status': 'NON-GRADED: 0 poin, bukan bagian checks, tidak dijalankan pemeriksa aplikasi, dan tidak memakai anggaran t_ms. Diuji generator dan verification/xver/xver_graded.py (CPython desktop, bukan runtime Android)',
              'tests': [{'function': nm, 'args': cd[0], 'expected_return': cd[1]} for nm, cd in NGF]},
          'constants': {'key': {'F2': '5', 'F3': '81 4'}, 'F2_code': F2_CODE, 'F3_code': F3_CODE, 'program_tests_t_ms_total': sum(c['t_ms'] for c in coded)},
          'field_rules': {
              'program': 'P1 = isi program Python (berkas `program.py`) yang hanya berisi definisi tiga fungsi bertanda tangan tetap (KA-03.1); dinilai lewat test fungsi (KA-03); kode kosong → setiap test FAIL_ERROR',
              'text_readable': ('F2: nomor baris; dibaca setelah membuang spasi tepi dan awalan "baris " (huruf besar/kecil tidak dibedakan) bila ada, lalu harus seluruhnya digit ASCII '
                                '(`5`, `baris 5`, `Baris 5` dibaca sebagai 5). Nilainya dibandingkan sebagai teks digit setelah nol di depan dibuang (`05` dan `0005` bernilai 5), '
                                'tanpa konversi ke bilangan bulat dan tanpa batas panjang (W12-N12). F3: teks keluaran; dibaca setelah membuang spasi tepi dan satu pasang tanda kutip '
                                'pembuka/penutup yang sama (`"…"` atau `\'…\'`) bila ada'),
              'text_strict': ('K3 (bentuk, bukan nilai): F2 ditulis hanya angka (`5`, tanpa awalan); F3 ditulis tanpa tanda kutip, persis seperti keluaran Python: '
                              'teks setelah spasi tepi dibuang tidak memuat `"` maupun `\'` di mana pun, termasuk kutip tidak berpasangan atau di tengah (W12-N13)'),
              'validity': 'Isian kosong/tidak terbaca → INVALID_ANSWER untuk isian itu saja; pemeriksaan yang depends_on isian itu bernilai 0; isian lain tetap dinilai. Kegagalan aplikasi/konten → EVALUATION_ERROR (D-24 IE-2), bukan skor 0',
              'value_compare': 'F2 dan F3 dibandingkan dengan kunci konstanta (bukan dengan program pelajar); program dinilai test fungsi (kredit independen MR-2)',
              'credit_independence': ('W12-H02: kebenaran NILAI (K1.c11 F2, K1.c12 F3; setelah text_readable) dan BENTUK ketat (K3.c01 F2, K3.c02 F3; text_strict) adalah '
                                      'pemeriksaan terpisah. Bentuk dinilai tanpa melihat benar-salahnya nilai, dan nilai dinilai tanpa melihat bentuk ketat: E10 (F3 benar '
                                      'bertanda kutip) → K1 penuh, K3 −5; E11 (F3 salah tanpa kutip) → K1 −5, K3 penuh; E08/E09 sama untuk F2'),
              'instruction_vs_grading': ('W12-H01: KA-03.1 adalah instruksi pelajar (dan syarat solusi acuan): kode hanya berisi definisi fungsi, tanpa input() atau '
                                         'print() di tingkat modul. Penilaian K1 berbasis perilaku (KA-03.5, D-33 CR-2): test memanggil fungsi dan membandingkan nilai '
                                         'kembali; tidak ada pemeriksaan struktur kode dan tidak ada pengurangan poin karena melanggar instruksi itu (E12). Konsekuensi '
                                         'yang ada hanya perilaku: input() di tingkat modul menghentikan pemuatan program (EOFError) sehingga setiap test FAIL_ERROR. '
                                         'Perilaku pemeriksa aplikasi terhadap keluaran print di tingkat modul belum diverifikasi (O-04); verifikasi penyusun memakai CPython desktop'),
              'dependency_rule': 'MR-2: pemeriksaan bernilai 0 bila isian yang dibutuhkannya kosong atau tidak terbaca; tanpa gerbang nol global. Formulir tanpa isian sama sekali = 0 untuk K1–K3 (MR-6)'},
          'mr_a_mapping': 'K1 kebenaran nilai (empat belas test fungsi = 50 poin, termasuk dua test regresi bug terpisah, + F2 5 + F3 5); K2 isian ada dan terbaca; K3 bentuk ketat F2/F3; K4 penjelasan proyek (K-A, 5 × CE-S1, P = 2). Test fungsi membandingkan nilai kembali dan tipenya (KA-03.2); pemeriksaan struktur kode tidak dipakai (D-33 CR-2)',
          'criteria': {
              'K1': {'name': 'Kebenaran fungsional', 'points': 60, 'checks': coded + [
                  {'id': 'mod-w12.project.K1.c11', 'rule': 'F2 = 5 (setelah text_readable)', 'depends_on': ['F2 terbaca'], 'points': 5},
                  {'id': 'mod-w12.project.K1.c12', 'rule': 'F3 = 81 4 (setelah text_readable)', 'depends_on': ['F3 terbaca'], 'points': 5}]},
              'K2': {'name': 'Kelengkapan deliverable', 'points': 20, 'checks': [
                  {'id': 'mod-w12.project.K2.c01', 'rule': 'P1 tidak kosong (memuat minimal satu baris selain komentar)', 'depends_on': ['P1'], 'points': 6},
                  {'id': 'mod-w12.project.K2.c02', 'rule': 'F2 terbaca menurut text_readable', 'depends_on': ['F2'], 'points': 7},
                  {'id': 'mod-w12.project.K2.c03', 'rule': 'F3 terbaca menurut text_readable', 'depends_on': ['F3'], 'points': 7}]},
              'K3': {'name': 'Struktur dan format', 'points': 10, 'checks': [
                  {'id': 'mod-w12.project.K3.c01', 'rule': 'F2 terbaca DAN text_strict (hanya angka)', 'depends_on': ['F2'], 'points': 5},
                  {'id': 'mod-w12.project.K3.c02', 'rule': 'F3 terbaca DAN text_strict (tanpa tanda kutip di mana pun)', 'depends_on': ['F3'], 'points': 5}]},
              'K4': {'name': 'Penjelasan proyek (komposisi K-A, 5 × CE-S1, P = 2)', 'points': 10,
                     'note': 'Soal tentang tugas proyek ini; terpisah dari komponen Concept explanation W12 (D-33 A.2a). Posisi kunci: b, d, a, c, b', 'items': items}},
          'point_check': 'K1 (nilai_valid 7×2 + rekap_nilai 3×6 + regresi 2×5 + hitung_remedial tambahan 2×4 = 50) + 5 + 5 = 60; K2 6 + 7 + 7 = 20; K3 5 + 5 = 10; K4 5×2 = 10; total 100'}
    rb['solution_analysis'] = {
        'program': ('Solusi acuan menghasilkan empat belas nilai kembali (CPython desktop). Tujuh test nilai_valid langsung: spasi tepi dengan batas atas inklusif (` 100 `), nol di depan sah dengan batas bawah inklusif (`000`), nol di depan '
                    'yang melebihi panjang, satu di atas batas atas, tanda plus, tanda minus (c13), dan nol di depan sah pada nilai bukan nol dengan panjang tepat 3 (`085`, c14). Nilai 75 tidak diuji langsung di nilai_valid; 75/74 diuji lewat rekap_nilai; tiga test rekap_nilai: batas lulus 75/74, daftar kosong, dan satu daftar '
                    'berisi batas 0/100, `075` tepat pada batas lulus, tertinggi di tengah, serta teks kosong, bertanda minus/plus, berhuruf, dan terlalu panjang; test hitung_remedial terdiri atas dua test regresi dengan batas selain 75, masing-masing '
                    'menunjukkan satu bug versi rusak, ditambah daftar kosong (c15) dan batas 0 (c16)'),
        'debugging': ('Versi rusak `buggy_program_given` memuat dua bug: `range(1, len(...))` melewati elemen pertama dan `<=` ikut menghitung nilai tepat di batas. '
                      'Versi rusak gagal c09 dan c10; perbaikan sebagian gagal tepat salah satunya (contoh negatif). Contoh rekan guru [80, 60, 70] (75) lulus pada versi rusak '
                      'dan hanya dicatat sebagai test tidak dinilai, karena lulus contoh itu saja tidak membuktikan perbaikan. Batas test bernilai 100, 60, 75, dan 0, sehingga fungsi yang mengabaikan parameter batas (konstanta 75) gagal c09, c10, dan c16; c15 (daftar kosong) dan c16 (batas 0, nilai tepat di batas) adalah test terpisah dari dua test regresi'),
        'validation': 'nilai_valid memeriksa isdigit() dan len(t) <= 3 sebelum int() (hubung-singkat and; KA-08.4, W11-F05); domain nilai 1–3 digit, 0–100',
        'equivalent_forms': 'Bentuk setara yang lulus semua test: validasi bersarang dengan return lebih awal, perulangan while dengan indeks, tertinggi dari nilai sah pertama, dan perhitungan tidak_valid dari len(daftar) − valid',
        't_ms': '14 test × 200 ms = 2.800 ms (≤ 3.000, batas D-24/D-35); setiap test hanya memanggil satu fungsi dengan masukan ≤ 10 elemen, sehingga anggaran per test disamakan. Waktu jalan di CPython desktop hanya dicetak generator sebagai informasi, bukan asersi dan bukan pengukuran runtime Android (O-04 NOT VERIFIED)',
        'reference_strict': {'F2': '5', 'F3': '81 4'}}
    return rb, coded

TIMING = {}; NEGF = {}; NGF_RES = {}
# W12-N14: harapan instrumentasi int() pada nilai_valid acuan (ditulis tangan): teks → (banyak pemanggilan int, nilai kembali)
N14_WANT = {'8O': (0, False), '0085': (0, False), '101': (1, False), '999': (1, False), '085': (1, True)}
N14_EXTRA = ['', '   ', ' 100 ', '000', '+5', '-5', '1234', '9' * 5000, '75', '1 0']
INSTR = ('_int_asli = int\npanggil = []\ndef int(x):\n    panggil.append(x)\n    return _int_asli(x)\n\n')
def int_calls(code, texts):
    """Jalankan nilai_valid dari `code` dengan int() bayangan (global modul) dan kembalikan {teks: (banyak pemanggilan, nilai)}."""
    nv = code[code.index('def nilai_valid'):code.index('def rekap_nilai')]
    prog = INSTR + nv + f'for t in {texts!r}:\n    panggil.clear()\n    r = nilai_valid(t)\n    print(len(panggil), r)\n'
    st, o, e = out(prog); check(st == 'OK', f'instrumentasi int() berjalan ({e[-120:]})')
    res = {}
    for t, line in zip(texts, o.split('\n')):
        n, v = line.split(); res[t] = (int(n), v == 'True')
    return res
# Test tambahan hitung_remedial yang TIDAK dinilai (R02): contoh rekan guru dan batas domain 0/100; dicatat di rubric dan diuji generator + xver.
# Putaran 3: daftar kosong dan batas 0 kini juga fixture BERNILAI (c15, c16); ([], 75) dihapus dari sini karena sama persis dengan c15
NGF = [('hitung_remedial', ([[80, 60, 70], 75], 2)), ('hitung_remedial', ([[0, 100, 50], 0], 0)), ('hitung_remedial', ([[0, 100, 100], 100], 1)),
       ('hitung_remedial', ([[100, 0], 1], 1))]

def read_f2(s):
    """text_readable F2: teks digit ASCII (bentuk asli dipertahankan) atau None."""
    if s is None: return None
    t = str(s).strip()
    if t.lower().startswith('baris '): t = t[6:].strip()
    return t if t.isdigit() and t.isascii() else None

def f2_value(t):
    """W12-N12: nilai numerik F2 sebagai TEKS digit tanpa nol di depan ('0005' → '5', '000' → '0'), tanpa int(): tidak ada batas
    panjang konversi (CPython ≥ 3.10.7/3.11 menolak int() > 4300 digit dengan ValueError) dan hasilnya deterministik."""
    return t.lstrip('0') or '0'

def read_f3(s):
    if s is None: return None
    t = str(s).strip()
    if len(t) >= 2 and t[0] == t[-1] and t[0] in '"\'': t = t[1:-1].strip()
    return t or None

QUOTES = '"\''
def score_fields(F2, F3):
    """Kredit isian F2/F3 (MR-2, H02): nilai (K1), keterbacaan (K2), dan bentuk ketat (K3) dihitung TERPISAH.
    F2: nilai = f2_value(teks terbaca) == '5' (N12); bentuk ketat = teks asli setelah strip tepat sama dengan teks terbaca (hanya digit).
    F3: nilai = teks terbaca == '81 4'; bentuk ketat (N13) = terbaca DAN teks asli setelah strip tidak memuat tanda kutip ' atau \"
    di mana pun DAN sama dengan teks terbaca. Kutip berpasangan di tepi tetap dibaca untuk nilai (tidak berubah)."""
    f2, f3 = read_f2(F2), read_f3(F3)
    raw2 = None if F2 is None else str(F2).strip(); raw3 = None if F3 is None else str(F3).strip()
    k1 = (5 if f2 is not None and f2_value(f2) == '5' else 0) + (5 if f3 == '81 4' else 0)
    k2 = (7 if f2 is not None else 0) + (7 if f3 is not None else 0)
    k3 = (5 if f2 is not None and raw2 == f2 else 0) + (5 if f3 is not None and raw3 == f3 and not any(q in raw3 for q in QUOTES) else 0)
    return k1, k2, k3

# W12-N12/N13: kasus ekstrem isian; harapan (K1, K2, K3) dari F2/F3 SAJA, ditulis tangan dari aturan, lalu dibandingkan dengan evaluator
FIELD_CASES = [
    ('F2 4300 digit 9 (salah)', '9' * 4300, '81 4', (5, 14, 10)),
    ('F2 4301 digit 9 (salah)', '9' * 4301, '81 4', (5, 14, 10)),
    ('F2 5000 digit salah (1 diikuti nol)', '1' + '0' * 4999, '81 4', (5, 14, 10)),
    ('F2 4300 nol lalu 5 (4301 karakter, nilai benar)', '0' * 4300 + '5', '81 4', (10, 14, 10)),
    ('F2 10000 nol lalu 5 (nilai benar)', '0' * 10000 + '5', '81 4', (10, 14, 10)),
    ('F2 4301 digit dengan spasi tepi dan awalan Baris (nilai benar, bukan bentuk ketat)', '  Baris ' + '0' * 4300 + '5  ', '81 4', (10, 14, 5)),
    ('F2 spasi tepi', ' 5 ', '81 4', (10, 14, 10)),
    ('F2 awalan "baris "', 'baris 5', '81 4', (10, 14, 5)),
    ('F2 awalan "Baris " huruf besar', 'Baris 5', '81 4', (10, 14, 5)),
    ('F2 kosong', '', '81 4', (5, 7, 5)),
    ('F2 hanya spasi', '   ', '81 4', (5, 7, 5)),
    ('F2 tanda plus', '+5', '81 4', (5, 7, 5)),
    ('F2 tanda minus', '-5', '81 4', (5, 7, 5)),
    ('F2 non-digit', 'lima', '81 4', (5, 7, 5)),
    ('F2 desimal', '5.0', '81 4', (5, 7, 5)),
    ('F2 digit non-ASCII', '\u0665', '81 4', (5, 7, 5)),
    ('F2 spasi di tengah', '1 5', '81 4', (5, 7, 5)),
    ('F2 nol', '0', '81 4', (5, 14, 10)),
    ('F2 nol di depan (05)', '05', '81 4', (10, 14, 10)),
    ('F3 tanpa kutip', '5', '81 4', (10, 14, 10)),
    ('F3 kutip ganda berpasangan', '5', '"81 4"', (10, 14, 5)),
    ('F3 kutip tunggal berpasangan', '5', "'81 4'", (10, 14, 5)),
    ('F3 kutip pembuka tanpa penutup', '5', '"81 4', (5, 14, 5)),
    ('F3 kutip penutup tanpa pembuka', '5', "81 4'", (5, 14, 5)),
    ('F3 kutip campuran tidak berpasangan', '5', '"81 4\'', (5, 14, 5)),
    ('F3 kutip di tengah', '5', '81 "4', (5, 14, 5)),
    ('F3 kutip di tengah, nilai salah', '5', "27' 3", (5, 14, 5)),
    ('F3 tanpa kutip, nilai salah (bentuk ketat tetap)', '5', '27 3', (5, 14, 10)),
    ('F3 spasi tepi', '5', '  81 4  ', (10, 14, 10)),
    ('F3 hanya sepasang kutip', '5', '""', (5, 7, 5)),
    ('F3 kosong', '5', '', (5, 7, 5)),
]

def crit_checks(rb): return [c for c in rb['criteria']['K1']['checks'] if c.get('kind') == 'python_call']

def evaluate(rb, sub):
    crit = rb['criteria']; K = {'K1': 0, 'K2': 0, 'K3': 0, 'K4': 0}
    for c in crit['K1']['checks']:
        if c.get('kind') == 'python_call' and W.python_check_result(sub['P1'] or '', c) == 'PASS': K['K1'] += c['points']
    k1, k2, k3 = score_fields(sub['F2'], sub['F3'])
    nonempty = any(l.strip() and not l.strip().startswith('#') for l in (sub['P1'] or '').splitlines())
    K['K1'] += k1; K['K2'] += (6 if nonempty else 0) + k2; K['K3'] += k3
    for q in crit['K4']['items']:
        if sub.get('K4', {}).get(q['id'][-2:]) == q['key']: K['K4'] += q['points']
    return K

def reviewer_examples(rb):
    full = {'q1': 'b', 'q2': 'd', 'q3': 'a', 'q4': 'c', 'q5': 'b'}
    neg = {n['name']: n['code'] for n in rb['negative_examples']}
    base = lambda p, f2='5', f3='81 4', k4=full: {'P1': p, 'F2': f2, 'F3': f3, 'K4': k4}
    EX = [('E01', 'Isian acuan', base(PREF), (60, 20, 10, 10)),
          ('E02', 'Versi rusak hitung_remedial tidak diperbaiki', base(neg['hitung_remedial versi rusak (dua bug) tidak diperbaiki']), (50, 20, 10, 10)),
          ('E03', 'Hanya range yang diperbaiki', base(neg['hitung_remedial: hanya range yang diperbaiki (<= tetap)']), (51, 20, 10, 10)),
          ('E04', 'nilai_valid tanpa pemeriksaan panjang', base(neg['nilai_valid tanpa pemeriksaan panjang (nol di depan melebihi panjang diterima)']), (52, 20, 10, 10)),
          ('E05', 'rekap_nilai dengan return di dalam perulangan', base(neg['rekap_nilai dengan return di dalam perulangan']), (42, 20, 10, 10)),
          ('E06', 'rekap_nilai memakai > 75', base(neg['rekap_nilai memakai > 75 untuk lulus']), (48, 20, 10, 10)),
          ('E07', 'Bentuk setara (bersarang, while, indeks)', base(PALT), (60, 20, 10, 10)),
          ('E08', 'F2 = `baris 5` (nilai benar, bentuk tidak ketat: K1 penuh, K3 −5)', base(PREF, f2='baris 5'), (60, 20, 5, 10)),
          ('E09', 'F2 = `4`, baris while (nilai salah, bentuk ketat: K1 −5, K3 penuh)', base(PREF, f2='4'), (55, 20, 10, 10)),
          ('E10', 'F3 = `"81 4"` bertanda kutip (nilai benar, bentuk tidak ketat: K1 penuh, K3 −5)', base(PREF, f3='"81 4"'), (60, 20, 5, 10)),
          ('E11', 'F3 = `27 3` (nilai salah, bentuk ketat: K1 −5, K3 penuh)', base(PREF, f3='27 3'), (55, 20, 10, 10)),
          ('E12', 'Program dengan print di tingkat modul: melanggar instruksi KA-03.1, tetapi penilaian berbasis perilaku tanpa penalti struktur (test fungsi lulus)', base(PREF + 'print(nilai_valid("80"))\n'), (60, 20, 10, 10)),
          ('E13', 'Program kosong, isian lain benar', base(''), (10, 14, 10, 10)),
          ('E14', 'Semua isian kosong', {'P1': '', 'F2': '', 'F3': '', 'K4': {}}, (0, 0, 0, 0)),
          ('E15', 'K4 dua jawaban salah', base(PREF, k4=dict(full, q1='a', q4='d')), (60, 20, 10, 6)),
          ('E16', 'F2 tidak terbaca (`lima`)', base(PREF, f2='lima'), (55, 13, 5, 10))]
    # H02: independensi K1 (nilai) dan K3 (bentuk), dihitung evaluator: E10/E11 dan E08/E09 saling berkebalikan terhadap E01
    G = {eid: evaluate(rb, sub) for eid, case, sub, want in EX}
    for v_ok_form_bad, v_bad_form_ok in (('E08', 'E09'), ('E10', 'E11')):
        a_, b_, e1 = G[v_ok_form_bad], G[v_bad_form_ok], G['E01']
        check(a_['K1'] == e1['K1'] and a_['K3'] == e1['K3'] - 5 and b_['K1'] == e1['K1'] - 5 and b_['K3'] == e1['K3'],
              f'proyek (H02): {v_ok_form_bad} nilai benar/bentuk salah → hanya K3 −5; {v_bad_form_ok} nilai salah/bentuk benar → hanya K1 −5')
    # H01: input() di tingkat modul → setiap test FAIL_ERROR (konsekuensi perilaku, bukan penalti struktur); print di tingkat modul → lulus (E12)
    inp = PREF + 'x = input()\n'
    check(all(W.python_check_result(inp, c) == 'FAIL_ERROR' for c in crit_checks(rb)), 'proyek (H01): input() di tingkat modul → setiap test FAIL_ERROR (EOFError saat modul dimuat)')
    # N12/N13: kasus ekstrem F2/F3 dihitung evaluator = harapan tangan; tidak ada exception
    for nm, f2_, f3_, want in FIELD_CASES:
        got = score_fields(f2_, f3_); check(got == want, f'proyek (N12/N13) {nm}: (K1, K2, K3) isian = {got}, harapan {want}')
    check(len(FIELD_CASES) == 31, 'proyek (N12/N13): 31 kasus isian ekstrem')
    rows = []
    for eid, case, sub, want in EX:
        K = evaluate(rb, sub); got = (K['K1'], K['K2'], K['K3'], K['K4'])
        check(got == want, f'proyek {eid}: dihitung {got} = harapan tangan {want}')
        rows.append({'id': eid, 'case': case, 'K1': got[0], 'K2': got[1], 'K3': got[2], 'K4': got[3], 'total': sum(got)})
    return rows
