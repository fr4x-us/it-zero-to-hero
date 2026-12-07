"""Batas panjang sebelum int() di W12 (pelajaran W11-F05/FIX-01 diterapkan sejak awal), lintas CPython 3.10–3.13.

Yang diuji (hasil pengujian aktual):
  1. Batas interpreter: default_max_str_digits 4300; 4301 digit dan 4301 nol → ValueError; spasi tepi tidak dihitung.
  2. Fixture BERNILAI membedakan solusi tanpa batas panjang: model "tanpa pemeriksaan panjang" gagal lab act-03 c02 (kedua
     varian) dan proyek c02/c07, dan lulus test bernilai lainnya.
  3. Solusi alternatif yang BENAR tetap lulus semua test bernilai (perilaku, bukan struktur; D-33 CR-2): len < L+1, len
     diperiksa sebelum isdigit, perbandingan berantai, validasi bersarang.
  4. Test TIDAK DINILAI lab act-03 (5000 digit dll.): acuan = nilai kembali tulisan tangan; model tanpa batas → ValueError.
  5. Fungsi proyek nilai_valid / rekap_nilai pada teks digit sangat panjang, kosong, bertanda, berspasi: tanpa error."""
import os, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, norm, MOD, require, finish
from xver_graded import call, enc, passes
ld = lambda p: yaml.safe_load(open(os.path.join(MOD, p), encoding='utf-8'))
def expand(s): return s if isinstance(s, str) else s['prefix'] + s['repeat'] * s['count'] + s['suffix']
cases = []   # (label, jenis, data)
cases += [('int: batas bawaan 4300', 'out', ('import sys\nprint(sys.int_info.default_max_str_digits)\n', '4300')),
          ('int: 4300 digit berhasil', 'out', ('print(len(str(int("9" * 4300))))\n', '4300')),
          ('int: 4301 digit ValueError', 'err', ('x = int("9" * 4301)\n', 'ValueError')),
          ('int: 4301 nol ValueError', 'err', ('x = int("0" * 4301)\n', 'ValueError')),
          ('int: spasi tepi tidak dihitung', 'out', ('print(int(" " + "1" * 4300 + " ") > 0)\n', 'True')),
          ('isdigit 5000 digit True', 'out', ('s = "9" * 5000\nprint(s.isascii(), s.isdigit())\n', 'True True'))]
NESTED = ('def {fn}(catatan):\n    rekap = {{}}\n    for baris in catatan:\n        bagian = baris.split(";")\n        if len(bagian) == 2:\n'
          '            angka = bagian[1].strip()\n            if angka.isdigit() and len(angka) <= {L}:\n                if int(angka) > 0:\n'
          '                    {k} = bagian[0].strip()\n                    if {k} in rekap:\n                        rekap[{k}] += int(angka)\n'
          '                    else:\n                        rekap[{k}] = int(angka)\n    return rekap\n')
for v in ld('lab/act-03/checks.yaml')['variants']:
    ref = v['reference_solution']; fn = v['checks'][0]['function']; L = 3 if fn == 'rekap_menit' else 7; k = 'modul' if L == 3 else 'kategori'
    nolen = [n['code'] for n in v['negative_examples'] if n['name'] == 'tanpa pemeriksaan panjang sebelum int()'][0]
    for c in v['checks']:
        cases.append((f'{c["check_id"]} model tanpa batas panjang {"GAGAL" if c["check_id"].endswith("c02") else "lulus"}', 'graded', (nolen, c, not c['check_id'].endswith('c02'))))
        alts = {'len < L+1': ref.replace(f'<= {L} and', f'< {L + 1} and'),
                'len sebelum isdigit': ref.replace(f'bagian[1].strip().isdigit() and len(bagian[1].strip()) <= {L}', f'len(bagian[1].strip()) <= {L} and bagian[1].strip().isdigit()'),
                'berantai 0 < len <= L': ref.replace(f'len(bagian[1].strip()) <= {L}', f'0 < len(bagian[1].strip()) <= {L}'),
                'validasi bersarang': NESTED.format(fn=fn, L=L, k=k)}
        for nm, code in alts.items():
            assert code != ref, nm
            cases.append((f'{c["check_id"]} alternatif benar ({nm}) lulus', 'graded', (code, c, True)))
    for t in v['nongraded_length_tests']['tests']:
        a = [[expand(s) for s in t['args'][0]]]
        cases.append((f'{v["variant_id"]} {t["id"]} acuan ({t["case"]})', 'call', (ref, fn, a, enc(t['expected_return']))))
        if not isinstance(t['args'][0][0], str): cases.append((f'{v["variant_id"]} {t["id"]} tanpa batas panjang → error', 'callerr', (nolen, fn, a)))
