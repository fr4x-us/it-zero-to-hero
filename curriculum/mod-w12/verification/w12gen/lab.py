"""Lab kode W12: 3 aktivitas × 2 varian (30/40/30). act-01 dan act-02 memakai test I/O (KA-02); act-03 memakai test fungsi
(KA-03, python_call). Solusi acuan dan setiap test dijalankan di CPython desktop; setiap contoh negatif wajib gagal ≥ 1 test
(KA-02.8). Semua stdin/argumen ASCII (W10-F01); nilai yang tidak dijamin divalidasi isdigit + panjang sebelum int() (W11-F05)."""
from common import *

def io(i, vis, stdin, exp, pts, t, desc=None):
    d = {'kind': 'python_io', 'test_index': i, 'visibility': vis, 't_ms': t, 'points': pts, 'stdin': stdin, 'expected_stdout': exp}
    if desc: d['case_description'] = desc
    return d

def call(i, vis, fn, args, ret, pts, t, desc=None):
    d = {'kind': 'python_call', 'test_index': i, 'visibility': vis, 't_ms': t, 'points': pts, 'function': fn, 'args': args, 'expected_return': ret}
    if desc: d['case_description'] = desc
    return d

LAB = {}
# ---- act-01: while dengan += / -= (berhenti tepat di batas, 0 putaran, melewati batas)
R1A = ('# target tabungan\nsaldo = int(input())\nsetoran = int(input())\ntarget = int(input())\nminggu = 0\nwhile saldo < target:\n    saldo += setoran\n    minggu += 1\n'
       'print(f"minggu: {minggu}")\nprint(f"saldo akhir: {saldo}")\n')
R1B = ('# daya baterai\ndaya = int(input())\npakai = int(input())\nbatas = int(input())\njam = 0\nwhile daya > batas:\n    daya -= pakai\n    jam += 1\n'
       'print(f"jam: {jam}")\nprint(f"daya akhir: {daya}")\n')
LAB['act-01'] = dict(name='Perulangan while dengan += dan -=', comp=[COMP[1], COMP[3]], maxp=30, minutes=50, variants=[
  dict(ref=R1A, negs=[('kondisi memakai <= (satu minggu lebih saat saldo tepat sama dengan target)', R1A.replace('while saldo < target:', 'while saldo <= target:')),
                      ('badan dijalankan sekali sebelum kondisi diperiksa', R1A.replace('minggu = 0\nwhile', 'saldo += setoran\nminggu = 1\nwhile')),
                      ('penghitung minggu dimulai dari 1', R1A.replace('minggu = 0\n', 'minggu = 1\n'))],
       tests=[(['50000', '20000', '110000'], 'visible', None), (['120000', '5000', '100000'], 'hidden', 'saldo awal sudah melebihi target'),
              (['10000', '30000', '75000'], 'hidden', 'setoran terakhir membuat saldo melewati target')]),
  dict(ref=R1B, negs=[('kondisi memakai >= (satu jam lebih saat daya tepat sama dengan batas)', R1B.replace('while daya > batas:', 'while daya >= batas:')),
                      ('badan dijalankan sekali sebelum kondisi diperiksa', R1B.replace('jam = 0\nwhile', 'daya -= pakai\njam = 1\nwhile')),
                      ('penghitung jam dimulai dari 1', R1B.replace('jam = 0\n', 'jam = 1\n'))],
       tests=[(['900', '200', '100'], 'visible', None), (['80', '10', '100'], 'hidden', 'daya awal sudah di bawah batas'),
              (['1000', '300', '50'], 'hidden', 'pemakaian terakhir membuat daya melewati batas')])])
# ---- act-02: for + range(1, n + 1) + akumulasi
R2A = ('# jadwal latihan bertahap\nhari = int(input())\nmenit = int(input())\ntambah = int(input())\ntotal = 0\nfor h in range(1, hari + 1):\n'
       '    print(f"hari {h}: {menit} menit")\n    total += menit\n    menit += tambah\nprint(f"total: {total} menit")\n')
