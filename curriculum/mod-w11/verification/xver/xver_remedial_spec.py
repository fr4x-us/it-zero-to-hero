"""Lintas versi 3.10–3.13: klaim remedial W11, contoh spec lab/proyek W11, dan program bernilai (teori/concept) W11."""
import sys, os, re, textwrap, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, report_versions, require
require()
M = MOD + '/'
O = lambda s: ('out', s)
E = lambda t, ln, before='': ('err', t, ln, before)
rem = open(M + 'remedial/remedial.md', encoding='utf-8').read()
blocks = [textwrap.dedent(b) for b in re.findall(r'```python\n(.*?)```', rem, re.S)]
assert len(blocks) == 4, len(blocks)
BOT, DISK, SUARA, VAL = blocks
C = [
 ('R-COMPARE', 'print(30 >= 30, 30 > 30, "30" == 30, "Durian" < "duku", "8" > "12", 1.0 != 1, 6 == 6.0)\n', [], O('True False False True True False True')),
 ('R-COMPARE d', 'x = "30" < 4\n', [], E('TypeError', 1)),
 ('R-LOGIC 1', 'a = True\nb = False\nc = True\nprint(a and b or c, a and (b or c), not a or b, not (a or b))\n', [], O('True True False False')),
 ('R-LOGIC 4a', 'kata = ""\nprint(kata != "" and kata[0] == "x")\n', [], O('False')),
 ('R-LOGIC 4b', 'kata = ""\nprint(kata[0] == "x" and kata != "")\n', [], E('IndexError', 2)),
 ('R-IF 9', BOT, ['9'], O('tambah botol\nhitung selesai')),
 ('R-IF 10', BOT, ['10'], O('kardus penuh\nkirim ke gudang\nhitung selesai')),
] + [(f'R-ELIF {v}', DISK, [str(v)], O(f'diskon {d}%')) for v, d in ((149999, 0), (150000, 10), (299999, 10), (300000, 20), (350000, 20))] + [
 ('R-ELIF 3 urutan ditukar', 'total = int(input())\nif total >= 150000:\n    print("diskon 10%")\nelif total >= 300000:\n    print("diskon 20%")\nelse:\n    print("diskon 0%")\n', ['350000'], O('diskon 10%')),
 ('R-ELIF 3 cabang 20% tak tercapai (1 // 0)', 'total = int(input())\nif total >= 150000:\n    print("diskon 10%")\nelif 1 // 0 > 0:\n    print("diskon 20%")\nelse:\n    print("diskon 0%")\n', ['999999'], O('diskon 10%')),
 ('R-NESTED a', SUARA, ['Budi'], O("{'Ani': 4, 'Budi': 3}")),
 ('R-NESTED b', SUARA, ['Citra'], O("{'Ani': 4, 'Budi': 2, 'Citra': 1}")),
 ('R-NESTED c', SUARA, [' Ani '], O("{'Ani': 5, 'Budi': 2}")),
] + [(f'R-VALIDATE {i}', VAL, [i], O(o)) for i, o in (('Senin;3', 'jam belajar: 3'), ('Senin', 'ditolak'), ('Senin;-2', 'ditolak'), ('Senin;30', 'ditolak'), ('Senin; 5 ', 'jam belajar: 5'), ('Senin;003', 'ditolak'), ('Senin;' + '9' * 5000, 'ditolak'))] + [
 ('R-VALIDATE ²', 'print("²".isdigit())\nx = int("²")\n', [], E('ValueError', 2, 'True')),
 ('R-VALIDATE isdigit menolak', 'print("-1".isdigit(), "1.5".isdigit(), " 1".isdigit(), "".isdigit())\n', [], O('False False False False')),
 ('spec lab contoh', 'n = int(input())\nif n % 2 == 0:\n    print("jenis: genap")\nelse:\n    print("jenis: ganjil")\n', ['7'], O('jenis: ganjil')),
 ('spec lab act-01 in vs ==', 'print("HEMAT" in "HEMAT10", "HEMAT10" == "HEMAT")\n', [], O('True False')),
 ('spec proyek F2', 'print(not 74 >= 75 and 90 >= 80)\n', [], O('True')),
 ('spec proyek F3', 'n = int(input())\nif n > 75:\n    print("B")\nelif n > 60:\n    print("C")\nelse:\n    print("D")\n', ['75'], O('C')),
 ('spec proyek contoh bentuk', 'print(3 > 1 or False)\nprint("o" + "k")\n', [], O('True\nok')),
]
# program bernilai (teori dan concept): keluaran identik di semua versi
for d, kind in (('theory/items', 'teori'), ('concept/items', 'concept')):
    for f in sorted(os.listdir(M + d)):
        for v in yaml.safe_load(open(M + d + '/' + f, encoding='utf-8'))['variants']:
            if 'code' in v and not v.get('code_intentionally_invalid'):
                pre = {'s18.vA': 'member = "ya"\ntotal = 100000\n', 's18.vB': 'hadir = 80\ntugas = "lengkap"\n'}.get(v['variant_id'][-6:], '')
                stdin = v.get('input_lines') or (['0'] if v['variant_id'][-6:-3] == 's19' else (['W09;15'] if kind == 'concept' and v['variant_id'][-6:-3] == 's06' else (['20', 'ada'] if kind == 'concept' and v['variant_id'][-6:] == 's05.vA' else (['rahasia', 'ya'] if kind == 'concept' and v['variant_id'][-6:] == 's05.vB' else []))))
                if kind == 'concept' and v['variant_id'][-6:] == 's06.vB': stdin = ['buah;8000']
                C.append((f'{kind} {v["variant_id"]}', pre + v['code'], stdin, None))
            if v.get('code_intentionally_invalid'):
                ln = {'s03.vA': 2, 's03.vB': 3}[v['variant_id'][-6:]]
                C.append((f'{kind} {v["variant_id"]} SyntaxError', v['code'], ['5'], E('SyntaxError', ln)))
fails = 0; ref = {}
for ver, py in PYS.items():
    for l, c, s, e in C:
        r = run(py, c, s)
        if e is None:
            if r['type'] is not None: fails += 1; print('GAGAL', ver, l, r)
            key = (l,); ref.setdefault(key, r)
            if r != ref[key]: fails += 1; print('BEDA ANTARVERSI', ver, l, r, ref[key])
        elif not judge(r, e): fails += 1; print('GAGAL', ver, l, r)
    print(f'  CPython {ver}: {len(C)} kasus')
# klaim versi: kutip sama di dalam f-string → SyntaxError di 3.10/3.11, sah di 3.12+
same = 'k = "a"\nprint(f"{"a" in k}")\n'
for ver, py in PYS.items():
    r = run(py, same, []); want = 'SyntaxError' if ver in ('3.10', '3.11') else None
    ok = r['type'] == want; fails += not ok; print(f'  kutip sama di f-string, {ver}: {r["type"]} (harapan {want}) {"OK" if ok else "GAGAL"}')
print('TOTAL gagal', fails); sys.exit(1 if fails else 0)
