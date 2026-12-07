"""W12-N01: uji regresi runner run_all_w12.py dan identitas interpreter pyver.py (tanpa interpreter lintas versi).

Langkah palsu adalah proses Python kecil yang mencetak `@@STATUS` dan keluar dengan exit code tertentu; git palsu mengembalikan
SHA/status tertentu atau gagal. Setiap skenario punya exit runner yang diharapkan (0 PASS, 1 FAIL, 2 TIDAK LENGKAP).
Identitas interpreter diuji dengan "interpreter" palsu di PATH sementara. Exit skrip: 0 bila semua skenario sesuai, 1 bila tidak."""
import io, os, sys, contextlib, importlib.util, subprocess, tempfile, stat
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('run_all_w12', os.path.join(os.path.dirname(HERE), 'run_all_w12.py'))
RA = importlib.util.module_from_spec(spec); spec.loader.exec_module(RA)
PY = sys.executable
def step(rc, status=None, cross=True, extra=''):
    code = (f'print({status!r});' if status is not None else '') + extra + f'raise SystemExit({rc})'
    return ('palsu', [PY, '-c', code], cross)
ALL = lambda v: ' '.join(f'{x}={v}' for x in RA.VERSIONS)
S = lambda **kw: '@@STATUS ' + ' '.join(f'{x}={kw.get("v" + x.replace(".", ""), "PASS")}' for x in RA.VERSIONS)
SHA1, SHA2 = 'a' * 40, 'b' * 40
def git_seq(*states):
    it = iter(states)
    return lambda: next(it)