R2B = ('# stok harian\nhari = int(input())\nstok = int(input())\npakai = int(input())\nterpakai = 0\nfor h in range(1, hari + 1):\n'
       '    print(f"hari {h}: stok {stok}")\n    terpakai += pakai\n    stok -= pakai\nprint(f"sisa: {stok}, terpakai: {terpakai}")\n')
LAB['act-02'] = dict(name='Perulangan for atas range dengan akumulasi', comp=[COMP[2], COMP[3]], maxp=40, minutes=50, variants=[
  dict(ref=R2A, negs=[('range(hari) dimulai dari hari 0', R2A.replace('range(1, hari + 1)', 'range(hari)')),
                      ('range(1, hari) melewatkan hari terakhir', R2A.replace('range(1, hari + 1)', 'range(1, hari)')),
                      ('total diberi nilai awal di dalam perulangan', R2A.replace('total = 0\nfor h in range(1, hari + 1):\n', 'for h in range(1, hari + 1):\n    total = 0\n')),
                      ('menit ditambah sebelum dicetak', R2A.replace('    print(f"hari {h}: {menit} menit")\n    total += menit\n    menit += tambah\n', '    menit += tambah\n    print(f"hari {h}: {menit} menit")\n    total += menit\n'))],
       tests=[(['3', '20', '5'], 'visible', None), (['0', '30', '5'], 'hidden', 'jumlah hari nol'), (['1', '45', '10'], 'hidden', 'hanya satu hari'),
              (['5', '10', '0'], 'hidden', 'tanpa penambahan menit'), (['4', '15', '15'], 'hidden', 'penambahan sama dengan menit awal')]),
  dict(ref=R2B, negs=[('range(hari) dimulai dari hari 0', R2B.replace('range(1, hari + 1)', 'range(hari)')),
                      ('range(1, hari) melewatkan hari terakhir', R2B.replace('range(1, hari + 1)', 'range(1, hari)')),
                      ('terpakai diberi nilai awal di dalam perulangan', R2B.replace('terpakai = 0\nfor h in range(1, hari + 1):\n', 'for h in range(1, hari + 1):\n    terpakai = 0\n')),
                      ('stok dikurangi sebelum dicetak', R2B.replace('    print(f"hari {h}: stok {stok}")\n    terpakai += pakai\n    stok -= pakai\n', '    stok -= pakai\n    print(f"hari {h}: stok {stok}")\n    terpakai += pakai\n'))],
       tests=[(['3', '50', '10'], 'visible', None), (['0', '40', '5'], 'hidden', 'jumlah hari nol'), (['1', '9', '9'], 'hidden', 'hanya satu hari'),
              (['4', '12', '0'], 'hidden', 'tanpa pemakaian'), (['5', '100', '25'], 'hidden', 'stok habis dan menjadi negatif di akhir')])])
# ---- act-03: fungsi atas list teks; rekap per kunci (KA-03, KA-10.5); validasi isdigit + panjang sebelum int()
FN3 = ('def {fn}(catatan):\n    rekap = {{}}\n    for baris in catatan:\n        bagian = baris.split(";")\n'
       '        if len(bagian) == 2 and bagian[1].strip().isdigit() and len(bagian[1].strip()) <= {L} and int(bagian[1]) > 0:\n'
       '            {k} = bagian[0].strip()\n            if {k} in rekap:\n                rekap[{k}] += int(bagian[1])\n            else:\n                rekap[{k}] = int(bagian[1])\n    return rekap\n')
