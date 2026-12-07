"""W11-F05 — batas panjang sebelum int(), lintas CPython 3.10–3.13 (dapat diulang dari checkout PR).

Yang diuji (hasil pengujian aktual, bukan klaim penyusun):
  1. Batas interpreter: sys.int_info.default_max_str_digits; int() pada 4300 digit berhasil, 4301 digit ValueError,
     nol di depan ikut dihitung, spasi tepi tidak dihitung.
  2. Test panjang NON-GRADED di lab/act-03/checks.yaml dan project/rubric.yaml (dibaca langsung dari berkas):
     solusi acuan (dan bentuk setara proyek) = keluaran yang ditulis tangan, tanpa error.
  3. Model "tanpa pemeriksaan panjang" (= solusi acuan versi 1.0): sejak W11-F05 batch 2 GAGAL test bernilai yang memuat
     nol di depan melebihi panjang domain (lab act-03 c01, proyek c05) dan LULUS test bernilai lain; ValueError pada
     masukan 5000 digit (test tidak dinilai, dipertahankan).
  3b. Solusi alternatif yang BENAR (bentuk lain batas panjang: `< 4`, `len` lebih dulu, berantai, bersarang) tetap lulus
     semua test bernilai — fixture menguji perilaku, bukan struktur kode (D-33 CR-2).
  4. Program stem teori s19 dan concept s06: masukan digit panjang ditolak tanpa error; tanpa len() → ValueError.
Pelajaran dan remedial diuji oleh xver_lessons.py dan xver_remedial_spec.py (kasus panjang ditambahkan di sana)."""
import os, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, report_versions, require

ld = lambda p: yaml.safe_load(open(os.path.join(MOD, p), encoding='utf-8'))
def expand(s): return s if isinstance(s, str) else s['prefix'] + s['repeat'] * s['count'] + s['suffix']
O = lambda s: ('out', norm(s))
NEG = 'neg'   # harapan: TIDAK sama dengan keluaran (gagal test)

cases = []   # (label, code, stdin, harapan)
# 1. batas interpreter
cases += [('int: batas bawaan', 'import sys\nprint(sys.int_info.default_max_str_digits)\n', [], O('4300')),
          ('int: 4300 digit berhasil', 'print(len(str(int("9" * 4300))))\n', [], O('4300')),
          ('int: 4301 digit ValueError', 'x = int("9" * 4301)\n', [], ('err', 'ValueError', 1, '')),
          ('int: 4301 nol ValueError (nol di depan dihitung)', 'x = int("0" * 4301)\n', [], ('err', 'ValueError', 1, '')),
          ('int: spasi tepi tidak dihitung', 'print(int(" " + "1" * 4300 + " ") > 0)\n', [], O('True')),
          ('isdigit/isascii: 5000 digit tetap True', 's = "9" * 5000\nprint(s.isascii(), s.isdigit(), len(s))\n', [], O('True True 5000'))]
