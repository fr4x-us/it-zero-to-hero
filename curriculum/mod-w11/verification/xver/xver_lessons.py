"""Verifikasi lintas versi CPython 3.10–3.13: setiap blok python pelajaran W11 dibandingkan dengan keluaran yang ditulis di
pelajaran (blok text sesudahnya) atau harapan eksplisit; plus klaim tabel, latihan, dan pembahasan W11."""
import re, sys, os, textwrap, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, report_versions, require
L = os.path.join(MOD, 'lessons') + '/'
# (pelajaran, blok): (stdin, harapan) — harapan None = ambil dari blok text berikutnya
SPEC = {
 (1, 4): (['15'], None), (1, 5): ([], ('err', 'TypeError', 3, '')), (1, 7): ([' kp1002 '], None),
 (2, 5): ([], ('err', 'ValueError', 3, '')), (2, 6): (['18', 'ya', 'ya'], None),
 (3, 0): (['82'], None), (3, 1): (['12'], None), (3, 2): ([], ('err', 'SyntaxError', 3, '')), (3, 3): (['10'], None), (3, 4): (['55'], None),
 (3, 6): (['3', 'ya'], None), (3, 7): ([], ('err', 'SyntaxError', 3, '')), (3, 8): (['89'], ('out', 'perak')),
 (4, 0): (['ya', '3'], None), (4, 2): ([' 88 '], ('out', 'nilai diterima: 88')), (4, 4): (['kapur;12'], ('out', 'data sah: kapur 12')),
 (4, 5): (['kuning'], None), (4, 6): ([' Budi ; 15'], None),
}
MULTI = {
 (2, 6): [(['18', 'tidak', 'ya'], 'boleh ikut: False'), (['15', 'tidak', 'ya'], 'boleh ikut: True'), (['13', 'ya', 'tidak'], 'boleh ikut: True'), (['17', 'tidak', 'tidak'], 'boleh ikut: False')],
 (3, 0): [(['65'], 'program selesai'), (['70'], 'lulus\nselamat\nprogram selesai')],
 (3, 1): [(['11'], 'selamat pagi\nabsen dicatat')],
 (3, 3): [(['40'], 'jauh'), (['39'], 'sedang'), (['1'], 'dekat'), (['0'], 'di tempat')],
 (3, 6): [(['0', 'tidak'], 'tarif: 3000'), (['1', 'ya'], 'tarif: 1000'), (['4', 'tidak'], 'tarif: 8000'), (['2', 'ya'], 'tarif: 3000'), (['1', 'tidak'], 'tarif: 3000'), (['2', 'tidak'], 'tarif: 5000')],
 (3, 8): [(['90'], 'emas'), (['80'], 'perak'), (['79'], 'perunggu')],
 (4, 0): [(['ya', '0'], 'boleh pinjam\nlayanan selesai'), (['ya', '5'], 'batas pinjam penuh\nlayanan selesai'), (['tidak', '5'], 'daftar dulu\nlayanan selesai'), (['tidak', '0'], 'daftar dulu\nlayanan selesai')],
 (4, 2): [(['8O'], 'bukan bilangan bulat'), (['250'], 'di luar rentang 0-100'), (['-3'], 'bukan bilangan bulat'), ([''], 'bukan bilangan bulat'),
          (['100'], 'nilai diterima: 100'), (['101'], 'di luar rentang 0-100'), (['1.5'], 'bukan bilangan bulat'), (['  7'], 'nilai diterima: 7'),
          # W11-F05: batas panjang 3 karakter sebelum int()
          (['0085'], 'terlalu panjang'), (['085'], 'nilai diterima: 85'), (['999'], 'di luar rentang 0-100'), (['9' * 5000], 'terlalu panjang'), (['0' * 5000 + '1'], 'terlalu panjang')],
 (4, 4): [(['kapur'], 'data rusak'), (['kapur;1a'], 'data rusak'), (['kapur;0'], 'data rusak'),
          (['kapur;12345'], 'data rusak'), (['kapur;9999'], 'data sah: kapur 9999'), (['kapur;' + '9' * 5000], 'data rusak'), (['kapur;'], 'data rusak')],
 (4, 5): [(['biru'], "{'merah': 10, 'biru': 10}")],
 (4, 6): [(['Ani;16'], "sudah terdaftar\n{'Ani': 14}"), (['Citra;12'], "ditolak\n{'Ani': 14}"), (['Dodi'], "ditolak\n{'Ani': 14}"),
          (['Eka;1x'], "ditolak\n{'Ani': 14}"), (['Fitri;13'], "{'Ani': 14, 'Fitri': 13}"), (['Gita;18'], "ditolak\n{'Ani': 14}"),
          (['Fajar;015'], "ditolak\n{'Ani': 14}"), (['Hana;' + '1' * 5000], "ditolak\n{'Ani': 14}")],
}
O = lambda s: ('out', s)
E = lambda t, ln: ('err', t, ln, '')
def p(*exprs): return 'print(' + ', '.join(exprs) + ')\n'
EXTRA = [
 # les-01
 ('l1 tabel operator', p('4 + 4 == 8', '12 != 21', '15 < 15', '15 <= 15', '3 > -3', '68 >= 70'), O('True True False True True False')),
 ('l1 tabel beda tipe', p('8 == "8"', '8 != "8"', '3 == 3.0'), O('False True True')),
 ('l1 10 > "9"', 'x = 10 > "9"\n', E('TypeError', 1)),
 ('l1 kode karakter', p('ord(" ")', 'ord("0")', 'ord("9")', 'ord("A")', 'ord("Z")', 'ord("a")', 'ord("z")', 'ord("K")', 'ord("1")', 'ord("2")', 'ord("i")', 'ord("B")', 'ord("b")'),
  O('32 48 57 65 90 97 122 75 49 50 105 66 98')),
 ('l1 urutan ASCII spasi<digit<besar<kecil', p('" " < "0" < "9" < "A" < "Z" < "a" < "z"'), O('True')),
 ('l1 latihan 1', p('12 > 12', '12 >= 12', '4 != 4.0', '-2 < -1', '3 * 4 == 12'), O('False True False True True')),
 ('l1 latihan 2', p('"Mawar" == "mawar"', '"Mawar".upper() == "MAWAR"', '"Bandung" < "bandung"', '"9" > "10"'), O('False True True True')),
 ('l1 latihan 2e', 'x = 9 > "10"\n', E('TypeError', 1)),
 ('l1 latihan 3', 'x = input()\nprint(x == 40, int(x) == 40)\n', O('False True'), ['40']),
 ('l1 latihan 4', p('"ra" in "Surabaya"', '"Ra" not in "Surabaya"', '3 not in [1, 2, 3]', '"a" in {"a": 0}'), O('True True False True')),
 ('l1 latihan 5', 'nama = "Ani"\nprint(nama != "")\nnama = ""\nprint(nama != "")\n', O('True\nFalse')),
 ('l1 cek', p('"Zara" < "ali"'), O('True')),
 ('l1 miskonsepsi', p('5 >= 5', '5 > 5', '"25" < "100"', 'True == 1'), O('True False False True')),
 ('l1 miskonsepsi 8 < "9"', 'x = 8 < "9"\n', E('TypeError', 1)),
 # les-02
 ('l2 tabel kebenaran', 'print(False and False, False or False)\nprint(False and True, False or True)\nprint(True and False, True or False)\nprint(True and True, True or True)\nprint(not False, not True)\n',
  O('False False\nFalse True\nFalse True\nTrue True\nTrue False')),
 ('l2 latihan 1', p('True and not False', 'False or not True', 'not (True and False)', 'not True or True'), O('True False True True')),
 ('l2 latihan 3a', 'n = 0\nprint(n != 0 and 10 / n > 2)\n', O('False')),
 ('l2 latihan 3b', 'n = 0\nprint(10 / n > 2 and n != 0)\n', E('ZeroDivisionError', 2)),
 ('l2 latihan 3c', 'n = 0\nprint(n == 0 or 10 / n > 2)\n', O('True')),
 ('l2 cek 1 aman', 'teks = ""\nprint(teks != "" and teks[0] == "A")\n', O('False')),
 ('l2 cek 1 ditukar', 'teks = ""\nprint(teks[0] == "A" and teks != "")\n', E('IndexError', 2)),
 ('l2 or mengembalikan operand', p('"" or "kosong"', '0 or 5', '3 and 0'), O('kosong 5 0')),
 ('l2 not selalu bool', p('type(not 5)', 'not ""'), O("<class 'bool'> True")),
 # les-03
 ('l3 elif kondisi sesudahnya tidak dihitung', 'km = 10\nif km >= 40:\n    print("jauh")\nelif km >= 10:\n    print("sedang")\nelif 1 // 0 >= 1:\n    print("dekat")\n', O('sedang')),
 ('l3 kode setelah SyntaxError tidak dijalankan', 'print("sebelum")\nif x = 1:\n    print("a")\n', E('SyntaxError', 2)),
 ('l3 tanpa titik dua', 'jam = 5\nif jam < 12\n    print("pagi")\n', E('SyntaxError', 2)),
 ('l3 latihan 3 diperbaiki', 'suhu_air = int(input())\nif suhu_air == 100:\n    print("mendidih")\n', O('mendidih'), ['100']),
 ('l3 dua if terpisah lalu elif', 'km = 55\nif km >= 40:\n    print("jauh")\nelif km >= 10:\n    print("sedang")\n', O('jauh')),
 ('l3 tabel batas >=', 'for km in (39, 40, 41):\n    print("jauh" if km >= 40 else "sedang")\n', O('sedang\njauh\njauh')),
 ('l3 tabel batas >', 'for km in (39, 40, 41):\n    print("jauh" if km > 40 else "sedang")\n', O('sedang\nsedang\njauh')),
 ('l3 if nama setara nama != ""', 'for nama in ("", "a", " ", "Ani"):\n    print(bool(nama) == (nama != ""))\n', O('True\nTrue\nTrue\nTrue')),
 # les-04
 ('l4 tanpa if k in d → KeyError', 'poin = {"merah": 10}\ntim = "kuning"\npoin[tim] = poin[tim] + 3\n', E('KeyError', 3)),
 ('l4 manual W10 lalu int → ValueError', 'teks = "8O"\nprint(teks.isdigit())\nn = int(teks)\n', ('err', 'ValueError', 3, 'False')),
 ('l4 latihan 4a', 't = "x"\nif int(t) > 0 and t.isdigit():\n    print(1)\n', E('ValueError', 2)),
 ('l4 latihan 4b', 't = "x"\nif t.isdigit() and int(t) > 0:\n    print(1)\nprint("aman")\n', O('aman')),
 ('l4 latihan 4c', 't = "x"\nif t.isdigit() or int(t) > 0:\n    print(1)\n', E('ValueError', 2)),
 ('l4 latihan 4b digit panjang → ValueError', 't = "9" * 5000\nif t.isdigit() and int(t) > 0:\n    print(1)\n', E('ValueError', 2)),
 ('l4 latihan 4d bukan angka', 't = "x"\nif t.isdigit() and len(t) <= 3 and int(t) > 0:\n    print(1)\nprint("aman")\n', O('aman')),
 ('l4 latihan 4d digit panjang', 't = "9" * 5000\nif t.isdigit() and len(t) <= 3 and int(t) > 0:\n    print(1)\nprint("aman")\n', O('aman')),
 ('l4 batas int(): 4300 digit berhasil', 'x = int("9" * 4300)\nprint(len(str(x)) == 4300)\n', O('True')),
 ('l4 batas int(): 4301 digit → ValueError', 'x = int("9" * 4301)\n', E('ValueError', 1)),
 ('l4 batas int(): nol di depan ikut dihitung', 'x = int("0" * 4301)\n', E('ValueError', 1)),
 ('l4 bagian[1] tanpa len → IndexError', 'bagian = "kapur".split(";")\nprint(bagian[1])\n', E('IndexError', 2)),
 ('l4 int menerima spasi tepi', p('int(" 12 ")', 'int("5 ")'), O('12 5')),
 ('l4 batas domain ²', 'print("²".isdigit())\nx = int("²")\n', ('err', 'ValueError', 2, 'True')),
 ('l4 isdigit menolak - dan titik', p('"-3".isdigit()', '"1.5".isdigit()', '"".isdigit()'), O('False False False')),
]
# klaim kesetaraan logika: diperiksa menyeluruh pada domain kecil (bool × bool × bool, bilangan)
EQUIV = [
 ('l2 p or q and r', ['p', 'q', 'r'], [True, False], 'p or q and r', 'p or (q and r)'),
 ('l2 not p and q', ['p', 'q'], [True, False], 'not p and q', '(not p) and q'),
 ('l2 not n < 4 or m == 0', ['n', 'm'], [0, 3, 4, 7], 'not n < 4 or m == 0', '(not (n < 4)) or (m == 0)'),
 ('l2 a < 3 or b > 7 and not c', ['a', 'b', 'c'], [0, 3, 8, True, False], 'a < 3 or b > 7 and not c', '(a < 3) or ((b > 7) and (not c))'),
 ('l2 not a == b', ['a', 'b'], [0, 1, 2, True, False], 'not a == b', 'not (a == b)'),
 ('l2 berantai 0 <= n <= 100', ['n'], [-1, 0, 50, 100, 101, 105], '0 <= n <= 100', '0 <= n and n <= 100'),
 ('l2 berantai 0 <= n >= 100', ['n'], [-1, 0, 50, 100, 105], '0 <= n >= 100', '0 <= n and n >= 100'),
 ('l2 De Morgan or', ['p', 'q'], [True, False], 'not (p or q)', 'not p and not q'),
 ('l2 De Morgan and', ['p', 'q'], [True, False], 'not (p and q)', 'not p or not q'),
 ('l2 De Morgan rentang', ['n'], list(range(0, 31)), 'not (n >= 10 and n <= 20)', 'n < 10 or n > 20'),
 ('l2 not x in d', ['x'], ['a', 'b', 'c'], 'not x in {"a": 1, "b": 2}', 'x not in {"a": 1, "b": 2}'),
 ('l2 latihan 2a', ['a', 'b', 'c'], [True, False], 'a or b and c', 'a or (b and c)'),
 ('l2 latihan 2b', ['x', 'y'], [0, 3, 5, True, False], 'not x < 3 and y', '(not (x < 3)) and y'),
 ('l2 latihan 2c', ['p', 'q', 'r'], [True, False], 'p and q or not r', '(p and q) or (not r)'),
 ('l2 latihan 4', ['nilai'], list(range(-5, 110)), 'not (nilai >= 60 and nilai <= 100)', 'nilai < 60 or nilai > 100'),
 ('l2 latihan 5', ['n'], list(range(60, 100)), '75 <= n and n < 85', '75 <= n < 85'),
 ('l3 elif km >= 10 setara km >= 10 and km < 40 (setelah km >= 40 False)', ['km'], list(range(0, 60)),
  '(not km >= 40) and km >= 10', '(not km >= 40) and km >= 10 and km < 40'),
 ('l4 bersarang tanpa else ≡ and', ['anggota', 'pinjaman'], (['ya', 'tidak', ''], [0, 2, 3, 5]), 'NESTED', 'anggota == "ya" and pinjaman < 3'),
]
# kesalahan indentasi (pelajaran 3 §3): jenis IndentationError, subkelas SyntaxError
INDENT = [('l3 baris di bawah if tidak menjorok', 'jam = 5\nif jam < 12:\nprint("pagi")\n', 'IndentationError'),
          ('l3 baris menjorok tanpa if', 'jam = 5\n    print(jam)\n', 'IndentationError'),
          ('l3 indentasi 4 lalu 2', 'jam = 5\nif jam < 12:\n    print("a")\n  print("b")\n', 'IndentationError')]

