"""Mini-project W11 "Penentu Kategori Nilai" (D-33 A.3: program Python dengan kondisi; test termasuk batas 74/75), MR-A."""
import re, time
from common import *
from lab import io

PREF = ('# Penentu kategori nilai\nnama = input().strip()\nnilai_teks = input().strip()\nhadir = int(input())\nprint(f"nama: {nama}")\n'
        'if nilai_teks.isdigit() and len(nilai_teks) <= 3 and int(nilai_teks) <= 100:\n    nilai = int(nilai_teks)\n'
        '    if nilai >= 85:\n        kategori = "A"\n    elif nilai >= 75:\n        kategori = "B"\n    elif nilai >= 60:\n        kategori = "C"\n    else:\n        kategori = "D"\n'
        '    if nilai >= 75 and hadir >= 80:\n        status = "LULUS"\n    else:\n        status = "TIDAK LULUS"\n'
        '    if nilai < 75 and hadir < 80:\n        catatan = "nilai dan kehadiran kurang"\n    elif nilai < 75:\n        catatan = "nilai kurang"\n'
        '    elif hadir < 80:\n        catatan = "kehadiran kurang"\n    else:\n        catatan = "-"\n'
        '    print(f"kategori: {kategori}")\n    print(f"status: {status}")\n    print(f"catatan: {catatan}")\nelse:\n    print("nilai tidak valid")\n')
# Bentuk setara (diterima karena dinilai lewat keluaran, D-33 CR-2): validasi bersarang, rentang berantai, status bersarang
PALT = ('nama = input().strip()\nteks = input().strip()\nhadir = int(input())\nprint("nama:", nama)\nif teks.isdigit() and len(teks) <= 3:\n    n = int(teks)\n    if n <= 100:\n'
        '        if 85 <= n:\n            print("kategori: A")\n        elif 75 <= n <= 84:\n            print("kategori: B")\n        elif 60 <= n < 75:\n            print("kategori: C")\n'
        '        else:\n            print("kategori: D")\n        if n >= 75:\n            if hadir >= 80:\n                print("status: LULUS")\n            else:\n                print("status: TIDAK LULUS")\n'
        '        else:\n            print("status: TIDAK LULUS")\n        if not n >= 75 and not hadir >= 80:\n            print("catatan: nilai dan kehadiran kurang")\n'
        '        elif n < 75:\n            print("catatan: nilai kurang")\n        elif hadir < 80:\n            print("catatan: kehadiran kurang")\n        else:\n            print("catatan: -")\n'
        '    else:\n        print("nilai tidak valid")\nelse:\n    print("nilai tidak valid")\n')
PTESTS = [(['Rina Wijaya', '84', '90'], 'visible', None),
          (['  Budi Santoso ', '74', '95'], 'hidden', 'nilai satu di bawah batas lulus; nama berspasi di tepi'),
          (['Sri', '75', '80'], 'hidden', 'nilai dan kehadiran tepat pada batas lulus'),
          (['Agus', '85', '79'], 'hidden', 'nilai tepat pada batas kategori tertinggi; kehadiran satu di bawah batas'),
          # W11-F05 batch 2: batas 84 dipindah ke test terlihat; test ini menguji nol di depan yang melebihi panjang domain (1–3 digit)
          (['Nia', '0085', '100'], 'hidden', 'nilai berupa digit dengan nol di depan sehingga lebih panjang dari domain nilai'),
          (['Dewi', '60', '70'], 'hidden', 'nilai tepat pada batas kategori ketiga; nilai dan kehadiran sama-sama kurang'),
          (['Tono', '59', '85'], 'hidden', 'nilai satu di bawah batas kategori ketiga'),
          (['Ika', ' 100 ', '80'], 'hidden', 'nilai maksimum dengan spasi di tepi; kehadiran tepat pada batas'),
          (['Joko', '8O', '90'], 'hidden', 'nilai memuat huruf O (salah ketik)'),
          (['Lina', '101', '90'], 'hidden', 'nilai berupa angka tetapi melebihi batas atas')]