R3A = FN3.format(fn='rekap_menit', k='modul', L=3)
R3B = FN3.format(fn='rekap_belanja', k='kategori', L=7)
def neg3(ref, k, L):
    return [('tanpa if k in d (KeyError untuk kunci baru)', ref.replace(f'            if {k} in rekap:\n                rekap[{k}] += int(bagian[1])\n            else:\n                rekap[{k}] = int(bagian[1])\n', f'            rekap[{k}] += int(bagian[1])\n')),
            ('nilai lama ditimpa, bukan ditambah', ref.replace(f'rekap[{k}] += int(bagian[1])', f'rekap[{k}] = int(bagian[1])')),
            ('return di dalam perulangan', ref.replace('    return rekap\n', '').replace(f'                rekap[{k}] = int(bagian[1])\n', f'                rekap[{k}] = int(bagian[1])\n        return rekap\n')),
            ('tanpa pemeriksaan jumlah bagian (len(bagian) == 2)', ref.replace('len(bagian) == 2 and ', '')),
            ('tanpa pemeriksaan panjang sebelum int()', ref.replace(f' and len(bagian[1].strip()) <= {L}', '')),
            ('nilai nol dianggap sah (tanpa > 0)', ref.replace(' and int(bagian[1]) > 0', '')),
            ('kunci tidak di-strip', ref.replace(f'{k} = bagian[0].strip()', f'{k} = bagian[0]')),
            # W12-R01 dan audit mandiri: model yang sebelumnya lolos semua test bernilai
            ('menolak semua angka bernol di depan', ref.replace('bagian[1].strip().isdigit() and', 'bagian[1].strip().isdigit() and bagian[1].strip()[0] != "0" and')),
            ('panjang dihitung sebelum strip', ref.replace(f'len(bagian[1].strip()) <= {L}', f'len(bagian[1]) <= {L}')),
            ('menerima catatan dengan lebih dari dua bagian (len(bagian) >= 2)', ref.replace('len(bagian) == 2 and ', 'len(bagian) >= 2 and '))]
LAB['act-03'] = dict(name='Fungsi rekap per kunci dengan validasi (test fungsi)', comp=[COMP[5], COMP[4], COMP[2]], maxp=30, minutes=50, fn=True, variants=[
  dict(ref=R3A, fn='rekap_menit', L=3, negs=neg3(R3A, 'modul', 3),
       tests=[([['W10;45', 'W11;30', 'W10;15']], 'visible', None),
              ([[' W12 ; 20 ', 'W11', 'W12;3a', 'W12;0045', 'W13;0', 'W12;-5', '', 'W11;045', 'W14;5;9']], 'hidden', 'dua catatan sah (berspasi di sekitar bagian; bernol di depan dalam batas panjang); catatan lain tanpa pemisah, dengan tiga bagian, berhuruf, bernol di depan melebihi panjang, bernilai nol, bertanda minus, atau kosong'),
              ([[]], 'hidden', 'daftar catatan kosong')]),
  dict(ref=R3B, fn='rekap_belanja', L=7, negs=neg3(R3B, 'kategori', 7),
       tests=[([['buah;12000', 'sayur;8000', 'buah;3000']], 'visible', None),
              ([[' susu ; 150000 ', 'roti', 'susu;8rb', 'susu;00012000', 'kopi;0', 'susu;-500', '', 'roti;0012000', 'teh;5000;2']], 'hidden', 'dua catatan sah (berspasi di sekitar bagian; bernol di depan dalam batas panjang); catatan lain tanpa pemisah, dengan tiga bagian, berhuruf, bernol di depan melebihi panjang, bernilai nol, bertanda minus, atau kosong'),
              ([[]], 'hidden', 'daftar catatan kosong')])])
# test panjang tidak dinilai act-03 (W11-F05; dipertahankan seperti W11): {prefix, repeat, count, suffix}
def LONG(prefix, ch, n, suffix=''): return {'prefix': prefix, 'repeat': ch, 'count': n, 'suffix': suffix}
def expand(s): return s if isinstance(s, str) else s['prefix'] + s['repeat'] * s['count'] + s['suffix']
NG3 = {'A': [([LONG('W10;', '9', 5000)], {}, '5000 digit 9 (tanpa pemeriksaan panjang: ValueError di int())'),
             ([LONG('W10;', '0', 5000, '1')], {}, '5000 nol di depan lalu 1'),
             (['W10;999'], {'W10': 999}, 'tepat 3 digit (batas panjang domain), sah'), (['W10;1000'], {}, '4 digit, melewati batas panjang'),
             (['W10;045'], {'W10': 45}, 'nol di depan, total 3 karakter, sah')],
       'B': [([LONG('buah;', '9', 5000)], {}, '5000 digit 9 (tanpa pemeriksaan panjang: ValueError di int())'),
             ([LONG('buah;', '0', 5000, '1')], {}, '5000 nol di depan lalu 1'),
             (['buah;9999999'], {'buah': 9999999}, 'tepat 7 digit (batas panjang domain), sah'), (['buah;10000000'], {}, '8 digit, melewati batas panjang'),
             (['buah;0005000'], {'buah': 5000}, 'nol di depan, total 7 karakter, sah')]}
