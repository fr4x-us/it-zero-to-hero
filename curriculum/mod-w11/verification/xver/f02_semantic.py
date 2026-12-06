"""W11-F02 — bukti penurunan klasifikasi semantik QC-13 (hasil pengujian aktual, CPython 3.10–3.13).

Untuk setiap lokasi lab/proyek/teori yang diturunkan dari `kuat` ke `lemah`, skrip ini menjalankan program ALTERNATIF yang
TIDAK memakai konstruksi konsep yang diklaim, lalu menunjukkan bahwa alternatif itu memberi hasil yang sama dengan kunci
pada fixture tersebut. Artinya fixture hanya membuktikan perilaku keluaran, bukan konsep tertentu (D-33 CR-2 tetap: tidak
ada pemeriksaan struktur kode yang ditambahkan; skrip ini hanya bukti untuk klasifikasi matriks).

Juga diperiksa: bukti `kuat` yang dipertahankan (concept AB dan teori) tetap membedakan model miskonsepsinya."""
import os, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, norm, MOD, require

ld = lambda p: yaml.safe_load(open(os.path.join(MOD, p), encoding='utf-8'))
def sub(code, *pairs):
    for a, b in pairs:
        assert a in code, (a, code[:80]); code = code.replace(a, b)
    return code

cases = []   # (label, code, stdin, expected_stdout, harapan_sama: True = alternatif HARUS memberi keluaran kunci)
lab = {a: ld(f'lab/{a}/checks.yaml')['variants'] for a in ('act-01', 'act-02', 'act-03')}
rb = ld('project/rubric.yaml'); K1 = {c['id'][-3:]: c for c in rb['criteria']['K1']['checks']}
def lab_case(a, x, cid, alt, why):
    v = lab[a]['AB'.index(x)]; c = [c for c in v['checks'] if c['check_id'].endswith(cid)][0]
    cases.append((f'{a} v{x} {cid}: {why}', alt(v['reference_solution']), c['stdin'], c['expected_stdout'], True))
# c1 batas (<=/>= mencakup nilai sama): operator lain yang setara untuk bilangan bulat lulus test batas
lab_case('act-01', 'A', 'c02', lambda r: sub(r, ('usia < 12', 'usia <= 11')), 'usia <= 11 menggantikan usia < 12')
lab_case('act-01', 'B', 'c02', lambda r: sub(r, ('berat < 5', 'berat <= 4')), 'berat <= 4 menggantikan berat < 5')
lab_case('act-02', 'A', 'c02', lambda r: sub(r, ('persen >= 80', 'persen > 79')), 'persen > 79 menggantikan persen >= 80')
lab_case('act-02', 'B', 'c02', lambda r: sub(r, ('persen >= 90', 'persen > 89')), 'persen > 89 menggantikan persen >= 90')
PALT_GT = sub(rb['reference_solution'], ('elif nilai >= 75:', 'elif nilai > 74:'), ('nilai >= 75 and hadir >= 80', 'nilai > 74 and hadir > 79'))
for cid in ('c03',):
    cases.append((f'proyek K1.{cid}: > 74 / > 79 menggantikan >= 75 / >= 80', PALT_GT, K1[cid]['stdin'], K1[cid]['expected_stdout'], True))
# c5 pengelompokan (proyek F2): model "not atas seluruh and" juga memberi True; jawaban Boolean
cases.append(('proyek K1.c11 (F2): model not (74 >= 75 and 90 >= 80) memberi kunci yang sama', 'print(not (74 >= 75 and 90 >= 80))\n', [], rb['constants']['key']['F2'], True))
cases.append(('proyek K1.c11 (F2): model (not 74) >= 75 berbeda dari kunci (pembeda yang dipertahankan)', 'print((not 74) >= 75 and 90 >= 80)\n', [], rb['constants']['key']['F2'], False))
# c16 isdigit: pemeriksaan lain yang menolak huruf lulus fixture yang sama
for x in 'AB':
    lab_case('act-03', x, 'c02', lambda r: r.replace('.isdigit()', '.isdecimal()'), 'isdecimal() menggantikan isdigit()')