OK_GIT = lambda: git_seq((SHA1, '', None), (SHA1, '', None))
CASES = [
    ('semua PASS', [step(0, '@@STATUS ' + ALL('PASS')), step(0, cross=False)], OK_GIT(), 0),
    ('FAIL tunggal (versi 3.11)', [step(0, '@@STATUS ' + ALL('PASS')), step(1, S(v311='FAIL'))], OK_GIT(), 1),
    ('FAIL + NOT RUN (FAIL diprioritaskan)', [step(1, S(v310='NOT_RUN', v312='FAIL')), step(2, '@@STATUS ' + ALL('NOT_RUN'))], OK_GIT(), 1),
    ('tidak ada interpreter', [step(2, '@@STATUS ' + ALL('NOT_RUN')), step(0, cross=False)], OK_GIT(), 2),
    ('sebagian interpreter', [step(3, S(v310='NOT_RUN', v311='NOT_RUN'))], OK_GIT(), 2),
    ('baseline git hilang (langkah tanpa versi exit 2)', [step(2, cross=False)], OK_GIT(), 2),
    ('baseline git hilang (langkah lintas versi exit 2)', [step(2, '@@STATUS ' + ALL('NOT_RUN'))], OK_GIT(), 2),
    ('status mesin hilang', [step(0)], OK_GIT(), 1),
    ('status mesin ganda', [step(0, '@@STATUS ' + ALL('PASS'), extra=f'print({"@@STATUS " + ALL("PASS")!r});')], OK_GIT(), 1),
    ('versi hilang', [step(0, '@@STATUS 3.10=PASS 3.11=PASS 3.12=PASS')], OK_GIT(), 1),
    ('versi ganda', [step(0, '@@STATUS 3.10=PASS 3.10=PASS 3.11=PASS 3.12=PASS 3.13=PASS')], OK_GIT(), 1),
    ('versi asing', [step(0, '@@STATUS ' + ALL('PASS') + ' 3.9=PASS')], OK_GIT(), 1),
    ('nilai status tidak sah', [step(0, S(v313='OK'))], OK_GIT(), 1),
    ('exit 0 bertentangan (ada FAIL)', [step(0, S(v312='FAIL'))], OK_GIT(), 1),
    ('exit 0 bertentangan (ada NOT_RUN)', [step(0, S(v310='NOT_RUN'))], OK_GIT(), 1),
    ('exit 3 bertentangan (tanpa NOT_RUN)', [step(3, '@@STATUS ' + ALL('PASS'))], OK_GIT(), 1),
    ('exit 2 bertentangan (ada PASS)', [step(2, S(v310='NOT_RUN'))], OK_GIT(), 1),
    ('exit 1 tanpa FAIL', [step(1, '@@STATUS ' + ALL('PASS'))], OK_GIT(), 1),
    ('exit code tidak dikenal', [step(5, '@@STATUS ' + ALL('PASS'))], OK_GIT(), 1),
    ('@@STATUS pada langkah tanpa versi', [step(0, '@@STATUS ' + ALL('PASS'), cross=False)], OK_GIT(), 1),
    ('lain=FAIL tanpa versi gagal', [step(1, '@@STATUS ' + ALL('PASS') + ' lain=FAIL')], OK_GIT(), 1),
    ('git gagal sebelum', [step(0, cross=False)], git_seq((None, None, 'perintah git gagal'), (SHA1, '', None)), 1),
    ('git gagal sesudah', [step(0, cross=False)], git_seq((SHA1, '', None), (None, None, 'perintah git gagal')), 1),
    # W12-N10: sentinel @@STATUS sebagai token utuh (fail-closed untuk baris mesin cacat)
    ('N10 @@STATUS_BROKEN dengan empat PASS dan exit 0', [step(0, '@@STATUS_BROKEN ' + ALL('PASS'))], OK_GIT(), 1),
    ('N10 @@STATUS_BROKEN pada langkah tanpa versi', [step(0, '@@STATUS_BROKEN ' + ALL('PASS'), cross=False)], OK_GIT(), 1),
    ('N10 @@STATUS: (tanda baca menempel)', [step(0, '@@STATUS: ' + ALL('PASS'))], OK_GIT(), 1),
    ('N10 @@status huruf kecil', [step(0, '@@status ' + ALL('PASS'))], OK_GIT(), 1),
    ('N10 baris sah + baris cacat', [step(0, '@@STATUS ' + ALL('PASS'), extra=f'print({"@@STATUSX " + ALL("PASS")!r});')], OK_GIT(), 1),
    ('N10 teks @@STATUS di tengah baris biasa tetap bukan baris mesin', [step(0, '@@STATUS ' + ALL('PASS'), extra="print('  OK runner: @@STATUS pada langkah tanpa versi');")], OK_GIT(), 0),
    ('N10 langkah tanpa versi mencetak nama uji berisi @@STATUS di tengah baris', [step(0, cross=False, extra="print('  OK runner: @@STATUS ganda');")], OK_GIT(), 0),
    ('HEAD berubah', [step(0, cross=False)], git_seq((SHA1, '', None), (SHA2, '', None)), 1),
    ('status tree berubah', [step(0, cross=False)], git_seq((SHA1, '', None), (SHA1, ' M x\n', None)), 1),
]
def unit_git():
    """git_state: perintah gagal dan SHA tidak sah ditolak; direktori bukan repository → galat."""
    class R:
        def __init__(s, rc, out): s.returncode, s.stdout, s.stderr = rc, out, ''
    res = []
    res.append(('git_state: rev-parse gagal', RA.git_state(lambda c, **k: R(128 if 'rev-parse' in c else 0, ''))[2] is not None))
    res.append(('git_state: SHA tidak sah', RA.git_state(lambda c, **k: R(0, 'bukan-sha\n' if 'rev-parse' in c else ''))[2] is not None))
    res.append(('git_state: SHA sah', RA.git_state(lambda c, **k: R(0, SHA1 + '\n' if 'rev-parse' in c else ''))[2] is None))
    with tempfile.TemporaryDirectory() as d: res.append(('git_state: bukan repository', RA.git_state(root=d)[2] is not None))
    return res