COND = 'nilai_teks.isdigit() and len(nilai_teks) <= 3 and int(nilai_teks) <= 100'
SWAP = 'int(nilai_teks) <= 100 and nilai_teks.isdigit() and len(nilai_teks) <= 3'
NEGS = [('tanpa isdigit sebelum int() (nilai tidak divalidasi)', PREF.replace(COND, 'len(nilai_teks) <= 3 and int(nilai_teks) <= 100')),
        ('urutan operand and ditukar (int() dihitung sebelum isdigit())', PREF.replace(COND, SWAP)),
        ('tanpa batas atas 100', PREF.replace(COND, 'nilai_teks.isdigit() and len(nilai_teks) <= 3')),
        ('urutan kategori dari ambang terkecil (>= 60 diperiksa lebih dulu)', PREF.replace(
            '    if nilai >= 85:\n        kategori = "A"\n    elif nilai >= 75:\n        kategori = "B"\n    elif nilai >= 60:\n        kategori = "C"',
            '    if nilai >= 60:\n        kategori = "C"\n    elif nilai >= 75:\n        kategori = "B"\n    elif nilai >= 85:\n        kategori = "A"')),
        ('batas kategori B memakai > 75', PREF.replace('elif nilai >= 75:', 'elif nilai > 75:')),
        ('status memakai or, bukan and', PREF.replace('nilai >= 75 and hadir >= 80', 'nilai >= 75 or hadir >= 80')),
        ('catatan memeriksa nilai < 75 sebelum kondisi gabungan', PREF.replace(
            '    if nilai < 75 and hadir < 80:\n        catatan = "nilai dan kehadiran kurang"\n    elif nilai < 75:\n        catatan = "nilai kurang"',
            '    if nilai < 75:\n        catatan = "nilai kurang"\n    elif nilai < 75 and hadir < 80:\n        catatan = "nilai dan kehadiran kurang"')),
        ('nilai tidak di-strip sebelum isdigit()', PREF.replace('nilai_teks = input().strip()', 'nilai_teks = input()')),
        ('batas kehadiran memakai > 80', PREF.replace('hadir >= 80', 'hadir > 80').replace('hadir < 80', 'hadir <= 80')),
        ('tanpa pemeriksaan panjang sebelum int() (solusi acuan versi 1.0)', PREF.replace(COND, 'nilai_teks.isdigit() and int(nilai_teks) <= 100'))]
F2_CODE = 'print(not 74 >= 75 and 90 >= 80)\n'
F3_CODE = 'n = int(input())\nif n > 75:\n    print("B")\nelif n > 60:\n    print("C")\nelse:\n    print("D")\n'

