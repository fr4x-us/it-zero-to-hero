"""Lintas versi CPython 3.10–3.13 untuk butir bernilai W11: solusi acuan lab/proyek = expected_stdout; negative example gagal ≥ 1 test;
teori berkode: TF-3 ∈ accepted_answers, butir lain hasil identik antarversi; kode opsi s12/s13 dan concept dijalankan."""
import sys, yaml, os, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, report_versions, require
require()
R = MOD
ld = lambda p: yaml.safe_load(open(f'{R}/{p}', encoding='utf-8'))
cases = []
for a in ('act-01', 'act-02', 'act-03'):
    for v in ld(f'lab/{a}/checks.yaml')['variants']:
        for c in v['checks']:
            cases.append((f'{c["check_id"]} acuan', v['reference_solution'], c['stdin'], ('out', norm(c['expected_stdout']))))
            for ng in v['negative_examples']: cases.append((f'{v["variant_id"]}|{ng["name"]}', ng['code'], c['stdin'], ('neg', norm(c['expected_stdout']))))
rb = ld('project/rubric.yaml')
for c in rb['criteria']['K1']['checks']:
    if c.get('kind') == 'python_io':
        cases.append((f'proyek {c["id"]} acuan', rb['reference_solution'], c['stdin'], ('out', norm(c['expected_stdout']))))
        for ng in rb['negative_examples']: cases.append((f'proyek|{ng["name"]}', ng['code'], c['stdin'], ('neg', norm(c['expected_stdout']))))
for f in sorted(glob.glob(f'{R}/theory/items/s*.yaml')):
    d = yaml.safe_load(open(f, encoding='utf-8'))
    for v in d['variants']:
        if 'code' in v:
            if d['format'] == 'TF-3': cases.append((f'{v["variant_id"]} TF-3', v['code'], v.get('input_lines') or [], ('acc', v['accepted_answers'])))
            else: cases.append((f'{v["variant_id"]} {d["format"]}', v['code'], v.get('input_lines') or [], ('same', None)))
for f in sorted(glob.glob(f'{R}/theory/items/s*.yaml')):
    d = yaml.safe_load(open(f, encoding='utf-8'))
    if d['slot_id'][-3:] in ('s01', 's04', 's06', 's08'):
        for v in d['variants']:
            pre = 't = "12a"\n' if (d['slot_id'].endswith('s08') and 'isdigit' in str(v['options'])) else ('b = ["W11"]\n' if d['slot_id'].endswith('s08') else '')
            if d['slot_id'].endswith('s08'):
                for o in v['options']: cases.append((f'{v["variant_id"]} opsi {o["id"]}', pre + o['text'].strip('`') + '\n', [], ('same', None)))
            else:
                e = re.search(r'`print\((.+)\)`', v['stem']).group(1); cases.append((f'{v["variant_id"]} ekspresi', f'print({e})\n', [], ('same', None)))
BASE = {}
def ok(res, p, label):
    if p[0] == 'out': return res['type'] is None and norm(res['out']) == p[1]
    if p[0] == 'neg': return not (res['type'] is None and norm(res['out']) == p[1])
    if p[0] == 'acc': return res['type'] is None and norm(res['out']) in p[1]
    if p[0] == 'same': return BASE.setdefault(label, res) == res
fails = 0; neg = {}
for ver, py in PYS.items():
    for label, code, stdin, p in cases:
        res = run(py, code, stdin)
        if p[0] == 'neg': key = (ver, label); neg[key] = neg.get(key, False) or ok(res, p, label); continue
        if not ok(res, p, label): fails += 1; print(f'  GAGAL [{ver}] {label}: {res}')
    print(f'  CPython {ver}: {sum(1 for c in cases if c[3][0] != "neg")} kasus positif/identik')
bad = [k for k, v in neg.items() if not v]
for k in bad: print(f'  GAGAL negatif lulus semua test: {k}')
print(f'negative_examples × versi yang gagal ≥1 test: {sum(neg.values())}/{len(neg)}')
print(f'TOTAL gagal: {fails + len(bad)}'); sys.exit(1 if fails or bad else 0)