cases.append(('proyek K1.c09: isdecimal() menggantikan isdigit()', rb['reference_solution'].replace('.isdigit()', '.isdecimal()'), K1['c09']['stdin'], K1['c09']['expected_stdout'], True))
# c13 teori s17: kondisi luar True di kedua varian, jadi model "if dalam selalu diperiksa" memberi jawaban yang sama
for v in ld('theory/items/s17.yaml')['variants']:
    code = v['code']; first_if = [l for l in code.splitlines() if l.startswith('if ')][0]
    outer = first_if[3:-1]
    cases.append((f'{v["variant_id"]}: kondisi luar {outer!r} bernilai True untuk masukan soal', code.split('\nif ')[0] + f'\nprint({outer})\n',
                  [l.strip('` ') for l in v['stem'].split('masukan ')[1].split('.')[0].split(' lalu ')], 'True', True))
# c18 teori s20: kunci sudah ada; model tanpa `if k in d` (selalu menambah) memberi keluaran sama
for v in ld('theory/items/s20.yaml')['variants']:
    code = v['code']; lines = code.splitlines(); i = [k for k, l in enumerate(lines) if l.startswith('if ')][0]
    nocheck = '\n'.join(lines[:i] + [lines[i + 1].strip()] + lines[i + 4:]) + '\n'
    cases.append((f'{v["variant_id"]}: tanpa if k in d (selalu menambah) memberi jawaban sama', nocheck, v['input_lines'], v['accepted_answers'][0], True))

# ---- Bagian 2: bukti teori yang DIPERTAHANKAN `kuat` — model miskonsepsi yang dijalankan memberi hasil BERBEDA dari kunci,
# dan klaim varian yang DIKOREKSI — model miskonsepsi memberi hasil SAMA (varian itu tidak membedakan konsep).
T = {s: {v['variant_id'][-2:]: v for v in ld(f'theory/items/{s}.yaml')['variants']} for s in ('s04', 's06', 's07', 's08', 's10', 's11', 's12', 's13', 's14', 's19')}
def model(concept, s, x, alt, differs, stdin=None):
    v = T[s][x]; code = v.get('code'); stdin = stdin if stdin is not None else (v.get('input_lines') or [])
    cases.append((f'{concept} {s} {x}: model miskonsepsi {"≠" if differs else "="} kunci', ('MODEL', code, alt(code) if code else alt), stdin, None, not differs))
def expr(concept, s, x, key_expr, model_expr, differs):
    cases.append((f'{concept} {s} {x}: model {model_expr} {"≠" if differs else "="} {key_expr}', ('MODEL', f'print({key_expr})\n', f'print({model_expr})\n'), [], None, not differs))
# c1 batas: operator batas ditukar
model('c1', 's10', 'vA', lambda c: sub(c, ('suhu > 30', 'suhu >= 30')), True)
model('c1', 's10', 'vB', lambda c: sub(c, ('umur >= 17', 'umur > 17')), True)
model('c1', 's13', 'vA', lambda c: sub(c, ('n >= 75', 'n > 75')), True)
model('c1', 's13', 'vB', lambda c: sub(c, ('n > 70', 'n >= 70')), True)
# c3 teks per kode karakter: model abjad kamus / model bilangan
expr('c3', 's04', 'vA', '"Zebra" < "apel"', '"Zebra".lower() < "apel".lower()', True)
expr('c3', 's04', 'vB', '"10" < "9"', 'int("10") < int("9")', True)
# c5 perbandingan sebelum logika: model (not y) == 3
model('c5', 's07', 'vA', lambda c: sub(c, ('not y == 3', '(not y) == 3')), True)
model('c5', 's07', 'vB', lambda c: sub(c, ('not b == 4', '(not b) == 4')), True)
# c6 not sebelum and: s06 vA hanya membedakan model "not atas seluruh sisa"; model "and sebelum not, or terakhir" = kunci → diturunkan
expr('c6', 's06', 'vA', 'not True and False or True', 'not (True and False or True)', True)
expr('c6', 's06', 'vA', 'not True and False or True', 'not (True and False) or True', False)
# c7 and sebelum or: model or dikelompokkan lebih dulu
expr('c7', 's06', 'vA', 'not True and False or True', '(not True) and (False or True)', True)
expr('c7', 's06', 'vB', 'False and not True or True', 'False and (not True or True)', True)
# c8 blok if hanya bila True: model "blok if selalu dijalankan"
model('c8', 's12', 'vA', lambda c: sub(c, ('if stok < 5:', 'if True:')), True)
model('c8', 's12', 'vB', lambda c: sub(c, ('if poin >= 100:', 'if True:')), True)
model('c8', 's10', 'vA', lambda c: sub(c, ('if suhu > 30:', 'if True:')), True)
model('c8', 's10', 'vB', lambda c: sub(c, ('if umur >= 17:', 'if True:')), False)
# c9 baris menjorok sama = satu blok: model "hanya baris pertama termasuk blok"
model('c9', 's12', 'vA', lambda c: sub(c, ('\n    print("stok menipis")', '\nprint("stok menipis")')), True)
model('c9', 's12', 'vB', lambda c: sub(c, ('\n    print("poin dikurangi 100")', '\nprint("poin dikurangi 100")')), True)
# c10 diperiksa dari atas: model "kondisi yang paling cocok" (ambang paling khusus diperiksa dulu)
model('c10', 's14', 'vA', lambda c: sub(c, ('if n >= 60:\n    print("C")\nelif n >= 75:\n    print("B")\nelif n >= 85:\n    print("A")',
                                            'if n >= 85:\n    print("A")\nelif n >= 75:\n    print("B")\nelif n >= 60:\n    print("C")')), True)
