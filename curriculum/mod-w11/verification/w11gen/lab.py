"""Lab kode W11: 3 aktivitas × 2 varian (30/40/30). Solusi acuan dan setiap test dijalankan di CPython desktop; setiap
contoh negatif wajib gagal ≥ 1 test (KA-02.8). Semua stdin ASCII (W10-F01)."""
from common import *

def io(i, vis, stdin, exp, pts, t, desc=None):
    d = {'kind': 'python_io', 'test_index': i, 'visibility': vis, 't_ms': t, 'points': pts, 'stdin': stdin, 'expected_stdout': exp}
    if desc: d['case_description'] = desc
    return d

LAB = {}
# ---- act-01: perbandingan + if–else + == pada teks
R1A = ('# tiket wahana\nusia = int(input())\nkode = input().strip().upper()\nif usia < 12:\n    jenis = "anak"\n    harga = 20000\nelse:\n    jenis = "dewasa"\n    harga = 35000\n'
       'if kode == "HEMAT":\n    harga = harga - 5000\nprint(f"tiket: {jenis}")\nprint(f"harga: {harga}")\n')
R1B = ('# ongkos kirim\nberat = int(input())\nkode = input().strip().upper()\nif berat < 5:\n    paket = "ringan"\n    ongkir = 9000\nelse:\n    paket = "berat"\n    ongkir = 16000\n'
       'if kode == "KIRIM":\n    ongkir = ongkir - 4000\nprint(f"paket: {paket}")\nprint(f"ongkir: {ongkir}")\n')
LAB['act-01'] = dict(name='Tarif dengan if–else dan perbandingan (<, ==, normalisasi teks)', comp=[COMP[1], COMP[3]], maxp=30, minutes=50, variants=[
  dict(ref=R1A, negs=[('batas usia memakai <= (usia 12 dianggap anak)', R1A.replace('usia < 12', 'usia <= 12')),
                      ('kode promo tidak dinormalisasi (tanpa strip dan upper)', R1A.replace('kode = input().strip().upper()', 'kode = input()')),
                      ('kode promo diperiksa dengan in, bukan ==', R1A.replace('if kode == "HEMAT":', 'if "HEMAT" in kode:'))],
       tests=[(['8', 'hemat'], 'visible', None), (['12', ' HEMAT '], 'hidden', 'usia tepat pada batas; kode promo benar dengan spasi di tepi'),
              (['11', 'HEMAT10'], 'hidden', 'usia satu di bawah batas; kode memuat kata promo tetapi tidak sama persis')]),
  dict(ref=R1B, negs=[('batas berat memakai <= (berat 5 dianggap ringan)', R1B.replace('berat < 5', 'berat <= 5')),
                      ('kode diskon tidak dinormalisasi (tanpa strip dan upper)', R1B.replace('kode = input().strip().upper()', 'kode = input()')),
                      ('kode diskon diperiksa dengan in, bukan ==', R1B.replace('if kode == "KIRIM":', 'if "KIRIM" in kode:'))],
       tests=[(['3', 'kirim'], 'visible', None), (['5', ' KIRIM '], 'hidden', 'berat tepat pada batas; kode diskon benar dengan spasi di tepi'),
              (['4', 'KIRIM2'], 'hidden', 'berat satu di bawah batas; kode memuat kata diskon tetapi tidak sama persis')])])
# ---- act-02: if–elif–else + and/not
R2A = ('# indikator baterai\npersen = int(input())\nmengisi = input().strip() == "ya"\nif persen >= 80:\n    level = "penuh"\nelif persen >= 40:\n    level = "sedang"\n'
       'elif persen >= 15:\n    level = "rendah"\nelse:\n    level = "kritis"\nif persen < 20 and not mengisi:\n    peringatan = "ya"\nelse:\n    peringatan = "tidak"\n'
       'print(f"level: {level}")\nprint(f"peringatan: {peringatan}")\n')
R2B = ('# tandon air\npersen = int(input())\npompa_aktif = input().strip() == "aktif"\nif persen >= 90:\n    status = "penuh"\nelif persen >= 50:\n    status = "cukup"\n'
       'elif persen >= 20:\n    status = "rendah"\nelse:\n    status = "kosong"\nif persen < 30 and not pompa_aktif:\n    isi = "ya"\nelse:\n    isi = "tidak"\n'
       'print(f"status: {status}")\nprint(f"isi ulang: {isi}")\n')