NG_STATUS = ('NON-GRADED: 0 poin, bukan bagian checks, tidak dijalankan pemeriksa aplikasi, dan tidak memakai anggaran t_ms. Nilai kembali ditulis '
             'tangan lalu dicocokkan dengan solusi acuan oleh generator (verification/w12gen/lab.py) dan verification/xver/xver_length.py (CPython desktop, bukan runtime Android)')
NG_NOTATION = 'Unsur argumen berbentuk {prefix, repeat, count, suffix} berarti prefix + repeat diulang count kali + suffix (agar berkas tidak memuat ribuan digit)'

def lab_header(aid, act):
    fnb = act.get('fn')
    io_txt = ('KA-03: kode pelajar hanya berisi definisi fungsi bertanda tangan tetap (tanpa input()/print di tingkat modul); test memanggil fungsi dengan '
              'argumen literal dan membandingkan nilai kembali beserta tipenya (int ≠ float ≠ bool; dict beserta urutan kunci); print di dalam fungsi diabaikan; ' if fnb else
              'KA-02: stdin satu nilai per baris; input() tanpa prompt; stdout dinormalisasi (CRLF → LF, spasi/tab akhir baris dan baris kosong di akhir dibuang) lalu dibandingkan persis; ')
    return {'activity_id': aid, 'name': act['name'], 'lab_kind': 'python', 'competencies': act['comp'], 'max_points': act['maxp'], 'estimated_minutes': act['minutes'],
            'content_version': VERSION[aid.split('.')[-1]], 'xp': 'Tidak ada identitas XP per aktivitas; XP pada identitas komponen mod-w12.lab (D-28 XI-2)',
            'io_contract': io_txt + ASCII_NOTE,
            'result_codes': 'PASS / FAIL_OUTPUT / FAIL_ERROR / FAIL_TIMEOUT / FAIL_OUTPUT_LIMIT / NOT_RUN_LEARNER / EVALUATION_ERROR (CU-6 §5, D-24)',
            'answer_validation': 'Program kosong → setiap test FAIL_ERROR (0 poin); test lain tetap dinilai (kredit per test, LW-B)',
            'infrastructure': 'Kegagalan infrastruktur → EVALUATION_ERROR, evaluasi diulang dari submission yang sama tanpa attempt baru (D-24 IE-2); bukan skor 0',
            'hidden_test_feedback': 'Test tersembunyi hanya menampilkan kode hasil dan case_description; tanpa input/argumen mentah, keluaran/nilai kembali yang diharapkan, atau keluaran pelajar (D-36 HF-A). Test terlihat menampilkan semuanya',
            'runtime': 'Lab kode Python: runtime aplikasi O-04 NOT VERIFIED (dapat diterima sebagai perencanaan, RM:RV-1); kunci dan fixture diverifikasi CPython desktop (I54:K-4), bukan runtime Android',
            'feedback_stage': 'Setelah aktivitas dievaluasi: kode hasil per test; test terlihat beserta masukan dan hasil'}

