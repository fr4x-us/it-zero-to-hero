"""W12-N01 red-green: runner dan pyver di HEAD review d451957 (LAMA) vs checkout (BARU), pada masukan palsu yang sama.

RED (harus terlihat pada LAMA):  langkah NOT RUN → runner lama keluar 0; git gagal tidak terdeteksi; @@STATUS rusak diterima;
                                 interpreter palsu (bukan CPython / keluaran versi saja) diterima pyver lama.
GREEN (harus pada BARU):         exit 2 untuk NOT RUN, exit 1 untuk git gagal dan @@STATUS rusak, interpreter palsu ditolak.
Tanpa git atau commit d451957: NOT RUN (exit 2)."""
import io, os, sys, stat, subprocess, tempfile, contextlib, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); VER = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(VER)))
OLD = 'd45195752c71144fb757e389b01d5e976cbc7eba'; PY = sys.executable
def load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
with tempfile.TemporaryDirectory() as d:
    os.makedirs(os.path.join(d, 'verification', 'xver'))
    for rel in ('verification/run_all_w12.py', 'verification/xver/pyver.py'):
        r = subprocess.run(['git', '-C', ROOT, 'show', f'{OLD}:curriculum/mod-w12/{rel}'], capture_output=True, text=True)
        if r.returncode: print(f'NOT RUN: {OLD[:7]}:{rel} tidak tersedia'); sys.exit(2)
        open(os.path.join(d, rel), 'w', encoding='utf-8').write(r.stdout)
    old = load('ra_lama', os.path.join(d, 'verification', 'run_all_w12.py')); new = load('ra_baru', os.path.join(VER, 'run_all_w12.py'))
    def run_old(steps2, gitval):
        old.STEPS, old.GATES = steps2, []; old.git = lambda *a: gitval; buf = io.StringIO()
        with contextlib.redirect_stdout(buf): return old.main()
    def run_new(steps3, git):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): return new.main([], steps=steps3, git=git)
    sha = 'a' * 40; okgit = lambda: (lambda it=iter([(sha, '', None)] * 2): (lambda: next(it)))()
    NR = [PY, '-c', "print('@@STATUS 3.10=NOT_RUN 3.11=NOT_RUN 3.12=NOT_RUN 3.13=NOT_RUN'); raise SystemExit(2)"]
    BAD = [PY, '-c', "print('@@STATUS 3.10=PASS 3.11=PASS'); raise SystemExit(0)"]
    PASS = [PY, '-c', "print('@@STATUS 3.10=PASS 3.11=PASS 3.12=PASS 3.13=PASS'); raise SystemExit(0)"]
    rows = []
    def case(name, old_exit, new_exit, red_if, green_if):
        red, green = red_if(old_exit), green_if(new_exit); rows.append((name, old_exit, new_exit, red, green))
    case('NOT RUN (tanpa interpreter)', run_old([('x', NR)], ''), run_new([('x', NR, True)], okgit()), lambda e: e == 0, lambda e: e == 2)
    case('git gagal (lama: keluaran kosong dianggap sama)', run_old([('x', PASS)], ''), run_new([('x', PASS, True)], (lambda: (None, None, 'perintah git gagal'))), lambda e: e == 0, lambda e: e == 1)
    case('@@STATUS tidak lengkap dengan exit 0', run_old([('x', BAD)], ''), run_new([('x', BAD, True)], okgit()), lambda e: e == 0, lambda e: e == 1)
    # identitas interpreter
    fk = os.path.join(d, 'fake'); os.makedirs(fk)
    def fake(name, body):
        p = os.path.join(fk, name); open(p, 'w').write('#!/bin/sh\n' + body + '\n'); os.chmod(p, os.stat(p).st_mode | stat.S_IEXEC)
    fake('python3.12', 'echo 3.12.9'); fake('python3.11', 'echo \'["pypy", [3, 11, 9]]\'')
    env = {k: v for k, v in os.environ.items() if k not in ('W12_PYTHONS', 'W11_PYTHONS')}; env['PATH'] = fk
    code = 'import sys; sys.path.insert(0, sys.argv[1]); import pyver; print(sorted(pyver.PYS))'
    o = subprocess.run([PY, '-I', '-B', '-c', code, os.path.join(d, 'verification', 'xver')], capture_output=True, text=True, env=env).stdout.strip()
    n = subprocess.run([PY, '-I', '-B', '-c', code, HERE], capture_output=True, text=True, env=env).stdout.strip()
    rows.append(('interpreter palsu "python3.12" (mencetak 3.12.9)', o, n, "'3.12'" in o, n == '[]'))
    # H04: konfigurasi W12_PYTHONS di luar daftar dan ganda (lama: diterima diam-diam; baru: FAIL konfigurasi, exit 1)
    code2 = 'import sys; sys.path.insert(0, sys.argv[1]); import pyver; pyver.require(); print(sorted(pyver.PYS))'
    real = f'{sys.version_info[0]}.{sys.version_info[1]}'
    fake('python39', 'echo 3.9.18')   # 'interpreter' 3.9 menurut probe lama (yang hanya membaca teks versi)
    for nm, cfg in (('W12_PYTHONS versi di luar daftar 3.9', f'3.9={os.path.join(fk, "python39")}'), ('W12_PYTHONS versi ganda', f'{real}={PY},{real}={PY}')):
        kosong = os.path.join(d, 'kosong'); os.makedirs(kosong, exist_ok=True)
        e2 = dict(env, W12_PYTHONS=cfg, PATH=kosong)   # PATH tanpa interpreter palsu: hasil hanya karena konfigurasi
        ro = subprocess.run([PY, '-I', '-B', '-c', code2, os.path.join(d, 'verification', 'xver')], capture_output=True, text=True, env=e2)
        rn = subprocess.run([PY, '-I', '-B', '-c', code2, HERE], capture_output=True, text=True, env=e2)
        rows.append((nm, f'exit {ro.returncode} {ro.stdout.strip().splitlines()[-1] if ro.stdout.strip() else ""}', rn.returncode, ro.returncode == 0, rn.returncode == 1 and 'lain=FAIL' in rn.stdout))
fails = 0
for name, o, n, red, green in rows:
    ok = red and green; fails += not ok
    print(f'  {"OK" if ok else "GAGAL"} {name}: LAMA {o} ({"RED terbukti" if red else "red TIDAK terlihat"}) → BARU {n} ({"GREEN" if green else "tidak green"})')
print(f'TOTAL {len(rows)} skenario red-green, {fails} gagal'); sys.exit(1 if fails else 0)