LAB['act-02'] = dict(name='Kategori dengan if–elif–else, and, dan not', comp=[COMP[4], COMP[2], COMP[1]], maxp=40, minutes=50, variants=[
  dict(ref=R2A, negs=[('urutan elif dari ambang terkecil (persen >= 15 diperiksa lebih dulu)', R2A.replace('if persen >= 80:\n    level = "penuh"\nelif persen >= 40:\n    level = "sedang"\nelif persen >= 15:\n    level = "rendah"',
                                                                                                  'if persen >= 15:\n    level = "rendah"\nelif persen >= 40:\n    level = "sedang"\nelif persen >= 80:\n    level = "penuh"')),
                      ('batas penuh memakai > 80', R2A.replace('persen >= 80', 'persen > 80')),
                      ('peringatan memakai or, bukan and', R2A.replace('persen < 20 and not mengisi', 'persen < 20 or not mengisi')),
                      ('status pengisian tidak di-strip', R2A.replace('mengisi = input().strip() == "ya"', 'mengisi = input() == "ya"'))],
       tests=[(['55', 'tidak'], 'visible', None), (['80', 'ya'], 'hidden', 'persen tepat pada batas level tertinggi; sedang mengisi'),
              (['39', 'tidak'], 'hidden', 'persen satu di bawah batas level kedua; bukan sedang mengisi; di atas ambang peringatan'),
              (['19', ' tidak '], 'hidden', 'persen di bawah ambang peringatan; bukan sedang mengisi; status berspasi di tepi'),
              (['14', ' ya '], 'hidden', 'persen terendah; sedang mengisi; status berspasi di tepi')]),
  dict(ref=R2B, negs=[('urutan elif dari ambang terkecil (persen >= 20 diperiksa lebih dulu)', R2B.replace('if persen >= 90:\n    status = "penuh"\nelif persen >= 50:\n    status = "cukup"\nelif persen >= 20:\n    status = "rendah"',
                                                                                                  'if persen >= 20:\n    status = "rendah"\nelif persen >= 50:\n    status = "cukup"\nelif persen >= 90:\n    status = "penuh"')),
                      ('batas penuh memakai > 90', R2B.replace('persen >= 90', 'persen > 90')),
                      ('isi ulang memakai or, bukan and', R2B.replace('persen < 30 and not pompa_aktif', 'persen < 30 or not pompa_aktif')),
                      ('status pompa tidak di-strip', R2B.replace('pompa_aktif = input().strip() == "aktif"', 'pompa_aktif = input() == "aktif"'))],
       tests=[(['70', 'mati'], 'visible', None), (['90', 'aktif'], 'hidden', 'persen tepat pada batas status tertinggi; pompa menyala'),
              (['49', 'mati'], 'hidden', 'persen satu di bawah batas status kedua; pompa padam; di atas ambang isi ulang'),
              (['29', ' mati '], 'hidden', 'persen di bawah ambang isi ulang; pompa padam; status berspasi di tepi'),
              (['19', ' aktif '], 'hidden', 'persen terendah; pompa menyala; status berspasi di tepi')])])
# ---- act-03: validasi sebelum konversi + hubung-singkat + if k in d (KA-08.4, KA-10.5)
BLK = ('{b} = input().split(";")\nif len({b}) == 2 and {b}[1].strip().isdigit() and len({b}[1].strip()) <= {L} and int({b}[1]) > 0:\n    {k} = {b}[0].strip()\n'
       '    if {k} in rekap:\n        rekap[{k}] = rekap[{k}] + int({b}[1])\n    else:\n        rekap[{k}] = int({b}[1])\nelse:\n    tidak_valid = tidak_valid + 1\n')
# W11-F05: panjang bagian angka dibatasi domain (menit ≤ 3 digit, harga ≤ 7 digit) sebelum int(); CPython menolak teks digit > 4300 digit
R3A = ('# rekap menit belajar per modul\nrekap = {"W09": 60}\ntidak_valid = 0\n' + BLK.format(b='b1', k='modul', L=3) + BLK.format(b='b2', k='modul', L=3) +
       'print(f"rekap: {rekap}")\nprint(f"baris tidak valid: {tidak_valid}")\n')