def build_project():
    coded = []
    for i, (stdin, vis, desc) in enumerate(PTESTS, 1):
        check(all(s.isascii() for s in stdin), f'proyek test {i}: stdin ASCII (W10-F01)')
        st, o, err = run(PREF, stdin); check(st == 'OK', f'proyek test {i} berjalan ({err[-80:]})')
        coded.append(dict(id=f'mod-w11.project.K1.c{i:02d}', **io(i, vis, stdin, o, 5, 300, desc)))
    check(len({c['expected_stdout'] for c in coded}) >= 8, 'proyek: keluaran test bervariasi')
    check(sum(c['t_ms'] for c in coded) <= 3000, 'proyek: Σ t_ms ≤ 3000 (D-24/D-35)')
    check(not W.python_topic_errors(PREF, '11') and not W.python_topic_errors(PALT, '11'), 'proyek: solusi acuan dan bentuk setara subset W11')
    check(not W.input_prompt_errors(PREF), 'proyek: input() tanpa prompt')
    # waktu jalan solusi acuan di CPython desktop (catatan perencanaan; bukan pengukuran Android)
    t0 = time.perf_counter(); [run(PREF, c['stdin']) for c in coded]; dt = (time.perf_counter() - t0) / len(coded) * 1000
    TIMING['ms'] = round(dt)   # informasi saja (dicetak gen_w11); bukan asersi dan tidak ditulis ke berkas (W11-F03: keluaran deterministik)
    batas = {c['test_index']: c['expected_stdout'] for c in coded}
    check('kategori: C' in batas[2] and 'kategori: B' in batas[3], 'proyek: test batas 74/75 (D-33 A.3) — 74 → C, 75 → B')
    check(all(W.python_check_result(PALT, c) == 'PASS' for c in coded), 'proyek: bentuk setara (validasi bersarang, rentang berantai, status bersarang) lulus semua test')
    for nm, cd in NEGS:
        fails = {c['id'][-3:]: W.python_check_result(cd, c) for c in coded if W.python_check_result(cd, c) != 'PASS'}
        check(cd != PREF and fails, f'proyek: contoh negatif "{nm}" gagal ≥ 1 test {fails}')
        NEGF[nm] = fails
    check(NEGF['tanpa pemeriksaan panjang sebelum int() (solusi acuan versi 1.0)'] == {'c05': 'FAIL_OUTPUT'}, f'proyek: tanpa batas panjang → c05 FAIL_OUTPUT ({NEGF["tanpa pemeriksaan panjang sebelum int() (solusi acuan versi 1.0)"]})')
    check(NEGF['tanpa isdigit sebelum int() (nilai tidak divalidasi)'] == {'c09': 'FAIL_ERROR'}, 'proyek: tanpa isdigit → c09 FAIL_ERROR (ValueError)')
    check(NEGF['urutan operand and ditukar (int() dihitung sebelum isdigit())'] == {'c09': 'FAIL_ERROR'}, 'proyek: operand and ditukar → c09 FAIL_ERROR (bukti hubung-singkat)')
    check(err_of(PREF.replace(COND, SWAP), PTESTS[8][0]) == 'ValueError', 'proyek: model operand ditukar → ValueError')
    check(out(F2_CODE)[1] == 'True' and out('print((not 74) >= 75 and 90 >= 80)\n')[1] == 'False', 'proyek F2 = True; model "not dulu pada 74" = False')
    check(out(F3_CODE, ['75'])[1] == 'C' and out(F3_CODE.replace('n > 75', 'n >= 75'), ['75'])[1] == 'B', 'proyek F3 = C (75 > 75 False); model >= memberi B')
    K4 = [('comp-w11-validate-01', 'Mengapa kondisi validasi ditulis `nilai_teks.isdigit() and len(nilai_teks) <= 3 and int(nilai_teks) <= 100`, dengan `int()` di operand paling kanan?',
           {'a': 'Karena `and` selalu menghitung semua operand, jadi urutannya hanya soal gaya', 'b': 'Karena `isdigit()` harus ditulis sebelum perbandingan apa pun',
            'c': 'Karena `and` menghitung operand dari kiri dan berhenti pada operand pertama yang False, sehingga `int()` tidak dijalankan untuk teks seperti `8O` atau teks digit yang terlalu panjang (tidak ada ValueError)',
            'd': 'Karena `isdigit()` mengubah teks menjadi bilangan sebelum dibandingkan'}, 'c', 'Evaluasi hubung-singkat: operand berikutnya pada `and` tidak dihitung setelah ada operand yang False (pelajaran 2 dan 4).'),
          ('comp-w11-elif-01', 'Mengapa kategori diperiksa mulai dari `nilai >= 85`, lalu `>= 75`, lalu `>= 60`?',
           {'a': 'Karena Python menjalankan cabang pertama yang kondisinya True; bila `>= 60` diperiksa lebih dulu, nilai 90 juga menjadi C', 'b': 'Karena Python mengurutkan kondisi dari yang terbesar secara otomatis',
            'c': 'Karena `elif` hanya boleh memakai bilangan yang makin kecil', 'd': 'Karena urutan kondisi tidak memengaruhi hasil; urutan itu hanya kebiasaan'}, 'a', 'Rantai if–elif diperiksa dari atas; cabang pertama yang True dijalankan (pelajaran 3).'),
          ('comp-w11-logic-01', 'Status LULUS memakai `nilai >= 75 and hadir >= 80`. Mengapa `and`, bukan `or`?',
           {'a': 'Karena `or` tidak boleh dipakai di dalam `if`', 'b': 'Karena `and` dihitung lebih cepat daripada `or`', 'c': 'Karena `or` menghasilkan bilangan, bukan `True`/`False`',
            'd': 'Karena lulus menuntut kedua syarat terpenuhi; dengan `or`, nilai 85 dengan kehadiran 79 ikut LULUS'}, 'd', '`and` True hanya bila kedua operand True (pelajaran 2).'),
          ('comp-w11-compare-01', 'Mengapa batas kategori B ditulis `nilai >= 75`, bukan `nilai > 75`?',
           {'a': 'Karena `>` tidak boleh dipakai untuk bilangan bulat', 'b': 'Karena nilai tepat 75 termasuk kategori B; dengan `> 75`, nilai 75 menjadi C',
            'c': 'Karena `>=` lebih cepat dihitung daripada `>`', 'd': 'Karena untuk bilangan bulat `> 75` sama dengan `>= 75`'}, 'b', '`>=` mencakup sama dengan; `>` tidak (pelajaran 1).'),
          ('comp-w11-elif-01', 'Mengapa kondisi `nilai < 75 and hadir < 80` diperiksa paling awal dalam rantai catatan?',
           {'a': 'Karena kondisi dengan `and` wajib ditulis pertama', 'b': 'Karena kondisi itu paling sering bernilai True',
            'c': 'Karena bila `nilai < 75` diperiksa lebih dulu, siswa yang nilai dan kehadirannya sama-sama kurang hanya mendapat catatan `nilai kurang`',
            'd': 'Karena Python memeriksa `elif` dari bawah ke atas'}, 'c', 'Kondisi yang lebih khusus ditulis sebelum kondisi yang lebih umum (pelajaran 3).')]
    items = [{'id': f'mod-w11.project.K4.q{i}', 'lo': lo, 'stem': st, 'options': op, 'key': k, 'points': 2, 'feedback': fb} for i, (lo, st, op, k, fb) in enumerate(K4, 1)]
    rb = {'component': 'mod-w11.project', 'content_version': '3.0', 'max_points': 100, 'project_kind': 'python',
          'reference_solution': PREF, 'equivalent_solution_example': PALT, 'negative_examples': [{'name': nm, 'code': cd} for nm, cd in NEGS],
          'constants': {'key': {'F2': 'True', 'F3': 'C'}, 'F2_code': F2_CODE, 'F3_code': F3_CODE, 'F3_input': '75', 'program_tests_t_ms_total': sum(c['t_ms'] for c in coded)},
          'field_rules': {
              'program': 'P1 = isi program Python (berkas `program.py`); dinilai lewat test I/O (KA-02); kode kosong → setiap test FAIL_ERROR',
              'text_readable': ('F2: nilai Boolean; dibaca setelah membuang spasi tepi dan satu pasang tanda kutip pembuka/penutup bila ada, tanpa membedakan huruf besar/kecil '
                                '(`True`, `true`, `"True"` dibaca sebagai True). F3: teks keluaran; dibaca setelah membuang spasi tepi dan satu pasang tanda kutip pembuka/penutup bila ada (`C`, `"C"` dibaca sebagai C)'),
              'text_strict': 'K3 (bentuk, bukan nilai): F2 ditulis persis seperti keluaran Python (`True` atau `False`, huruf awal besar, tanpa tanda kutip); F3 ditulis tanpa tanda kutip',
              'validity': 'Isian kosong/tidak terbaca (F2 selain True/False) → INVALID_ANSWER untuk isian itu saja; pemeriksaan yang depends_on isian itu bernilai 0; isian lain tetap dinilai. Kegagalan aplikasi/konten → EVALUATION_ERROR (D-24 IE-2), bukan skor 0',
              'value_compare': 'F2 dan F3 dibandingkan dengan kunci konstanta (bukan dengan program pelajar); F3 membedakan huruf besar/kecil seperti keluaran Python; program dinilai test I/O (kredit independen MR-2)',
              'dependency_rule': 'MR-2: pemeriksaan bernilai 0 bila isian yang dibutuhkannya kosong atau tidak terbaca; tanpa gerbang nol global. Formulir tanpa isian sama sekali = 0 untuk K1–K3 (MR-6)'},
          'mr_a_mapping': 'K1 kebenaran nilai (sepuluh test I/O + F2 + F3); K2 isian ada dan terbaca; K3 bentuk ketat F2/F3; K4 penjelasan proyek (K-A, 5 × CE-S1, P = 2). Test I/O membandingkan keluaran persis (KA-02.3); pemeriksaan struktur kode tidak dipakai (D-33 CR-2)',
          'criteria': {
              'K1': {'name': 'Kebenaran fungsional', 'points': 60, 'checks': coded + [
                  {'id': 'mod-w11.project.K1.c11', 'rule': 'F2 = True (setelah text_readable)', 'depends_on': ['F2 terbaca'], 'points': 5},
                  {'id': 'mod-w11.project.K1.c12', 'rule': 'F3 = C (setelah text_readable; huruf besar)', 'depends_on': ['F3 terbaca'], 'points': 5}]},
              'K2': {'name': 'Kelengkapan deliverable', 'points': 20, 'checks': [
                  {'id': 'mod-w11.project.K2.c01', 'rule': 'P1 tidak kosong (memuat minimal satu baris selain komentar)', 'depends_on': ['P1'], 'points': 6},
                  {'id': 'mod-w11.project.K2.c02', 'rule': 'F2 terbaca menurut text_readable', 'depends_on': ['F2'], 'points': 7},
                  {'id': 'mod-w11.project.K2.c03', 'rule': 'F3 terbaca menurut text_readable', 'depends_on': ['F3'], 'points': 7}]},
              'K3': {'name': 'Struktur dan format', 'points': 10, 'checks': [
                  {'id': 'mod-w11.project.K3.c01', 'rule': 'F2 terbaca DAN text_strict (`True`/`False` persis, tanpa tanda kutip)', 'depends_on': ['F2'], 'points': 5},
                  {'id': 'mod-w11.project.K3.c02', 'rule': 'F3 terbaca DAN text_strict (tanpa tanda kutip)', 'depends_on': ['F3'], 'points': 5}]},
              'K4': {'name': 'Penjelasan proyek (komposisi K-A, 5 × CE-S1, P = 2)', 'points': 10,
                     'note': 'Soal tentang tugas proyek ini; terpisah dari komponen Concept explanation W11 (D-33 A.2a). Posisi kunci: c, a, d, b, c', 'items': items}},
          'point_check': 'K1 10×5 + 5 + 5 = 60; K2 6 + 7 + 7 = 20; K3 5 + 5 = 10; K4 5×2 = 10; total 100'}
    rb['solution_analysis'] = {
        'program': 'Solusi acuan menghasilkan sepuluh keluaran test (CPython desktop 3.10–3.13). Test memvariasikan batas setiap kategori (85/84, 75/74, 60/59), batas kehadiran (80/79), keempat catatan, spasi tepi, dan tiga jenis nilai tidak valid (huruf, di atas 100, dan nol di depan yang melebihi panjang domain 1–3 digit). Batas 84 ada di test terlihat; test 5 (`0085`) membedakan solusi tanpa pemeriksaan panjang (W11-F05 batch 2)',
        'validation': ('Validasi otomatis sebelum konversi (KA-08.4): `isdigit()` lalu `len(nilai_teks) <= 3` di kiri `and`, sehingga `int()` tidak dijalankan untuk teks bukan angka '
                       'atau teks digit yang lebih panjang dari domain nilai (hubung-singkat). Pemeriksaan panjang diperlukan karena CPython yang diuji menolak teks digit lebih dari 4300 '
                       'digit dengan ValueError (W11-F05). Kehadiran dijamin domain bilangan bulat 1–3 digit, sehingga dikonversi tanpa pemeriksaan'),
        'equivalent_forms': 'Bentuk setara yang lulus semua test: validasi bersarang (`if teks.isdigit() and len(teks) <= 3:` lalu `if n <= 100:`), rentang berantai (`75 <= n <= 84`), status bersarang, dan negasi `not n >= 75`',
        't_ms': ('10 test × 300 ms = 3.000 ms (batas D-24/D-35). Waktu jalan solusi acuan di CPython desktop dicetak generator sebagai informasi, bukan asersi dan bukan '
                 'pengukuran runtime Android (O-04 NOT VERIFIED)'),
        'reference_strict': {'F2': 'True', 'F3': 'C'}}
    return rb, coded

