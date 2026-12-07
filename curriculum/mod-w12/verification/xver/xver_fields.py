"""W12-N12/N13: red-green evaluator isian F2/F3 lintas CPython 3.10–3.13; W12-N14: instrumentasi int() untuk kunci K4.q1.

Fungsi evaluator (read_f2, read_f3, evaluate dan, untuk BARU, f2_value/score_fields) diambil dengan ast dari
w12gen/project.py di HEAD review putaran 3 (6d9a2d9, LAMA) dan dari checkout (BARU), lalu dijalankan di setiap interpreter
dengan P1 kosong dan rubric minimal (tanpa test fungsi dan tanpa K4), sehingga skor yang dihitung hanya kredit isian F2/F3:
K1 (nilai), K2 (keterbacaan), K3 (bentuk ketat). Harapan (K1, K2, K3) = FIELD_CASES yang ditulis tangan di w12gen/project.py.
  RED   (LAMA): 4301 digit (salah maupun benar dengan nol di depan) → ValueError sebelum skor; kutip tidak berpasangan/di tengah → K3 F3 penuh.
  GREEN (BARU): setiap kasus = harapan, tanpa exception.
N14: nilai_valid acuan (PREF di w12gen/project.py) dijalankan dengan int() bayangan yang menghitung pemanggilan; hasil setiap
teks = N14_WANT (ditulis tangan) dan, untuk semua teks uji, int() dipanggil tepat sekali bila cek digit DAN panjang lolos, selain
itu tidak sama sekali (klaim kunci K4.q1 b); "101" dan "999" menjalankan int() lalu False (redaksi lama "tidak dijalankan untuk
teks yang tidak sah" salah).
Tanpa git atau commit 6d9a2d9: NOT RUN (exit 2)."""
import ast, json, os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, ROOT, require, finish
OLD = '6d9a2d9ae9a9b1f6053f294e906efa62b720f761'
GEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'w12gen', 'project.py')
NAMES = ('read_f2', 'f2_value', 'read_f3', 'QUOTES', 'score_fields', 'evaluate')
def extract(src):
    tree = ast.parse(src); keep = []
    for n in tree.body:
        nm = n.name if isinstance(n, ast.FunctionDef) else (n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) else None)
        if nm in NAMES: keep.append(ast.get_source_segment(src, n))
    return '\n\n'.join(keep)
def cases_of(src):
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) == 'FIELD_CASES':
            return eval(compile(ast.Expression(n.value), 'FIELD_CASES', 'eval'), {'__builtins__': {}})
    raise SystemExit('FIELD_CASES tidak ditemukan')
new_src = open(GEN, encoding='utf-8').read()
r = subprocess.run(['git', '-C', ROOT, 'show', f'{OLD}:curriculum/mod-w12/verification/w12gen/project.py'], capture_output=True, text=True)
if r.returncode:
    print(f'NOT RUN: git show {OLD[:7]} gagal'); print('@@STATUS ' + ' '.join(f'{v}=NOT_RUN' for v in ('3.10', '3.11', '3.12', '3.13'))); sys.exit(2)
OLD_SRC, NEW_SRC, CASES = extract(r.stdout), extract(new_src), cases_of(new_src)
def const_of(src, name):
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) == name:
            return eval(compile(ast.Expression(n.value), name, 'eval'), {'__builtins__': {}})
    raise SystemExit(f'{name} tidak ditemukan')