R3B = ('# rekap belanja per kategori\nrekap = {"buah": 25000}\ntidak_valid = 0\n' + BLK.format(b='b1', k='kategori', L=7) + BLK.format(b='b2', k='kategori', L=7) +
       'print(f"rekap: {rekap}")\nprint(f"baris tidak valid: {tidak_valid}")\n')
def neg3(ref, k, L):
    return [('tanpa pemeriksaan jumlah bagian (len(b) == 2)', ref.replace('len(b1) == 2 and ', '').replace('len(b2) == 2 and ', '')),
            ('tanpa isdigit sebelum int()', ref.replace(' and b1[1].strip().isdigit()', '').replace(' and b2[1].strip().isdigit()', '')),
            ('nilai lama ditimpa, bukan ditambah', ref.replace(f'rekap[{k}] + int(b1[1])', 'int(b1[1])').replace(f'rekap[{k}] + int(b2[1])', 'int(b2[1])')),
            ('nilai nol dianggap valid (tanpa > 0)', ref.replace(' and int(b1[1]) > 0', '').replace(' and int(b2[1]) > 0', '')),
            ('kunci tidak di-strip', ref.replace(f'{k} = b1[0].strip()', f'{k} = b1[0]').replace(f'{k} = b2[0].strip()', f'{k} = b2[0]')),
            # W11-F05 batch 2: model tanpa batas panjang (= solusi acuan 1.0) wajib gagal test bernilai c01 (nol di depan melebihi panjang domain)
            ('tanpa pemeriksaan panjang (len) sebelum int() — solusi acuan versi 1.0', ref.replace(f' and len(b1[1].strip()) <= {L}', '').replace(f' and len(b2[1].strip()) <= {L}', ''))]
# W11-F05: test panjang NON-GRADED (0 poin; bukan bagian checks; tidak memakai anggaran t_ms). Keluaran ditulis tangan,
# lalu dibandingkan dengan keluaran solusi acuan. Unsur stdin dict = prefix + repeat × count + suffix.
def LONG(prefix, ch, n, suffix=''): return {'prefix': prefix, 'repeat': ch, 'count': n, 'suffix': suffix}
def expand(s): return s if isinstance(s, str) else s['prefix'] + s['repeat'] * s['count'] + s['suffix']
def _ng(first, case, rekap, bad, second):
    return dict(stdin=[first, second], case=case, expected_stdout=f'rekap: {rekap}\nbaris tidak valid: {bad}')
NG3A = [_ng('W10;999', 'menit tepat 3 digit (batas panjang domain), sah', "{'W09': 90, 'W10': 999}", 0, 'W09;30'),
        _ng('W10;1000', 'menit 4 digit, melewati batas panjang', "{'W09': 90}", 1, 'W09;30'),
        _ng('W10;045', 'nol di depan, total 3 karakter, sah (int membuang nol di depan)', "{'W09': 90, 'W10': 45}", 0, 'W09;30'),
        _ng('W10;0045', 'nol di depan, total 4 karakter, melewati batas panjang', "{'W09': 90}", 1, 'W09;30'),
        _ng(LONG('W10;', '9', 5000), '5000 digit 9 (tanpa pemeriksaan panjang: ValueError di int())', "{'W09': 90}", 1, 'W09;30'),
        _ng(LONG('W10;', '0', 5000, '1'), '5000 nol di depan lalu 1 (nol di depan ikut dihitung batas int())', "{'W09': 90}", 1, 'W09;30'),
        _ng('W10;', 'bagian menit kosong', "{'W09': 90}", 1, 'W09;30'),
        _ng('', 'baris kosong', "{'W09': 90}", 1, 'W09;30'),
        _ng('W10; 7 ', 'menit berspasi di tepi, sah', "{'W09': 90, 'W10': 7}", 0, 'W09;30'),
        _ng('W10;-5', 'tanda minus (bukan digit)', "{'W09': 90}", 1, 'W09;30'),
        _ng('W10;9 9', 'spasi di tengah bagian menit (bukan digit)', "{'W09': 90}", 1, 'W09;30')]