def unit_identity():
    """pyver: 'interpreter' palsu (bukan CPython / versi salah / tidak dapat dibaca) ditolak; CPython asli diterima."""
    res = []
    with tempfile.TemporaryDirectory() as d:
        def fake(name, body):
            p = os.path.join(d, name); open(p, 'w').write('#!/bin/sh\n' + body + '\n'); os.chmod(p, os.stat(p).st_mode | stat.S_IEXEC); return p
        fake('python3.10', 'echo \'["pypy", [3, 10, 14]]\'')         # bukan CPython
        fake('python3.11', 'echo \'["cpython", [3, 12, 3]]\'')       # versi salah
        fake('python3.12', 'echo 3.12.9')                              # keluaran lama berbentuk versi saja
        os.symlink(PY, os.path.join(d, 'python3.13'))                   # interpreter asli (versi yang menjalankan skrip ini)
        env = {k: v for k, v in os.environ.items() if k not in ('W12_PYTHONS', 'W11_PYTHONS')}; env['PATH'] = d
        code = 'import sys; sys.path.insert(0, sys.argv[1]); import pyver; print(sorted(pyver.PYS)); print(sorted(pyver.REJECTED))'
        r = subprocess.run([PY, '-I', '-B', '-c', code, HERE], capture_output=True, text=True, env=env)
        lines = r.stdout.strip().splitlines()
        real = f'{sys.version_info[0]}.{sys.version_info[1]}'
        want_ok = ['3.13'] if real == '3.13' else []
        res.append((f'pyver: pypy/versi salah/keluaran lama ditolak, CPython {real} {"diterima" if want_ok else "(bukan 3.13: ditolak)"}',
                    r.returncode == 0 and len(lines) == 2 and lines[0] == str(want_ok) and all(v in lines[1] for v in ('3.10', '3.11', '3.12'))))
    return res