NEG_FAILS = {}; NG_RES = {}
# TPL-17: act-01 1.1/1.2 minor (catatan while di spec, W12-F01/N03); act-03 2.0 mayor (fixture c02 dan contoh negatif, W12-R01/R04)
VERSION = {'act-01': '1.2', 'act-02': '1.0', 'act-03': '2.1'}   # act-03 2.1 minor: aturan KA-03.1 vs penilaian perilaku di spec (H01)
def build_lab():
    for act_id, act in LAB.items():
        aid = f'mod-w12.lab.{act_id}'; doc = lab_header(aid, act); doc['variants'] = []
        n = len(act['variants'][0]['tests']); pts = act['maxp'] // n; tms = 600
        check(pts * n == act['maxp'] and tms * n <= 3000, f'{act_id}: poin bulat dan Σ t_ms ≤ 3000')
        for x, v in zip('AB', act['variants']):
            vid = f'{aid}.v{x}'; checks = []
            check(len(v['tests']) == n, f'{vid}: jumlah test sama dengan varian lain (VA-1)')
            for i, (inp, vis, desc) in enumerate(v['tests'], 1):
                if act.get('fn'):
                    check(all(s.isascii() for s in inp[0]), f'{vid} test {i}: argumen ASCII (W10-F01)')
                    st, val = W.run_python_call(v['ref'], v['fn'], inp, 10)
                    check(st == 'OK', f'{vid} test {i}: solusi acuan berjalan')
                    ret = decode(val)
                    checks.append(dict(check_id=f'{vid}.c{i:02d}', **call(i, vis, v['fn'], inp, ret, pts, tms, desc)))
                else:
                    check(all(s.isascii() for s in inp), f'{vid} test {i}: stdin ASCII (W10-F01)')
                    st, o, err = run(v['ref'], inp)
                    check(st == 'OK', f'{vid} test {i}: solusi acuan berjalan ({err[-80:]})')
                    checks.append(dict(check_id=f'{vid}.c{i:02d}', **io(i, vis, inp, o, pts, tms, desc)))
                    check(not W.float_token_errors(o), f'{vid} c{i:02d}: float sederhana (R-A) {o!r}')
            outs = [str(c.get('expected_stdout', c.get('expected_return'))) for c in checks]
            check(len(set(outs)) == n, f'{vid}: setiap test punya hasil berbeda (bukan program keluaran tetap)')
            d = {'variant_id': vid}
            if act.get('fn'): d['function_signature'] = f'{v["fn"]}(catatan)'
            d.update({'reference_solution': v['ref'], 'negative_examples': [{'name': nm, 'code': cd} for nm, cd in v['negs']], 'checks': checks})
            check(not W.python_topic_errors(v['ref'], '12'), f'{vid}: solusi acuan subset W12 {W.python_topic_errors(v["ref"], "12")}')
            check(not W.input_prompt_errors(v['ref']), f'{vid}: input() tanpa prompt (KA-02.2)')
            if act.get('fn'): check(not W.module_level_io_errors(v['ref']), f'{vid}: tanpa input/print di tingkat modul (KA-03.1)')
            for nm, cd in v['negs']:
                check(cd != v['ref'] and not W.python_topic_errors(cd, '12'), f'{vid}: contoh negatif "{nm}" berbeda dari acuan dan subset W12')
                res = {c['check_id'][-3:]: W.python_check_result(cd, c) for c in checks}
                fails = {k: r for k, r in res.items() if r != 'PASS'}
                check(fails, f'{vid}: contoh negatif "{nm}" gagal pada ≥ 1 test ({fails})')
                NEG_FAILS[(vid, nm)] = fails
            if act_id == 'act-03': d['nongraded_length_tests'] = nongraded(vid, v, x)
            doc['variants'].append(d)
        dump(f'lab/{act_id}/checks.yaml', doc, '# W12 — pemeriksaan lab kode (kunci; tidak ditampilkan sebelum dievaluasi). Kontrak KA-01, KA-02, KA-03, KA-08, KA-10.5')
    # bukti khusus (kegagalan yang diharapkan pada test tertentu)
    for x in 'AB':
        F = lambda nm, a='act-03': NEG_FAILS[(f'mod-w12.lab.{a}.v{x}', nm)]
        check(F('tanpa if k in d (KeyError untuk kunci baru)').get('c01') == 'FAIL_ERROR', f'act-03 v{x}: tanpa if k in d → c01 FAIL_ERROR (KeyError)')
        check(F('tanpa pemeriksaan jumlah bagian (len(bagian) == 2)') == {'c02': 'FAIL_ERROR'}, f'act-03 v{x}: tanpa len(bagian) == 2 → c02 FAIL_ERROR (IndexError)')
        check(F('tanpa pemeriksaan panjang sebelum int()') == {'c02': 'FAIL_OUTPUT'}, f'act-03 v{x}: tanpa batas panjang → c02 FAIL_OUTPUT (nol di depan melebihi panjang diterima)')
        check(F('return di dalam perulangan').get('c01') == 'FAIL_OUTPUT', f'act-03 v{x}: return di dalam for → c01 FAIL_OUTPUT')
        check(F('menolak semua angka bernol di depan') == {'c02': 'FAIL_OUTPUT'}, f'act-03 v{x} (R01): menolak semua nol di depan → c02 FAIL_OUTPUT (nol di depan dalam batas panjang sah)')
        check(F('panjang dihitung sebelum strip') == {'c02': 'FAIL_OUTPUT'}, f'act-03 v{x}: panjang sebelum strip → c02 FAIL_OUTPUT (nilai sah berspasi ditolak)')
        check(F('menerima catatan dengan lebih dari dua bagian (len(bagian) >= 2)') == {'c02': 'FAIL_OUTPUT'}, f'act-03 v{x} (audit): len(bagian) >= 2 → c02 FAIL_OUTPUT (catatan tiga bagian diterima)')
        check(F('kondisi memakai <= (satu minggu lebih saat saldo tepat sama dengan target)' if x == 'A' else 'kondisi memakai >= (satu jam lebih saat daya tepat sama dengan batas)', 'act-01') == {'c01': 'FAIL_OUTPUT'},
              f'act-01 v{x}: operator batas salah → c01 FAIL_OUTPUT (berhenti tepat di batas)')
        check(F('badan dijalankan sekali sebelum kondisi diperiksa', 'act-01').get('c02') == 'FAIL_OUTPUT', f'act-01 v{x}: model do-while → c02 FAIL_OUTPUT (0 putaran)')
        check(F('range(1, hari) melewatkan hari terakhir', 'act-02').get('c03') == 'FAIL_OUTPUT', f'act-02 v{x}: range(1, hari) → c03 FAIL_OUTPUT (satu hari)')
    for x, ref, fn in (('A', R3A, 'rekap_menit'), ('B', R3B, 'rekap_belanja')):
        c02 = LAB['act-03']['variants']['AB'.index(x)]['tests'][1][0]
        st, _ = W.run_python_call(ref.replace('len(bagian) == 2 and ', ''), fn, c02, 10); check(st == 'FAIL_ERROR', f'act-03 v{x}: model tanpa len(bagian) == 2 → error (IndexError)')

