"""Lintas versi 3.10–3.13: blok dan jawaban remedial W12, contoh di spec lab/proyek (selain test, yang diuji xver_graded), dan
aturan kutip di f-string per versi."""
import sys, os, re, textwrap, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, require, finish
from xver_graded import call, enc
from xver_lessons import run_timeout
O = lambda s: ('out', s)
E = lambda t, ln, before='': ('err', t, ln, before)
rem = open(os.path.join(MOD, 'remedial/remedial.md'), encoding='utf-8').read()
B = [textwrap.dedent(b) for b in re.findall(r'```python\n(.*?)```', rem, re.S)]
assert len(B) == 6, len(B)
WHILE, FOR, AKUM, FUNGSI, KOLEKSI, DEBUG = B
C = [
 ('R-WHILE a', WHILE, O('4 152')), ('R-WHILE a tabel', WHILE.replace('    tinggi += 8\n', '    print(tinggi)\n    tinggi += 8\n'), O('120\n128\n136\n144\n4 152')),
 ('R-WHILE b', WHILE.replace('tinggi = 120', 'tinggi = 155'), O('0 155')),
 ('R-FOR a-d', 'print(list(range(3, 9, 2)), list(range(4)), list(range(10, 10)), len("kursi"))\n', O('[3, 5, 7] [0, 1, 2, 3] [] 5')),
 ('R-FOR e', FOR, O('15')),
 ('R-AKUM a', AKUM, O('27 2')), ('R-AKUM b', AKUM.replace('total = 0\n', '').replace('for j in jarak:\n', 'for j in jarak:\n    total = 0\n'), O('15 2')),
 ('R-AKUM c', 'jarak = [4, 12, 7, 15]\nterpendek = jarak[0]\nfor j in jarak:\n    if j < terpendek:\n        terpendek = j\nprint(terpendek)\n', O('4')),
 ('R-FUNGSI a', FUNGSI, O('90000\n-45000')),
 ('R-FUNGSI b', FUNGSI.replace('    return harga - potongan', '    print(harga - potongan)'), E('TypeError', 4, '45000')),
 ('R-KOLEKSI a', KOLEKSI, O("{'motor': 3, 'mobil': 1, 'sepeda': 1}\n{}")),
 ('R-KOLEKSI b', KOLEKSI.replace('    return hasil\n', '        return hasil\n'), O("{'motor': 1}\nNone")),
 ('R-DEBUG a', DEBUG, O('1\n2')),
 ('R-DEBUG c', DEBUG.replace('range(1, len(teks))', 'range(len(teks))') + 'print(hitung_vokal(""))\n', O('2\n2\n0')),
 ('R-DEBUG c bentuk for h in teks', 'def hitung_vokal(teks):\n    jumlah = 0\n    for h in teks:\n        if h in "aiueo":\n            jumlah += 1\n    return jumlah\n\nprint(hitung_vokal("ular"), hitung_vokal("kopi"), hitung_vokal(""))\n', O('2 2 0')),
 ('R-AKUM =+ mengganti nilai', 'x = 10\nx =+ 3\nprint(x)\n', O('3')),
]
TIMEOUT = [('R-WHILE c', WHILE.replace('tinggi += 8', 'tinggi -= 8'))]
rb = yaml.safe_load(open(os.path.join(MOD, 'project/rubric.yaml'), encoding='utf-8')); SPEC_VISIBLE = []
CALLS = [
 ('spec proyek: contoh rekap_nilai(["90", "abc"])', rb['reference_solution'], 'rekap_nilai', [['90', 'abc']], {'valid': 1, 'tidak_valid': 1, 'total': 90, 'tertinggi': 90, 'lulus': 1}),
 ('spec proyek: versi rusak memberi 2 untuk [80, 60, 70] (laporan rekan guru)', rb['buggy_program_given'], 'hitung_remedial', [[80, 60, 70], 75], 2),
 ('spec proyek: nilai_valid("085") sah', rb['reference_solution'], 'nilai_valid', ['085'], True),
]
spec_txt = open(os.path.join(MOD, 'project/spec.md'), encoding='utf-8').read()
buggy_in_spec = re.search(r'```python\n(def hitung_remedial.*?)```', spec_txt, re.S).group(1)
# Contoh terlihat di spec proyek = test terlihat di rubric (fungsi, argumen, nilai kembali), W12-R04 (tidak ada klaim yang tidak cocok)
vis = [c for c in rb['criteria']['K1']['checks'] if c.get('kind') and c.get('visibility') == 'visible']
spec_calls = re.findall(r'```python\n((?:nilai_valid|rekap_nilai|hitung_remedial)\(.*?\))\n```', spec_txt, re.S)
for c in vis:
    want = f'{c["function"]}(' + ', '.join(repr(a) if not isinstance(a, list) else '[' + ', '.join(repr(x) for x in a) + ']' for a in c['args']).replace("'", '"') + ')'
    CALLS.append((f'spec proyek: contoh terlihat {want} = test {c["id"][-3:]}', rb['reference_solution'], c['function'], c['args'], c['expected_return']))
    SPEC_VISIBLE.append((want, want in spec_calls))
labs = {a: yaml.safe_load(open(os.path.join(MOD, f'lab/{a}/checks.yaml'), encoding='utf-8')) for a in ('act-03',)}
for v in labs['act-03']['variants']:
    c = v['checks'][0]; CALLS.append((f'spec lab act-03 {v["variant_id"][-2:]}: contoh nilai kembali = test 1', v['reference_solution'], c['function'], c['args'], c['expected_return']))

if __name__ == '__main__':
    require(); other = 0; counts, fails = {}, {}
    if buggy_in_spec != rb['buggy_program_given']: other += 1; print('  GAGAL versi rusak di spec ≠ rubric.buggy_program_given')
    else: print('  versi rusak di spec = rubric.buggy_program_given (identik)')
    for want, found in SPEC_VISIBLE:
        if not found: other += 1; print(f'  GAGAL contoh terlihat tidak ada di spec proyek: {want}')
        else: print(f'  contoh terlihat spec = rubric: {want}')
    if len(SPEC_VISIBLE) != 3: other += 1; print(f'  GAGAL banyak test terlihat proyek {len(SPEC_VISIBLE)} ≠ 3')
    for ver, py in PYS.items():
        F = lambda: fails.__setitem__(ver, fails.get(ver, 0) + 1)
        for l, c, e in C:
            r = run(py, c, [])
            if not judge(r, e): F(); print('  GAGAL', ver, l, r)
        for l, c in TIMEOUT:
            if not run_timeout(py, c): F(); print('  GAGAL', ver, l, 'berhenti')
        for l, code, fn, args, want in CALLS:
            if call(py, code, fn, args) != enc(want): F(); print('  GAGAL', ver, l)
        counts[ver] = len(C) + len(TIMEOUT) + len(CALLS) + 1
        print(f'  CPython {ver}: {counts[ver]} kasus')
    same = 'k = "a"\nprint(f"{"a" in k}")\n'
    for ver, py in PYS.items():
        r = run(py, same, []); want = 'SyntaxError' if ver in ('3.10', '3.11') else None
        ok = r['type'] == want; fails[ver] = fails.get(ver, 0) + (not ok); print(f'  kutip sama di f-string, {ver}: {r["type"]} (harapan {want}) {"OK" if ok else "GAGAL"}')
    finish(counts, fails, other)