# 2–3. lab act-03 dan proyek
for v in ld('lab/act-03/checks.yaml')['variants']:
    ng = v['nongraded_length_tests']; nolen = ng['without_length_check']['code']
    for c in v['checks']:
        if c['check_id'].endswith('c01'):
            cases.append((f'{c["check_id"]} model tanpa len GAGAL test bernilai', nolen, c['stdin'], ('neg', norm(c['expected_stdout']))))
        else:
            cases.append((f'{c["check_id"]} model tanpa len lulus test bernilai', nolen, c['stdin'], O(c['expected_stdout'])))
        L = 3 if '<= 3' in v['reference_solution'] else 7; ref = v['reference_solution']
        alts = {'len < L+1': ref.replace(f'len(b1[1].strip()) <= {L}', f'len(b1[1].strip()) < {L + 1}').replace(f'len(b2[1].strip()) <= {L}', f'len(b2[1].strip()) < {L + 1}'),
                'len sebelum isdigit': ref.replace(f'b1[1].strip().isdigit() and len(b1[1].strip()) <= {L}', f'len(b1[1].strip()) <= {L} and b1[1].strip().isdigit()')
                                          .replace(f'b2[1].strip().isdigit() and len(b2[1].strip()) <= {L}', f'len(b2[1].strip()) <= {L} and b2[1].strip().isdigit()'),
                'berantai 0 < len <= L': ref.replace(f'len(b1[1].strip()) <= {L}', f'0 < len(b1[1].strip()) <= {L}').replace(f'len(b2[1].strip()) <= {L}', f'0 < len(b2[1].strip()) <= {L}')}
        for nm, code in alts.items():
            assert code != ref, nm
            cases.append((f'{c["check_id"]} alternatif benar ({nm}) lulus', code, c['stdin'], O(c['expected_stdout'])))
    for t in ng['tests']:
        s = [expand(x) for x in t['stdin']]
        cases.append((f'{v["variant_id"]} {t["id"]} acuan ({t["case"]})', v['reference_solution'], s, O(t['expected_stdout'])))
        if not isinstance(t['stdin'][0], str):
            cases.append((f'{v["variant_id"]} {t["id"]} model tanpa len → ValueError', nolen, s, ('err', 'ValueError', None, None)))
rb = ld('project/rubric.yaml'); ng = rb['nongraded_length_tests']; nolen = ng['without_length_check']['code']
for c in rb['criteria']['K1']['checks']:
    if c.get('kind') == 'python_io':
        if c['id'].endswith('c05'):
            cases.append((f'proyek {c["id"]} model tanpa len GAGAL test bernilai', nolen, c['stdin'], ('neg', norm(c['expected_stdout']))))
        else:
            cases.append((f'proyek {c["id"]} model tanpa len lulus test bernilai', nolen, c['stdin'], O(c['expected_stdout'])))
        ref = rb['reference_solution']; cond = 'nilai_teks.isdigit() and len(nilai_teks) <= 3 and int(nilai_teks) <= 100'
        alts = {'bentuk setara bersarang': rb['equivalent_solution_example'],
                'len < 4': ref.replace(cond, 'nilai_teks.isdigit() and len(nilai_teks) < 4 and int(nilai_teks) <= 100'),
                'len lebih dulu': ref.replace(cond, 'len(nilai_teks) <= 3 and nilai_teks.isdigit() and int(nilai_teks) <= 100'),
                'berantai 1 <= len <= 3': ref.replace(cond, '1 <= len(nilai_teks) <= 3 and nilai_teks.isdigit() and int(nilai_teks) <= 100')}
        for nm, code in alts.items():
            assert code != ref, nm
            cases.append((f'proyek {c["id"]} alternatif benar ({nm}) lulus', code, c['stdin'], O(c['expected_stdout'])))
for t in ng['tests']:
    s = [expand(x) for x in t['stdin']]
    for nm, code in (('acuan', rb['reference_solution']), ('bentuk setara', rb['equivalent_solution_example'])):
        cases.append((f'proyek {t["id"]} {nm} ({t["case"]})', code, s, O(t['expected_stdout'])))
    if not isinstance(t['stdin'][1], str):
        cases.append((f'proyek {t["id"]} model tanpa len → ValueError', nolen, s, ('err', 'ValueError', None, None)))
# 4. program stem teori s19 dan concept s06
for v in ld('theory/items/s19.yaml')['variants']:
    word = 'umur tidak wajar' if v['variant_id'].endswith('vA') else 'jumlah tidak wajar'
    for raw in ('9' * 5000, '0' * 5000 + '7', '1000', '0012'):
        cases.append((f'{v["variant_id"]} panjang {len(raw)}', v['code'], [raw], O(word)))
    cases.append((f'{v["variant_id"]} kosong', v['code'], [''], O('isi dengan angka')))
    cases.append((f'{v["variant_id"]} tanpa len → ValueError', v['code'].replace('len(teks) > 3 or ', ''), ['9' * 5000], ('err', 'ValueError', None, None)))