NG3B = [_ng('sayur;9999999', 'harga tepat 7 digit (batas panjang domain), sah', "{'buah': 33000, 'sayur': 9999999}", 0, 'buah;8000'),
        _ng('sayur;10000000', 'harga 8 digit, melewati batas panjang', "{'buah': 33000}", 1, 'buah;8000'),
        _ng('sayur;0005000', 'nol di depan, total 7 karakter, sah (int membuang nol di depan)', "{'buah': 33000, 'sayur': 5000}", 0, 'buah;8000'),
        _ng('sayur;00005000', 'nol di depan, total 8 karakter, melewati batas panjang', "{'buah': 33000}", 1, 'buah;8000'),
        _ng(LONG('sayur;', '9', 5000), '5000 digit 9 (tanpa pemeriksaan panjang: ValueError di int())', "{'buah': 33000}", 1, 'buah;8000'),
        _ng(LONG('sayur;', '0', 5000, '1'), '5000 nol di depan lalu 1 (nol di depan ikut dihitung batas int())', "{'buah': 33000}", 1, 'buah;8000'),
        _ng('sayur;', 'bagian harga kosong', "{'buah': 33000}", 1, 'buah;8000'),
        _ng('', 'baris kosong', "{'buah': 33000}", 1, 'buah;8000'),
        _ng('sayur; 7000 ', 'harga berspasi di tepi, sah', "{'buah': 33000, 'sayur': 7000}", 0, 'buah;8000'),
        _ng('sayur;-500', 'tanda minus (bukan digit)', "{'buah': 33000}", 1, 'buah;8000'),
        _ng('sayur;5 000', 'spasi di tengah bagian harga (bukan digit)', "{'buah': 33000}", 1, 'buah;8000')]
NG_STATUS = ('NON-GRADED (W11-F05): 0 poin, bukan bagian checks, tidak dijalankan pemeriksa aplikasi, dan tidak memakai anggaran t_ms. '
             'Keluaran ditulis tangan lalu dicocokkan dengan solusi acuan oleh generator dan verification/xver/f05_length.py (CPython desktop, '
             'bukan runtime Android). Jumlah test bernilai, bobot, dan anggaran waktu tidak berubah')
NG_NOTATION = 'Unsur stdin berbentuk {prefix, repeat, count, suffix} berarti prefix + repeat diulang count kali + suffix (agar berkas tidak memuat ribuan digit)'
LAB['act-03'] = dict(name='Rekap dua baris data dengan validasi dan if k in d', comp=[COMP[6], COMP[5], COMP[2]], maxp=30, minutes=50, variants=[
  dict(ref=R3A, negs=neg3(R3A, 'modul', 3), ng=NG3A, L=3,
       tests=[(['W10;0045', 'W09;30'], 'visible', None), ([' W10 ; 20 ', 'W09;3a'], 'hidden', 'baris pertama sah dengan spasi di sekitar bagian; menit baris kedua memuat huruf'),
              (['W11', 'W09;0'], 'hidden', 'baris pertama tanpa pemisah; menit baris kedua nol')]),
  dict(ref=R3B, negs=neg3(R3B, 'kategori', 7), ng=NG3B, L=7,
       tests=[(['sayur;00012000', 'buah;8000'], 'visible', None), ([' sayur ; 5000 ', 'buah;8rb'], 'hidden', 'baris pertama sah dengan spasi di sekitar bagian; harga baris kedua memuat huruf'),
              (['susu', 'buah;0'], 'hidden', 'baris pertama tanpa pemisah; harga baris kedua nol')])])

