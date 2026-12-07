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

REJECTED = {}       # versi → alasan interpreter ditolak
CONFIG_ERRORS = []  # W12-H04: kesalahan konfigurasi (bukan NOT RUN): membuat setiap skrip lintas versi FAIL
PROBE = 'import sys, json; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))'
def probe(p):
    """Baca identitas interpreter dari dalam dirinya. Kembalikan ((impl, versi_lengkap, 'X.Y'), None) atau (None, alasan)."""
    try:
        r = subprocess.run([p, '-I', '-c', PROBE], capture_output=True, text=True, timeout=10)
    except Exception as e:
        return None, f'{p}: tidak dapat dijalankan ({type(e).__name__})'
    if r.returncode != 0: return None, f'{p}: probe keluar dengan kode {r.returncode}'
    bad = (None, f'{p}: keluaran probe tidak sah {r.stdout.strip()[:60]!r}')
    lines = r.stdout.strip().splitlines()
    if not lines: return bad
    try:
        data = json.loads(lines[-1])
    except ValueError:
        return bad
    # W12-N10/N10-R: pemeriksaan EKSPLISIT (bukan assert, yang dinonaktifkan `python -O`): [impl, [major, minor, micro]] dengan
    # impl teks tidak kosong dan setiap komponen versi int SEBENARNYA (bool adalah subkelas int: True/False ditolak) dan ≥ 0
    if not valid_identity(data): return bad
    impl, ver = data
    return (impl, '.'.join(str(x) for x in ver), f'{ver[0]}.{ver[1]}'), None
def valid_identity(data):
    """True hanya untuk [impl: str tidak kosong, [int ≥ 0, int ≥ 0, int ≥ 0]] (tipe persis; bool ditolak). Tanpa assert."""
    if type(data) is not list or len(data) != 2: return False
    impl, ver = data
    if type(impl) is not str or not impl: return False
    if type(ver) is not list or len(ver) != 3: return False
    for x in ver:
        if type(x) is not int or x < 0: return False
    return True
def discover():
    """W12-N01/H04: hanya CPython 3.10–3.13 (WANTED). Konfigurasi W12_PYTHONS yang rusak, di luar daftar, ganda, atau menunjuk
    interpreter yang identitasnya tidak sesuai dicatat di CONFIG_ERRORS (FAIL), tidak diabaikan diam-diam. Kandidat dari PATH
    yang identitasnya tidak sesuai juga CONFIG_ERRORS (nama pythonX.Y yang menyesatkan)."""
    found = {}
    env = (os.environ.get('W12_PYTHONS') or os.environ.get('W11_PYTHONS') or '').strip()
    if env:
        # W12-N10: konfigurasi eksplisit yang tidak kosong tidak boleh memuat entri kosong (',,', koma di awal/akhir): itu
        # kesalahan konfigurasi (FAIL), bukan interpreter tidak tersedia. Variabel kosong/hanya spasi = tidak dikonfigurasi.
        for part in env.split(','):
            part = part.strip()
            if not part: CONFIG_ERRORS.append(f'entri konfigurasi kosong di W12_PYTHONS {env!r}'); continue
            if part.count('=') != 1 or not all(x.strip() for x in part.split('=')):
                CONFIG_ERRORS.append(f'entri konfigurasi rusak {part!r}'); continue
            v, p = (x.strip() for x in part.split('='))
            if v not in WANTED: CONFIG_ERRORS.append(f'versi di luar daftar {v!r} (diminta {", ".join(WANTED)})'); continue
            if v in found: CONFIG_ERRORS.append(f'versi {v} dikonfigurasi ganda'); continue
            found[v] = p
    for v in WANTED:
        if v not in found:
            p = shutil.which(f'python{v}')
            if p: found[v] = p
    ok = {}
    for v in WANTED:
        if v not in found: continue
        p = found[v]; ident, err = probe(p)
        if err: REJECTED[v] = err
        elif ident[0] != 'cpython' or ident[2] != v: REJECTED[v] = f'{p}: implementasi {ident[0]} {ident[1]} (diminta CPython {v})'
        else: ok[v] = (p, ident[1]); continue
        CONFIG_ERRORS.append(f'CPython {v}: {REJECTED[v]}')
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
    if CONFIG_ERRORS:   # W12-H04: konfigurasi salah = FAIL (bukan NOT RUN), sebelum pemeriksaan apa pun
        for e in CONFIG_ERRORS: print(f'  KESALAHAN KONFIGURASI: {e}')
        print('@@STATUS ' + ' '.join(f'{v}=NOT_RUN' for v in WANTED) + ' lain=FAIL'); sys.exit(1)
    if not PYS:
        print('@@STATUS ' + ' '.join(f'{v}=NOT_RUN' for v in WANTED)); sys.exit(2)

# W12-R03: status per versi yang konsisten untuk semua skrip lintas versi.
#   exit 0 = keempat versi PASS; 1 = ada FAIL (di versi mana pun, atau pemeriksaan tanpa versi); 2 = tidak ada interpreter;
#   3 = semua versi yang tersedia PASS tetapi ≥ 1 versi NOT RUN (cakupan tidak lengkap, BUKAN PASS).
EXIT_PARTIAL = 3
def finish(counts, fails, other_fails=0, label='pemeriksaan'):
    """counts/fails: {versi: banyak pemeriksaan / gagal}. Cetak status per versi dan baris mesin @@STATUS, lalu keluar."""
    # W12-H04: hitungan untuk versi yang tidak dijalankan atau tidak dikenal = status tidak konsisten → FAIL
    bad = sorted(set(counts) - set(PYS)) + sorted(set(fails) - set(PYS))
    if bad: print(f'  STATUS TIDAK KONSISTEN: hitungan untuk versi yang tidak dijalankan {bad}'); other_fails += 1
    if CONFIG_ERRORS: other_fails += len(CONFIG_ERRORS)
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