model('c10', 's14', 'vB', lambda c: sub(c, ('if s < 40:\n    print("dingin")\nelif s < 25:\n    print("sangat dingin")',
                                            'if s < 25:\n    print("sangat dingin")\nelif s < 40:\n    print("dingin")')), True)
# c11 hanya cabang pertama yang True: model "semua cabang yang True dijalankan" (elif → if)
for s_, x in (('s11', 'vA'), ('s11', 'vB'), ('s13', 'vA'), ('s14', 'vA'), ('s14', 'vB')):
    model('c11', s_, x, lambda c: c.replace('elif ', 'if '), True)
model('c11', 's13', 'vB', lambda c: c.replace('elif ', 'if '), False)
# c12 else hanya bila semua False: model "else selalu dijalankan"
model('c12', 's10', 'vB', lambda c: sub(c, ('else:', 'if True:')), True)
model('c12', 's13', 'vA', lambda c: sub(c, ('else:', 'if True:')), True)
model('c12', 's10', 'vA', lambda c: sub(c, ('else:', 'if True:')), False)
model('c12', 's13', 'vB', lambda c: sub(c, ('else:', 'if True:')), False)
# c16 isdigit sebelum int: model "isdigit menerima tanda/ titik" (pemeriksaan dianggap lolos) pada masukan kunci
model('c16', 's19', 'vA', lambda c: sub(c, ('not teks.isdigit()', 'False')), True, ['-5'])
model('c16', 's19', 'vB', lambda c: sub(c, ('not teks.isdigit()', 'False')), True, ['12.0'])
# c17 hubung-singkat: model urutan ditukar (opsi s08 dijalankan)
expr('c17', 's08', 'vA', '"12a".isdigit() and int("12a") > 5', 'int("12a") > 5 and "12a".isdigit()', True)
expr('c17', 's08', 'vB', 'len(["W11"]) == 2 and ["W11"][1] == "30"', '["W11"][1] == "30" and len(["W11"]) == 2', True)

if __name__ == '__main__':
    require()
    fails = 0
    for ver, py in PYS.items():
        for label, code, stdin, exp, same in cases:
            if isinstance(code, tuple):   # ('MODEL', kode asli, kode model): sama bila keluaran DAN jenis error identik
                r1, r2 = run(py, code[1], stdin), run(py, code[2], stdin); res = r2
                got = (r1['type'], norm(r1['out'])) == (r2['type'], norm(r2['out']))
            else:
                res = run(py, code, stdin); got = res['type'] is None and norm(res['out']) == norm(exp)
            if got != same: fails += 1; print(f'  GAGAL [{ver}] {label}: {res}')
            elif ver == list(PYS)[0]: print(f'  OK {label}')
        print(f'  CPython {ver}: {len(cases)} kasus')
    print(f'TOTAL {len(cases) * len(PYS)} pemeriksaan, {fails} gagal'); sys.exit(1 if fails else 0)