rb = ld('project/rubric.yaml'); pk = [c for c in rb['criteria']['K1']['checks'] if c.get('kind')]
nolen = [n['code'] for n in rb['negative_examples'] if n['name'].startswith('nilai_valid tanpa pemeriksaan panjang')][0]
ref = rb['reference_solution']; cond = 't.isdigit() and len(t) <= 3 and int(t) <= 100'
palts = {'bentuk setara (bersarang, while)': rb['equivalent_solution_example'], 'len < 4': ref.replace(cond, 't.isdigit() and len(t) < 4 and int(t) <= 100'),
         'len lebih dulu': ref.replace(cond, 'len(t) <= 3 and t.isdigit() and int(t) <= 100'), 'berantai 1 <= len <= 3': ref.replace(cond, '1 <= len(t) <= 3 and t.isdigit() and int(t) <= 100')}
for c in pk:
    cases.append((f'proyek {c["id"][-3:]} model tanpa batas panjang {"GAGAL" if c["id"][-3:] in ("c02", "c07") else "lulus"}', 'graded', (nolen, c, c['id'][-3:] not in ('c02', 'c07'))))
    for nm, code in palts.items(): cases.append((f'proyek {c["id"][-3:]} alternatif benar ({nm}) lulus', 'graded', (code, c, True)))
NV = [('9' * 5000, False), ('0' * 5000 + '1', False), ('', False), ('   ', False), (' 7 ', True), ('-5', False), ('+5', False), ('100', True), ('085', True), ('0085', False), ('101', False), ('1 0', False), ('0', True)]
for s, want in NV:
    for nm, code in [('acuan', ref)] + list(palts.items()):
        cases.append((f'proyek nilai_valid({s[:6]!r}… panjang {len(s)}) {nm}', 'call', (code, 'nilai_valid', [s], enc(want))))
    cases.append((f'proyek model tanpa batas panjang nilai_valid(panjang {len(s)})', 'nolen', (nolen, s)))
cases.append(('proyek rekap_nilai dengan teks digit sangat panjang', 'call', (ref, 'rekap_nilai', [['9' * 5000, '80', '0' * 5000 + '1']], enc({'valid': 1, 'tidak_valid': 2, 'total': 80, 'tertinggi': 80, 'lulus': 1}))))

def check(py, kind, d):
    if kind == 'out': r = run(py, d[0], []); return r['type'] is None and norm(r['out']) == d[1]
    if kind == 'err': return run(py, d[0], [])['type'] == d[1]
    if kind == 'graded': return passes(py, d[0], d[1]) == d[2]
    if kind == 'call': return call(py, d[0], d[1], d[2]) == d[3]
    if kind == 'callerr': return call(py, d[0], d[1], d[2]) is None
    if kind == 'nolen':   # model tanpa batas: digit sangat panjang → error; selain itu tanpa error
        r = call(py, d[0], 'nilai_valid', [d[1]]); return (r is None) == (d[1].strip().isdigit() and len(d[1].strip()) > 4300)

if __name__ == '__main__':
    require(); counts, fails = {}, {}
    for ver, py in PYS.items():
        for label, kind, d in cases:
            counts[ver] = counts.get(ver, 0) + 1
            if not check(py, kind, d): fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label}')
        print(f'  CPython {ver}: {len(cases)} kasus')
    finish(counts, fails)