def lab_header(aid, act):
    return {'activity_id': aid, 'name': act['name'], 'lab_kind': 'python', 'competencies': act['comp'], 'max_points': act['maxp'], 'estimated_minutes': act['minutes'],
            'content_version': VERSION[aid.split('.')[-1]], 'xp': 'Tidak ada identitas XP per aktivitas; XP pada identitas komponen mod-w11.lab (D-28 XI-2)',
            'io_contract': 'KA-02: stdin satu nilai per baris; input() tanpa prompt; stdout dinormalisasi (CRLF → LF, spasi/tab akhir baris dan baris kosong di akhir dibuang) lalu dibandingkan persis; ' + ASCII_NOTE,
            'result_codes': 'PASS / FAIL_OUTPUT / FAIL_ERROR / FAIL_TIMEOUT / FAIL_OUTPUT_LIMIT / NOT_RUN_LEARNER / EVALUATION_ERROR (CU-6 §5, D-24)',
            'answer_validation': 'Program kosong → setiap test FAIL_ERROR (0 poin); test lain tetap dinilai (kredit per test, LW-B)',
            'infrastructure': 'Kegagalan infrastruktur → EVALUATION_ERROR, evaluasi diulang dari submission yang sama tanpa attempt baru (D-24 IE-2); bukan skor 0',
            'hidden_test_feedback': 'Test tersembunyi hanya menampilkan kode hasil dan case_description; tanpa input mentah, output diharapkan, atau output pelajar (D-36 HF-A). Test terlihat menampilkan semuanya',
            'runtime': 'Lab kode Python: runtime aplikasi O-04 NOT VERIFIED (dapat diterima sebagai perencanaan, RM:RV-1); kunci dan fixture diverifikasi CPython desktop (I54:K-4), bukan runtime Android',
            'feedback_stage': 'Setelah aktivitas dievaluasi: kode hasil per test; test terlihat beserta input dan output'}

NEG_FAILS = {}; NG_RES = {}
def nongraded(vid, v, checks):
    L = v['L']; ref = v['ref']
    nolen = ref.replace(f' and len(b1[1].strip()) <= {L}', '').replace(f' and len(b2[1].strip()) <= {L}', '')
    check(nolen != ref and 'len(b1[1]' not in nolen, f'{vid}: model tanpa pemeriksaan panjang dibentuk')
    gres = {c['check_id'][-3:]: W.python_check_result(nolen, c) for c in checks}
    check({k: r for k, r in gres.items() if r != 'PASS'} == {'c01': 'FAIL_OUTPUT'}, f'{vid}: model tanpa pemeriksaan panjang gagal test bernilai c01 (nol di depan melebihi panjang domain) {gres}')
    tests, res = [], {}
    for i, t in enumerate(v['ng'], 1):
        tid = f'L{i:02d}'; stdin = [expand(s) for s in t['stdin']]
        check(all(s.isascii() for s in stdin), f'{vid} {tid}: stdin ASCII')
        st, o, err = out(ref, stdin)
        check(st == 'OK' and o == t['expected_stdout'], f'{vid} {tid}: solusi acuan = keluaran tulisan tangan ({t["case"]})')
        r = W.python_check_result(nolen, {'kind': 'python_io', 'stdin': stdin, 'expected_stdout': t['expected_stdout'], 't_ms': 600})
        res[tid] = r
        tests.append({'id': tid, 'case': t['case'], 'stdin': t['stdin'], 'expected_stdout': t['expected_stdout']})
    errs = sorted(k for k, r in res.items() if r == 'FAIL_ERROR'); outs = sorted(k for k, r in res.items() if r == 'FAIL_OUTPUT')
    long_ids = [f'L{i:02d}' for i, t in enumerate(v['ng'], 1) if not isinstance(t['stdin'][0], str)]
    check(errs == long_ids, f'{vid}: tanpa pemeriksaan panjang → FAIL_ERROR tepat pada masukan digit panjang {errs}')
    e = err_of(nolen, [expand(v['ng'][4]['stdin'][0]), v['ng'][4]['stdin'][1]]); check(e == 'ValueError', f'{vid}: model tanpa pemeriksaan panjang → ValueError ({e})')
    NG_RES[vid] = res
    return {'status': NG_STATUS, 'stdin_notation': NG_NOTATION, 'tests': tests,
            'without_length_check': {'name': 'tanpa pemeriksaan panjang (len) sebelum int() — solusi acuan versi 1.0', 'code': nolen,
                                     'graded_result': 'FAIL_OUTPUT pada test bernilai c01 (bagian angka bernol di depan melebihi panjang domain diterima); PASS pada c02–c03. Model ini juga tercantum di negative_examples (W11-F05 batch 2)',
                                     'nongraded_result': f'FAIL_ERROR (ValueError) pada {", ".join(errs)}; FAIL_OUTPUT pada {", ".join(outs)} (teks digit lebih panjang dari batas domain diterima)'}}
# TPL-17: act-01/02 klarifikasi io_contract dan domain (minor); act-03 solusi acuan dan aturan sah berubah (mayor) — W11-F05
VERSION = {'act-01': '1.1', 'act-02': '1.1', 'act-03': '3.0'}