def decode(v):
    k, x = v
    if k == 'dict': return {decode(a): decode(b) for a, b in x}
    if k == 'list': return [decode(a) for a in x]
    if k in ('int', 'str', 'bool'): return x
    if k == 'float': return float(x)
    raise SystemExit(f'tipe nilai kembali tidak didukung: {k}')

def nongraded(vid, v, x):
    L = v['L']; ref = v['ref']; fn = v['fn']
    nolen = ref.replace(f' and len(bagian[1].strip()) <= {L}', '')
    tests, errs = [], []
    for i, (arg, want, case) in enumerate(NG3[x], 1):
        tid = f'L{i:02d}'; a = [[expand(s) for s in arg]]
        st, val = W.run_python_call(ref, fn, a, 10); check(st == 'OK' and decode(val) == want, f'{vid} {tid}: acuan = nilai kembali tulisan tangan ({case})')
        st2, _ = W.run_python_call(nolen, fn, a, 10)
        if st2 != 'OK': errs.append(tid)
        tests.append({'id': tid, 'case': case, 'args': [arg], 'expected_return': want})
    check(errs == ['L01', 'L02'], f'{vid}: tanpa batas panjang → error tepat pada 5000 digit {errs}')
    NG_RES[vid] = errs
    return {'status': NG_STATUS, 'args_notation': NG_NOTATION, 'tests': tests,
            'without_length_check': {'name': 'tanpa pemeriksaan panjang sebelum int()', 'code': nolen,
                                     'graded_result': 'FAIL_OUTPUT pada test bernilai c02 (bagian angka bernol di depan yang melebihi panjang diterima); model ini juga ada di negative_examples',
                                     'nongraded_result': f'FAIL_ERROR (ValueError) pada {", ".join(errs)}'}}