TIMING = {}; NEGF = {}

# ---- W11-F05: test panjang NON-GRADED (0 poin; bukan bagian kriteria K1–K4; tidak memakai anggaran t_ms). Keluaran ditulis tangan.
from lab import LONG, expand, NG_STATUS, NG_NOTATION
_A = 'nama: Uji\nkategori: A\nstatus: LULUS\ncatatan: -'; _X = 'nama: Uji\nnilai tidak valid'
_D = 'nama: Uji\nkategori: D\nstatus: TIDAK LULUS\ncatatan: nilai kurang'
PNG = [('100', 'nilai tepat 3 digit dan tepat batas atas, sah', _A), ('085', 'nol di depan, total 3 karakter, sah (85)', _A),
       ('0085', 'nol di depan, total 4 karakter, melewati batas panjang', _X), ('1000', 'nilai 4 digit', _X),
       ('999', 'nilai 3 digit tetapi di atas 100', _X), (LONG('', '9', 5000), '5000 digit 9 (tanpa pemeriksaan panjang: ValueError di int())', _X),
       (LONG('', '0', 5000, '75'), '5000 nol di depan lalu 75 (nol di depan ikut dihitung batas int())', _X), ('', 'nilai kosong', _X),
       ('   ', 'nilai hanya spasi (kosong setelah strip)', _X), (' 7 ', 'nilai satu digit berspasi di tepi, sah', _D),
       ('-5', 'tanda minus (bukan digit)', _X), ('0', 'nilai minimum, sah', _D), ('7 5', 'spasi di tengah (bukan digit)', _X)]