def equiv_cases():
    out = []
    for label, names, dom, a, b in EQUIV:
        code = ''
        prod = list(itertools.product(*dom)) if a == 'NESTED' else list(itertools.product(dom, repeat=len(names)))
        for vals in prod:
            pre = ''.join(f'{n} = {v!r}; ' for n, v in zip(names, vals))
            if a == 'NESTED':
                code += f'{pre}r = False\n' + f'if anggota == "ya":\n    if pinjaman < 3:\n        r = True\n' + f'print(r == ({b}))\n'
            else:
                code += f'{pre}print(({a}) == ({b}))\n'
        n = len(prod)
        out.append((label, code, [], ('out', '\n'.join(['True'] * n))))
    return out

def main():
    require()
    cases = []
    for i in range(1, 5):
        t = open(f'{L}les-0{i}.md', encoding='utf-8').read()
        parts = re.findall(r'```(python|text)\n(.*?)```', t, re.S)
        j = -1
        for k, (lang, body) in enumerate(parts):
            if lang != 'python': continue
            j += 1; code = textwrap.dedent(body)
            stdin, exp = SPEC.get((i, j), ([], None))
            if exp is None:
                nxt = parts[k + 1] if k + 1 < len(parts) and parts[k + 1][0] == 'text' else None
                if nxt is None: print(f'  TANPA HARAPAN les-0{i} blok {j}'); return 1
                exp = ('out', norm(textwrap.dedent(nxt[1])))
            cases.append((f'les-0{i} blok {j}', code, stdin, exp))
            for s2, o2 in MULTI.get((i, j), []): cases.append((f'les-0{i} blok {j} {s2}', code, s2, ('out', o2)))
    for e in EXTRA:
        cases.append((e[0], e[1], e[3] if len(e) > 3 else [], e[2]))
    cases += equiv_cases()
    fails = n = 0
    for ver, py in PYS.items():
        for label, code, stdin, exp in cases:
            res = run(py, code, stdin); n += 1
            if not judge(res, exp): fails += 1; print(f'  GAGAL [{ver}] {label}: {res} ≠ {str(exp)[:120]}')
        for label, code, want in INDENT:
            res = run(py, code, []); n += 1
            ok = res['type'] == want
            sub = run(py, f'print(issubclass({want}, SyntaxError))\n', []); n += 1
            if not ok or sub['out'].strip() != 'True': fails += 1; print(f'  GAGAL [{ver}] {label}: {res}')
        print(f'  CPython {ver}: {len(cases) + 2 * len(INDENT)} kasus')
    print(f'TOTAL {n} pemeriksaan, {fails} gagal'); return 1 if fails else 0
if __name__ == '__main__': sys.exit(main())