def build_lab():
    for act_id, act in LAB.items():
        aid = f'mod-w11.lab.{act_id}'; doc = lab_header(aid, act); doc['variants'] = []
        n = len(act['variants'][0]['tests']); pts = act['maxp'] // n; tms = 600
        check(pts * n == act['maxp'] and tms * n <= 3000, f'{act_id}: poin bulat dan Σ t_ms ≤ 3000')
        for x, v in zip('AB', act['variants']):
            vid = f'{aid}.v{x}'; checks = []
            check(len(v['tests']) == n, f'{vid}: jumlah test sama dengan varian lain (VA-1)')
            for i, (stdin, vis, desc) in enumerate(v['tests'], 1):
                check(all(s.isascii() for s in stdin), f'{vid} test {i}: stdin ASCII (W10-F01)')
                st, o, err = run(v['ref'], stdin)
                check(st == 'OK', f'{vid} test {i}: solusi acuan berjalan ({err[-80:]})')
                checks.append(dict(check_id=f'{vid}.c{i:02d}', **io(i, vis, stdin, o, pts, tms, desc)))
                check(not W.float_token_errors(o), f'{vid} c{i:02d}: float sederhana (R-A) {o!r}')
            check(len({c['expected_stdout'] for c in checks}) == n, f'{vid}: setiap test punya keluaran berbeda (bukan program keluaran tetap)')
            d = {'variant_id': vid, 'reference_solution': v['ref'], 'negative_examples': [{'name': nm, 'code': cd} for nm, cd in v['negs']], 'checks': checks}
            check(not W.python_topic_errors(v['ref'], '11'), f'{vid}: solusi acuan subset W11 {W.python_topic_errors(v["ref"], "11")}')
            check(not W.input_prompt_errors(v['ref']), f'{vid}: input() tanpa prompt (KA-02.2)')
            for nm, cd in v['negs']:
                check(cd != v['ref'], f'{vid}: contoh negatif "{nm}" berbeda dari acuan')
                res = {c['check_id'][-3:]: W.python_check_result(cd, c) for c in checks}
                fails = {k: r for k, r in res.items() if r != 'PASS'}
                check(fails, f'{vid}: contoh negatif "{nm}" gagal pada ≥ 1 test ({fails})')
                NEG_FAILS[(vid, nm)] = fails
            if v.get('ng'): d['nongraded_length_tests'] = nongraded(vid, v, checks)
            doc['variants'].append(d)
        dump(f'lab/{act_id}/checks.yaml', doc, '# W11 — pemeriksaan lab kode (kunci; tidak ditampilkan sebelum dievaluasi). Kontrak KA-01, KA-02, KA-08, KA-10.5')
    # bukti semantik khusus (W09-F04): kegagalan yang hanya dapat dihindari dengan konsep yang dinilai
    for x in 'AB':
        vid = f'mod-w11.lab.act-03.v{x}'
        f = NEG_FAILS[(vid, 'tanpa pemeriksaan jumlah bagian (len(b) == 2)')]; check(f == {'c03': 'FAIL_ERROR'}, f'{vid}: tanpa len → c03 FAIL_ERROR (IndexError) {f}')
        f = NEG_FAILS[(vid, 'tanpa pemeriksaan panjang (len) sebelum int() — solusi acuan versi 1.0')]; check(f == {'c01': 'FAIL_OUTPUT'}, f'{vid}: tanpa batas panjang → c01 FAIL_OUTPUT {f}')
        f = NEG_FAILS[(vid, 'tanpa isdigit sebelum int()')]; check(f.get('c02') == 'FAIL_ERROR', f'{vid}: tanpa isdigit → c02 FAIL_ERROR (ValueError) {f}')
    for x, ref in (('A', R3A), ('B', R3B)):
        e = err_of(ref.replace('len(b1) == 2 and ', ''), LAB['act-03']['variants']['AB'.index(x)]['tests'][2][0]); check(e == 'IndexError', f'act-03 v{x}: model tanpa len → IndexError')
        e = err_of(ref.replace(' and b2[1].strip().isdigit()', ''), LAB['act-03']['variants']['AB'.index(x)]['tests'][1][0]); check(e == 'ValueError', f'act-03 v{x}: model tanpa isdigit → ValueError')