for v in ld('concept/items/s06.yaml')['variants']:
    L = 3 if '"W09"' in v['code'] else 7; k = 'W10' if L == 3 else 'susu'
    for raw, ok in ((f'{k};' + '9' * L, True), (f'{k};' + '9' * (L + 1), False), (f'{k};' + '9' * 5000, False), (f'{k};' + '0' * 5000 + '1', False)):
        cases.append((f'{v["variant_id"]} {"diterima" if ok else "ditolak"} panjang {len(raw) - len(k) - 1}', v['code'], [raw], ('tolak', not ok)))
    cases.append((f'{v["variant_id"]} tanpa len → ValueError', v['code'].replace(f' and len(bagian[1].strip()) <= {L}', ''), [f'{k};' + '9' * 5000], ('err', 'ValueError', None, None)))

# 5. "Sebelum": model tanpa len harus identik per byte dengan solusi acuan versi 1.0 di commit dasar revisi (ab9ef42).
BASE_COMMIT = 'ab9ef422177f021fa130f3b92595fcba92184ad6'
def before_identity():
    import subprocess
    root = os.path.dirname(os.path.dirname(MOD))
    def old(p):
        r = subprocess.run(['git', '-C', root, 'show', f'{BASE_COMMIT}:curriculum/mod-w11/{p}'], capture_output=True, text=True)
        return yaml.safe_load(r.stdout) if r.returncode == 0 else None
    o_lab, o_rb = old('lab/act-03/checks.yaml'), old('project/rubric.yaml')
    if o_lab is None or o_rb is None: return None
    pairs = [(v['nongraded_length_tests']['without_length_check']['code'], ov['reference_solution'])
             for v, ov in zip(ld('lab/act-03/checks.yaml')['variants'], o_lab['variants'])]
    pairs.append((ld('project/rubric.yaml')['nongraded_length_tests']['without_length_check']['code'], o_rb['reference_solution']))
    return all(a == b for a, b in pairs), len(pairs)

def before_cases():
    """Program stem teori s19 dan concept s06 versi 1.0 (commit dasar) dijalankan dengan masukan digit panjang → ValueError."""
    import subprocess
    root = os.path.dirname(os.path.dirname(MOD)); out = []
    for p, mk in (('theory/items/s19.yaml', lambda v: ['9' * 5000]),
                  ('concept/items/s06.yaml', lambda v: [('W10;' if '"W09"' in v['code'] else 'susu;') + '9' * 5000])):
        r = subprocess.run(['git', '-C', root, 'show', f'{BASE_COMMIT}:curriculum/mod-w11/{p}'], capture_output=True, text=True)
        if r.returncode: return []
        for v in yaml.safe_load(r.stdout)['variants']:
            out.append((f'sebelum: {v["variant_id"]} versi 1.0, 5000 digit → ValueError', v['code'], mk(v), ('err', 'ValueError', None, None)))
    return out
cases += before_cases()

def ok(res, exp):
    if exp[0] == 'neg': return not (res['type'] is None and norm(res['out']) == exp[1])
    if exp[0] == 'err' and exp[2] is None: return res['type'] == exp[1]
    if exp[0] == 'tolak': return res['type'] is None and (('baris tidak valid' in res['out']) == exp[1])
    return judge(res, exp)

if __name__ == '__main__':
    require()
    fails = 0
    bi = before_identity()
    if bi is None: print('  sebelum (ab9ef42): NOT RUN (git/commit dasar tidak tersedia)')
    else:
        print(f'  sebelum (ab9ef42): model tanpa len = solusi acuan 1.0 per byte untuk {bi[1]} program: {"YA" if bi[0] else "TIDAK"}')
        fails += 0 if bi[0] else 1
    for ver, py in PYS.items():
        for label, code, stdin, exp in cases:
            res = run(py, code, stdin)
            if not ok(res, exp): fails += 1; print(f'  GAGAL [{ver}] {label}: {res["type"]} {res["out"][:80]!r}')
        print(f'  CPython {ver}: {len(cases)} kasus')
    print(f'TOTAL {len(cases) * len(PYS)} pemeriksaan, {fails} gagal'); sys.exit(1 if fails else 0)