def verify_length_boundaries():
    """Bukti W11-F05: solusi acuan dan bentuk setara benar pada batas panjang; solusi acuan 1.0 (tanpa len) ValueError pada digit panjang."""
    nolen = PREF.replace(COND, 'nilai_teks.isdigit() and int(nilai_teks) <= 100')
    check(nolen != PREF, 'proyek: model tanpa pemeriksaan panjang (= solusi acuan 1.0) dibentuk')
    graded = [dict(kind='python_io', stdin=s, expected_stdout=out(PREF, s)[1], t_ms=300) for s, _, _ in PTESTS]
    gres = {f'c{i:02d}': W.python_check_result(nolen, c) for i, c in enumerate(graded, 1)}
    check({k: r for k, r in gres.items() if r != 'PASS'} == {'c05': 'FAIL_OUTPUT'}, f'proyek: model tanpa pemeriksaan panjang gagal test bernilai c05 {gres}')
    tests, res = [], {}
    for i, (nilai, case, exp) in enumerate(PNG, 1):
        tid = f'L{i:02d}'; stdin = ['Uji', expand(nilai), '90']
        check(all(s.isascii() for s in stdin), f'proyek {tid}: stdin ASCII')
        for nm, code in (('acuan', PREF), ('bentuk setara', PALT)):
            st, o, err = out(code, stdin); check(st == 'OK' and o == exp, f'proyek {tid} {nm}: keluaran = tulisan tangan ({case})')
        res[tid] = W.python_check_result(nolen, dict(kind='python_io', stdin=stdin, expected_stdout=exp, t_ms=300))
        tests.append({'id': tid, 'case': case, 'stdin': ['Uji', nilai, '90'], 'expected_stdout': exp})
    errs = sorted(k for k, r in res.items() if r == 'FAIL_ERROR'); outs = sorted(k for k, r in res.items() if r == 'FAIL_OUTPUT')
    check(errs == ['L06', 'L07'] and outs == ['L03'], f'proyek: tanpa pemeriksaan panjang → FAIL_ERROR {errs}, FAIL_OUTPUT {outs}')
    check(err_of(nolen, ['Uji', '9' * 5000, '90']) == 'ValueError', 'proyek: solusi acuan 1.0 → ValueError untuk 5000 digit')
    return {'status': NG_STATUS.replace('bukan bagian checks', 'bukan bagian kriteria K1–K4'), 'stdin_notation': NG_NOTATION, 'tests': tests,
            'without_length_check': {'name': 'tanpa pemeriksaan panjang (len) sebelum int() — solusi acuan versi 1.0', 'code': nolen,
                                     'graded_result': 'FAIL_OUTPUT pada test bernilai c05 (`0085` diterima sebagai 85); PASS pada sembilan test lain. Model ini juga tercantum di negative_examples (W11-F05 batch 2)',
                                     'nongraded_result': f'FAIL_ERROR (ValueError) pada {", ".join(errs)}; FAIL_OUTPUT pada {", ".join(outs)} (`0085` diterima sebagai 85)'}}