PREF, N14_WANT, N14_EXTRA, INSTR = (const_of(new_src, x) for x in ('PREF', 'N14_WANT', 'N14_EXTRA', 'INSTR'))
N14_TEXTS = list(N14_WANT) + N14_EXTRA
NV = PREF[PREF.index('def nilai_valid'):PREF.index('def rekap_nilai')]
N14_PROG = INSTR + NV + f'for t in {N14_TEXTS!r}:\n    panggil.clear()\n    r = nilai_valid(t)\n    print(len(panggil), r)\n'
CHILD = r'''
import sys, json
d = json.load(open(sys.argv[1], encoding="utf-8")); out = {}
for tag in ("old", "new"):
    ns = {}; exec(d[tag], ns); rb = {"criteria": {"K1": {"checks": []}, "K4": {"items": []}}}
    res = []
    for nm, f2, f3, want in d["cases"]:
        try:
            K = ns["evaluate"](rb, {"P1": "", "F2": f2, "F3": f3, "K4": {}}); res.append([K["K1"], K["K2"], K["K3"]])
        except Exception as e:
            res.append(type(e).__name__)
    out[tag] = res
print(json.dumps(out))
'''
if __name__ == '__main__':
    require(); counts, fails = {}, {}
    with tempfile.TemporaryDirectory() as d:
        dj, cp = os.path.join(d, 'data.json'), os.path.join(d, 'child.py')
        json.dump({'old': OLD_SRC, 'new': NEW_SRC, 'cases': CASES}, open(dj, 'w', encoding='utf-8')); open(cp, 'w', encoding='utf-8').write(CHILD)
        for ver, py in PYS.items():
            rr = subprocess.run([py, '-I', '-B', cp, dj], capture_output=True, text=True, timeout=120)
            F = lambda msg: (fails.__setitem__(ver, fails.get(ver, 0) + 1), print(f'  GAGAL [{ver}] {msg}'))
            try: res = json.loads(rr.stdout)
            except Exception: counts[ver] = counts.get(ver, 0) + 1; F(f'anak tidak menghasilkan JSON: {rr.stderr[-200:]}'); continue
            first = ver == list(PYS)[0]
            if first: print(f'  {"kasus":72} | LAMA 6d9a2d9          | BARU (K1, K2, K3) | harapan')
            for (nm, f2, f3, want), o, n in zip(CASES, res['old'], res['new']):
                counts[ver] = counts.get(ver, 0) + 1
                if n != list(want): F(f'{nm}: BARU {n} ≠ harapan {list(want)}')
                elif first: print(f'  {nm[:72]:72} | {str(o):21} | {str(n):17} | {list(want)}')
            # RED yang harus terlihat pada LAMA (bukti bahwa cacat memang ada di HEAD review)
            red = {nm: o for (nm, *_), o in zip(CASES, res['old'])}
            for nm in ('F2 4301 digit 9 (salah)', 'F2 4300 nol lalu 5 (4301 karakter, nilai benar)', 'F2 10000 nol lalu 5 (nilai benar)'):
                counts[ver] += 1
                if red[nm] != 'ValueError': F(f'RED tidak terlihat: LAMA {nm} = {red[nm]} (harapan ValueError)')
            for nm in ('F3 kutip pembuka tanpa penutup', 'F3 kutip di tengah'):
                counts[ver] += 1
                if not (isinstance(red[nm], list) and red[nm][2] == 10): F(f'RED tidak terlihat: LAMA {nm} = {red[nm]} (harapan K3 F3 penuh)')
            counts[ver] += 1
            if red['F2 4300 digit 9 (salah)'] != [5, 14, 10]: F(f'LAMA 4300 digit seharusnya masih dapat dinilai: {red["F2 4300 digit 9 (salah)"]}')
        # N14: instrumentasi int() pada nilai_valid acuan, di setiap versi
        n14 = os.path.join(d, 'n14.py'); open(n14, 'w', encoding='utf-8').write(N14_PROG)
        for ver, py in PYS.items():
            rr = subprocess.run([py, '-I', '-B', n14], capture_output=True, text=True, timeout=60)
            got = {t: (int(a), b == 'True') for t, (a, b) in zip(N14_TEXTS, (l.split() for l in rr.stdout.split('\n') if l.strip()))}
            first = ver == list(PYS)[0]
            for t, want in N14_WANT.items():
                counts[ver] = counts.get(ver, 0) + 1
                if got.get(t) != want: fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] N14 {t!r}: (int dipanggil, nilai) = {got.get(t)} ≠ {want}')
                elif first: print(f'  OK N14 {t!r}: int() dipanggil {want[0]} kali, nilai_valid → {want[1]}')
            counts[ver] += 1
            ok = rr.returncode == 0 and len(got) == len(N14_TEXTS) and all(got[t][0] == (1 if t.strip().isdigit() and len(t.strip()) <= 3 else 0) for t in N14_TEXTS)
            if not ok: fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] N14: int() dipanggil ⇔ cek digit dan panjang lolos ({len(got)}/{len(N14_TEXTS)} teks)')
            elif first: print(f'  OK N14: untuk {len(N14_TEXTS)} teks, int() dipanggil tepat sekali bila cek digit dan panjang lolos, selain itu 0 kali (kunci K4.q1 b)')
    finish(counts, fails, label='pemeriksaan')