def unit_config():
    """W12-H04: konfigurasi interpreter tidak sah → require() exit 1 dengan '@@STATUS … lain=FAIL' (bukan NOT RUN, bukan PASS);
    konfigurasi sah → tidak ada kesalahan. Status tidak konsisten di finish() → exit 1."""
    res = []
    real = f'{sys.version_info[0]}.{sys.version_info[1]}'
    with tempfile.TemporaryDirectory() as d:
        def fake(name, body):
            p = os.path.join(d, name); open(p, 'w').write('#!/bin/sh\n' + body + '\n'); os.chmod(p, os.stat(p).st_mode | stat.S_IEXEC); return p
        pypy = fake('pypy', 'echo \'["pypy", [3, 11, 9]]\'')
        rc3 = fake('rc3', 'echo \'["cpython", [3, 12, 3]]\'; exit 3')
        junk = fake('junk', 'echo bukan-json')
        code = 'import sys; sys.path.insert(0, sys.argv[1]); import pyver; pyver.require(); print("TANPA-KESALAHAN")'
        def run_cfg(cfg, opt=()):
            env = {k: v for k, v in os.environ.items() if k not in ('W12_PYTHONS', 'W11_PYTHONS')}; env['PATH'] = d; env['W12_PYTHONS'] = cfg
            r = subprocess.run([PY, *opt, '-I', '-B', '-c', code, HERE], capture_output=True, text=True, env=env)
            return r.returncode, [l for l in r.stdout.splitlines() if l.split()[:1] == ['@@STATUS']], r.stdout
        for name, cfg in [('versi di luar daftar (3.9)', f'3.9={PY}'), ('versi ganda', f'{real}={PY},{real}={PY}'), ('entri rusak', 'abc'),
                          ('bukan CPython', f'3.11={pypy}'), ('probe exit ≠ 0', f'3.12={rc3}'), ('keluaran probe tidak sah', f'3.10={junk}'),
                          ('major.minor tidak sesuai', f'3.10={PY}' if real != '3.10' else f'3.11={PY}')]:
            rc, st, out = run_cfg(cfg)
            res.append((f'pyver H04: {name} → exit 1, lain=FAIL', rc == 1 and len(st) == 1 and st[0].endswith('lain=FAIL') and 'KESALAHAN KONFIGURASI' in out))
        # W12-N10: entri kosong dalam konfigurasi eksplisit; komponen patch bool/negatif dari probe
        mm = real.split('.')
        ptrue = fake('ptrue', f'echo \'["cpython", [{mm[0]}, {mm[1]}, true]]\'')
        pneg = fake('pneg', f'echo \'["cpython", [{mm[0]}, {mm[1]}, -1]]\'')
        pfalse = fake('pfalse', f'echo \'["cpython", [{mm[0]}, false, 0]]\'')
        for name, cfg in [('N10 entri kosong di akhir (koma)', f'{real}={PY},'), ('N10 entri kosong di awal', f',{real}={PY}'),
                          ('N10 entri kosong di tengah (,,)', f'{real}={PY},,'), ('N10 entri hanya spasi', f'{real}={PY}, ,'),
                          ('N10 probe patch boolean true', f'{real}={ptrue}'), ('N10 probe patch negatif -1', f'{real}={pneg}'),
                          ('N10 probe minor boolean false', f'{real}={pfalse}')]:
            rc, st, out = run_cfg(cfg)
            res.append((f'pyver {name} → exit 1, lain=FAIL (bukan NOT RUN)', rc == 1 and len(st) == 1 and st[0].endswith('lain=FAIL') and 'KESALAHAN KONFIGURASI' in out))
        # W12-N10-R: penolakan probe sama di mode normal dan `python -O` (validasi eksplisit, bukan assert)
        ptuple = fake('ptuple', f'echo \'["cpython", [{mm[0]}, {mm[1]}]]\''); pimpl = fake('pimpl', f'echo \'["", [{mm[0]}, {mm[1]}, 0]]\'')
        pobj = fake('pobj', f'echo \'{{"impl": "cpython"}}\''); pempty = fake('pempty', 'true')
        for mode, opt in (('normal', ()), ('-O', ('-O',)), ('-OO', ('-OO',))):
            for name, fk in (('patch boolean true', ptrue), ('patch negatif -1', pneg), ('minor boolean false', pfalse), ('versi dua komponen', ptuple),
                             ('implementasi kosong', pimpl), ('bukan list', pobj), ('keluaran kosong', pempty)):
                rc, st, out = run_cfg(f'{real}={fk}', opt)
                res.append((f'pyver N10-R [{mode}] probe {name} → exit 1, lain=FAIL', rc == 1 and len(st) == 1 and st[0].endswith('lain=FAIL') and 'KESALAHAN KONFIGURASI' in out))
            rc, st, out = run_cfg(f'{real}={PY}', opt)
            res.append((f'pyver N10-R [{mode}] interpreter asli {real} tetap diterima', rc == 0 and 'TANPA-KESALAHAN' in out))
        rc, st, out = run_cfg(f'{real}={PY}')
        res.append((f'pyver H04: konfigurasi sah ({real}) → tanpa kesalahan', rc == 0 and 'TANPA-KESALAHAN' in out))
        rc, st, out = run_cfg('   ')
        res.append(('pyver N10: W12_PYTHONS hanya spasi = tidak dikonfigurasi (PATH kosong → NOT RUN exit 2, bukan FAIL)', rc == 2 and st and st[0].split() == ['@@STATUS'] + [f'{v}=NOT_RUN' for v in RA.VERSIONS]))
    code2 = 'import sys; sys.path.insert(0, sys.argv[1]); import pyver; pyver.finish({"3.9": 3}, {})'
    r = subprocess.run([PY, '-I', '-B', '-c', code2, HERE], capture_output=True, text=True)
    res.append(('pyver H04: finish() dengan hitungan untuk versi tidak dijalankan → exit 1', r.returncode == 1 and 'STATUS TIDAK KONSISTEN' in r.stdout))
    return res

if __name__ == '__main__':
    fails = 0
    for name, steps, git, want in CASES:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): got = RA.main([], steps=steps, git=git)
        ok = got == want; fails += not ok
        print(f'  {"OK" if ok else "GAGAL"} runner: {name}: exit {got} (harapan {want})')
    units = unit_git() + unit_identity() + unit_config()
    for name, ok in units:
        fails += not ok; print(f'  {"OK" if ok else "GAGAL"} {name}')
    print(f'TOTAL {len(CASES) + len(units)} skenario, {fails} gagal'); sys.exit(1 if fails else 0)