def read_f2(s):
    if s is None: return None
    t = str(s).strip()
    if len(t) >= 2 and t[0] == t[-1] and t[0] in '"\'': t = t[1:-1].strip()
    return t.lower() if t.lower() in ('true', 'false') else None

def read_f3(s):
    if s is None: return None
    t = str(s).strip()
    if len(t) >= 2 and t[0] == t[-1] and t[0] in '"\'': t = t[1:-1].strip()
    return t or None

def evaluate(rb, sub):
    crit = rb['criteria']; K = {'K1': 0, 'K2': 0, 'K3': 0, 'K4': 0}
    for c in crit['K1']['checks']:
        if c.get('kind') == 'python_io' and W.python_check_result(sub['P1'] or '', c) == 'PASS': K['K1'] += c['points']
    f2, f3 = read_f2(sub['F2']), read_f3(sub['F3'])
    K['K1'] += 5 if f2 == 'true' else 0
    K['K1'] += 5 if f3 == 'C' else 0
    nonempty = any(l.strip() and not l.strip().startswith('#') for l in (sub['P1'] or '').splitlines())
    K['K2'] += 6 if nonempty else 0; K['K2'] += 7 if f2 is not None else 0; K['K2'] += 7 if f3 is not None else 0
    K['K3'] += 5 if (f2 is not None and str(sub['F2']).strip() in ('True', 'False')) else 0
    K['K3'] += 5 if (f3 is not None and str(sub['F3']).strip() == f3) else 0
    for q in crit['K4']['items']:
        if sub.get('K4', {}).get(q['id'][-2:]) == q['key']: K['K4'] += q['points']
    return K

