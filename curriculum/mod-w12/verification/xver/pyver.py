"""Bantuan lintas versi CPython untuk verifikasi W12 (disalin dari W11) (dapat diulang dari checkout repository).

Interpreter dicari dari variabel lingkungan W12_PYTHONS (atau W11_PYTHONS) (mis. "3.10=/opt/py310/bin/python3,3.11=/usr/bin/python3.11"),
lalu dari PATH (python3.10, python3.11, python3.12, python3.13). Versi yang tidak ditemukan dilaporkan NOT RUN, bukan
PASS. Program pelajar dijalankan di proses terpisah (`-I`, berkas sementara di luar repository); tidak ada berkas
repository yang ditulis."""
import os, sys, json, shutil, subprocess, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(os.path.dirname(HERE))                      # curriculum/mod-w12
ROOT = os.path.dirname(os.path.dirname(MOD))                      # akar repository
WANTED = ['3.10', '3.11', '3.12', '3.13']

REJECTED = {}
def discover():
    found = {}
    env = (os.environ.get('W12_PYTHONS') or os.environ.get('W11_PYTHONS') or '').strip()
    if env:
        for part in env.split(','):
            if '=' in part:
                v, p = part.split('=', 1); found[v.strip()] = p.strip()
    for v in WANTED:
        if v not in found:
            p = shutil.which(f'python{v}')
            if p: found[v] = p
    ok = {}
    for v, p in sorted(found.items()):
        if v not in WANTED: REJECTED[v] = f'{p}: versi {v} tidak diminta'; continue
        # W12-N01: identitas diperiksa dari dalam interpreter: implementasi harus CPython dan major.minor sama persis
        try:
            r = subprocess.run([p, '-I', '-c', 'import sys, json; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))'],
                               capture_output=True, text=True, timeout=10)
            impl, ver = json.loads(r.stdout.strip().splitlines()[-1])
            full = '.'.join(str(x) for x in ver)
            if r.returncode == 0 and impl == 'cpython' and f'{ver[0]}.{ver[1]}' == v: ok[v] = (p, full)
            else: REJECTED[v] = f'{p}: implementasi {impl} {full} (diminta CPython {v})'
        except Exception as e:
            REJECTED[v] = f'{p}: identitas tidak dapat dibaca ({type(e).__name__})'
    return ok

_FOUND = discover()
PYS = {v: p for v, (p, _) in _FOUND.items()}
FULL = {v: full for v, (_, full) in _FOUND.items()}

def report_versions():
    for v in WANTED:
        print(f'  CPython {v}: ' + (f'DIPAKAI ({FULL[v]}, {PYS[v]})' if v in PYS else 'NOT RUN (interpreter tidak ditemukan' + (f'; ditolak: {REJECTED[v]}' if v in REJECTED else '') + ')'))
    if not PYS: print('  Tidak ada interpreter yang ditemukan: semua pemeriksaan lintas versi NOT RUN')

def require():
    """Cetak interpreter yang dipakai; keluar dengan kode 2 (NOT RUN, bukan PASS) bila tidak ada satu pun."""
    print('Interpreter:'); report_versions()
    if not PYS:
        print('@@STATUS ' + ' '.join(f'{v}=NOT_RUN' for v in WANTED)); sys.exit(2)

# W12-R03: status per versi yang konsisten untuk semua skrip lintas versi.
#   exit 0 = keempat versi PASS; 1 = ada FAIL (di versi mana pun, atau pemeriksaan tanpa versi); 2 = tidak ada interpreter;
#   3 = semua versi yang tersedia PASS tetapi ≥ 1 versi NOT RUN (cakupan tidak lengkap, BUKAN PASS).
EXIT_PARTIAL = 3
def finish(counts, fails, other_fails=0, label='pemeriksaan'):
    """counts/fails: {versi: banyak pemeriksaan / gagal}. Cetak status per versi dan baris mesin @@STATUS, lalu keluar."""
    st = {}
    for v in WANTED:
        if v not in PYS: st[v] = 'NOT_RUN'
        elif fails.get(v, 0): st[v] = 'FAIL'
        elif counts.get(v, 0) == 0: st[v] = 'FAIL'   # interpreter ada tetapi tidak ada pemeriksaan yang dijalankan
        else: st[v] = 'PASS'
    print('STATUS PER VERSI:')
    for v in WANTED:
        extra = f' ({counts.get(v, 0)} {label}, {fails.get(v, 0)} gagal)' if v in PYS else ' (interpreter tidak ditemukan; tidak dihitung sebagai PASS)'
        print(f'  CPython {v} {FULL.get(v, "")}: {st[v].replace("_", " ")}{extra}')
    if other_fails: print(f'  pemeriksaan tanpa versi: {other_fails} gagal')
    print('@@STATUS ' + ' '.join(f'{v}={st[v]}' for v in WANTED) + (f' lain=FAIL' if other_fails else ''))
    total = sum(counts.values()); nf = sum(fails.values()) + other_fails
    print(f'TOTAL {total} {label} pada {len(PYS)} versi, {nf} gagal')
    if nf or 'FAIL' in st.values(): sys.exit(1)
    if not PYS: sys.exit(2)
    sys.exit(EXIT_PARTIAL if 'NOT_RUN' in st.values() else 0)

RUNNER = r'''
import sys, json, io, traceback
src = open(sys.argv[1], encoding="utf-8").read(); lines = json.load(open(sys.argv[2], encoding="utf-8"))
sys.stdin = io.StringIO("".join(l + "\n" for l in lines)); out = io.StringIO(); real = sys.stdout; sys.stdout = out
res = {"type": None, "line": None}
try:
    code = compile(src, "program.py", "exec"); exec(code, {"__name__": "__main__"})
except SyntaxError as e:
    res = {"type": type(e).__name__, "line": e.lineno}
except Exception as e:
    tb = traceback.extract_tb(e.__traceback__); ln = [f.lineno for f in tb if f.filename == "program.py"]
    res = {"type": type(e).__name__, "line": ln[-1] if ln else None}
sys.stdout = real; res["out"] = out.getvalue(); print(json.dumps(res))
'''

def norm(s):
    ls = [l.rstrip(' \t') for l in s.replace('\r\n', '\n').split('\n')]
    while ls and ls[-1] == '': ls.pop()
    return '\n'.join(ls)

def run(py, code, stdin):
    """Jalankan `code` dengan stdin (daftar baris) di interpreter `py`; kembalikan {'type','line','out'}."""
    with tempfile.TemporaryDirectory() as d:
        pf, rf, sf = os.path.join(d, 'program.py'), os.path.join(d, 'runner.py'), os.path.join(d, 'stdin.json')
        open(pf, 'w', encoding='utf-8').write(code); open(rf, 'w', encoding='utf-8').write(RUNNER)
        json.dump(list(stdin), open(sf, 'w', encoding='utf-8'))
        try: r = subprocess.run([py, '-I', '-B', rf, pf, sf], capture_output=True, text=True, timeout=10, cwd=d)
        except subprocess.TimeoutExpired: return {'type': 'TIMEOUT', 'line': None, 'out': ''}   # program tidak berhenti (≈ FAIL_TIMEOUT)
    return json.loads(r.stdout)

def judge(res, exp):
    if exp[0] == 'out': return res['type'] is None and norm(res['out']) == exp[1]
    return res['type'] == exp[1] and res['line'] == exp[2] and norm(res['out']) == exp[3]
