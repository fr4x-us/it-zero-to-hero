"""Lintas versi CPython 3.10–3.13 untuk butir bernilai W12: solusi acuan lab/proyek lulus semua test (python_io: stdout;
python_call: nilai kembali dan tipe, KA-03.2); setiap contoh negatif gagal ≥ 1 test; program teori/concept berkeluaran identik
antarversi; TF-3 ∈ accepted_answers; F2/F3 proyek."""
import sys, yaml, os, glob, json, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, require, finish
ld = lambda p: yaml.safe_load(open(f'{MOD}/{p}', encoding='utf-8'))
CALL = r'''
import json, sys
def enc(v):
    if isinstance(v, bool): return ["bool", v]
    if isinstance(v, int): return ["int", v]
    if isinstance(v, float): return ["float", repr(v)]
    if isinstance(v, str): return ["str", v]
    if isinstance(v, list): return ["list", [enc(x) for x in v]]
    if isinstance(v, dict): return ["dict", [[enc(k), enc(x)] for k, x in v.items()]]
    if v is None: return ["none", None]
    return ["other", type(v).__name__]
src = open(sys.argv[1], encoding="utf-8").read(); spec = json.load(open(sys.argv[2], encoding="utf-8"))
ns = {"__name__": "kurikulum"}
exec(compile(src, "solusi.py", "exec"), ns)
r = ns[spec["function"]](*spec["args"])
sys.stdout = sys.__stdout__
print("\n@@HASIL@@" + json.dumps(enc(r)))
'''
def enc(v):
    if isinstance(v, bool): return ['bool', v]
    if isinstance(v, int): return ['int', v]
    if isinstance(v, str): return ['str', v]
    if isinstance(v, list): return ['list', [enc(x) for x in v]]
    if isinstance(v, dict): return ['dict', [[enc(k), enc(x)] for k, x in v.items()]]
    return ['other', type(v).__name__]
def call(py, code, fn, args):
    with tempfile.TemporaryDirectory() as d:
        open(f'{d}/s.py', 'w', encoding='utf-8').write(code); open(f'{d}/h.py', 'w', encoding='utf-8').write(CALL)
        json.dump({'function': fn, 'args': args}, open(f'{d}/a.json', 'w', encoding='utf-8'))
        try: p = subprocess.run([py, '-I', '-B', f'{d}/h.py', f'{d}/s.py', f'{d}/a.json'], capture_output=True, text=True, timeout=20, cwd=d)
        except subprocess.TimeoutExpired: return None
    if p.returncode or '@@HASIL@@' not in p.stdout: return None
    return json.loads(p.stdout.rsplit('@@HASIL@@', 1)[1])
def passes(py, code, c):
    if c['kind'] == 'python_io':
        r = run(py, code, c['stdin']); return r['type'] is None and norm(r['out']) == norm(c['expected_stdout'])
    return call(py, code, c['function'], c['args']) == enc(c['expected_return'])

def main():
    require()
    units = []   # (label, acuan, negatif, checks)
    for a in ('act-01', 'act-02', 'act-03'):
        for v in ld(f'lab/{a}/checks.yaml')['variants']: units.append((v['variant_id'], v['reference_solution'], v['negative_examples'], v['checks']))
    rb = ld('project/rubric.yaml'); pk = [c for c in rb['criteria']['K1']['checks'] if c.get('kind')]
    units.append(('proyek', rb['reference_solution'], rb['negative_examples'], pk))
    units.append(('proyek bentuk setara', rb['equivalent_solution_example'], [], pk))
    # W12-R02: test hitung_remedial yang TIDAK dinilai (list kosong, batas domain 0/100): acuan dan bentuk setara lulus
    ng = [dict(kind='python_call', id=f'proyek-NG{i}', **t) for i, t in enumerate(rb['nongraded_function_tests']['tests'], 1)]
    units.append(('proyek test tidak dinilai (acuan)', rb['reference_solution'], [], ng))
    units.append(('proyek test tidak dinilai (bentuk setara)', rb['equivalent_solution_example'], [], ng))
    progs = []   # (label, kode, stdin, harapan)
    for f in sorted(glob.glob(f'{MOD}/theory/items/s*.yaml')) + sorted(glob.glob(f'{MOD}/concept/items/s*.yaml')):
        d = yaml.safe_load(open(f, encoding='utf-8'))
        for v in d['variants']:
            if 'code' not in v: continue
            if d.get('format') == 'TF-3': progs.append((v['variant_id'], v['code'], v.get('input_lines') or [], ('acc', v['accepted_answers'])))
            else: progs.append((v['variant_id'], v['code'], v.get('input_lines') or [], ('same', None)))
    progs += [('proyek F2', rb['constants']['F2_code'], [], ('err', 'IndexError', 5, '')), ('proyek F3', rb['constants']['F3_code'], [], ('out', '81 4'))]

    counts, fails = {}, {}; negok = {}; base = {}
    for ver, py in PYS.items():
        npos = 0
        for label, ref, negs, checks in units:
            for c in checks:
                npos += 1
                if not passes(py, ref, c): fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label} acuan {c.get("check_id") or c.get("id")}')
            for n in negs:
                negok[(ver, label, n['name'])] = any(not passes(py, n['code'], c) for c in checks); npos += 1
        for label, code, stdin, exp in progs:
            r = run(py, code, stdin); npos += 1
            if exp[0] == 'acc': ok = r['type'] is None and norm(r['out']) in exp[1]
            elif exp[0] == 'same': ok = base.setdefault(label, r) == r
            else: ok = judge(r, exp)
            if not ok: fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label}: {r}')
        counts[ver] = npos
        print(f'  CPython {ver}: {npos} kasus (positif/identik dan contoh negatif)')
    bad = [k for k, v in negok.items() if not v]
    for k in bad: print(f'  GAGAL negatif lulus semua test: {k}'); fails[k[0]] = fails.get(k[0], 0) + 1
    print(f'negative_examples × versi yang gagal ≥1 test: {sum(negok.values())}/{len(negok)}')
    finish(counts, fails)

if __name__ == '__main__': main()