def reviewer_examples(rb):
    full = {'q1': 'c', 'q2': 'a', 'q3': 'd', 'q4': 'b', 'q5': 'c'}
    neg = {n['name']: n['code'] for n in rb['negative_examples']}
    base = lambda p, f2='True', f3='C', k4=full: {'P1': p, 'F2': f2, 'F3': f3, 'K4': k4}
    EX = [('E01', 'Isian acuan', base(PREF), (60, 20, 10, 10)),
          ('E02', 'Tanpa isdigit sebelum int()', base(neg['tanpa isdigit sebelum int() (nilai tidak divalidasi)']), (55, 20, 10, 10)),
          ('E03', 'Operand and ditukar (int() lebih dulu)', base(neg['urutan operand and ditukar (int() dihitung sebelum isdigit())']), (55, 20, 10, 10)),
          ('E04', 'Tanpa batas atas 100', base(neg['tanpa batas atas 100']), (55, 20, 10, 10)),
          ('E05', 'Urutan kategori dari ambang terkecil', base(neg['urutan kategori dari ambang terkecil (>= 60 diperiksa lebih dulu)']), (40, 20, 10, 10)),
          ('E06', 'Status memakai or', base(neg['status memakai or, bukan and']), (45, 20, 10, 10)),
          ('E07', 'Bentuk setara (bersarang, rentang berantai)', base(PALT), (60, 20, 10, 10)),
          ('E08', 'F2 = `true` (huruf kecil)', base(PREF, f2='true'), (60, 20, 5, 10)),
          ('E09', 'F2 = `False`', base(PREF, f2='False'), (55, 20, 10, 10)),
          ('E10', 'F3 = `"C"` (bertanda kutip)', base(PREF, f3='"C"'), (60, 20, 5, 10)),
          ('E11', 'F3 = `B`', base(PREF, f3='B'), (55, 20, 10, 10)),
          ('E12', 'Program memakai prompt di input()', base(PREF.replace('nama = input().strip()', 'nama = input("Nama: ").strip()')), (10, 20, 10, 10)),
          ('E13', 'Program kosong, isian lain benar', base(''), (10, 14, 10, 10)),
          ('E14', 'Semua isian kosong', {'P1': '', 'F2': '', 'F3': '', 'K4': {}}, (0, 0, 0, 0)),
          ('E15', 'K4 dua jawaban salah', base(PREF, k4=dict(full, q1='a', q4='d')), (60, 20, 10, 6)),
          ('E16', 'Tanpa pemeriksaan panjang (solusi acuan 1.0)', base(neg['tanpa pemeriksaan panjang sebelum int() (solusi acuan versi 1.0)']), (55, 20, 10, 10))]
    rows = []
    for eid, case, sub, want in EX:
        K = evaluate(rb, sub); got = (K['K1'], K['K2'], K['K3'], K['K4'])
        check(got == want, f'proyek {eid}: dihitung {got} = harapan tangan {want}')
        rows.append({'id': eid, 'case': case, 'K1': got[0], 'K2': got[1], 'K3': got[2], 'K4': got[3], 'total': sum(got)})
    return rows
