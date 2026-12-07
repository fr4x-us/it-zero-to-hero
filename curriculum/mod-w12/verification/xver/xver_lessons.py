"""Lintas versi CPython 3.10–3.13: setiap blok python pelajaran W12 (keluaran tertulis di blok text berikutnya, atau harapan
eksplisit), klaim tabel, latihan, pembahasan, dan klaim teks yang dapat dijalankan. Blok SENGAJA-SALAH dinilai dari jenis error
dan nomor baris, atau dari batas waktu (perulangan yang tidak pernah berhenti)."""
import sys, os, re, textwrap, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, require, finish
L = os.path.join(MOD, 'lessons') + '/'
O = lambda s: ('out', s)
E = lambda t, ln, before='': ('err', t, ln, before)
T = ('timeout',)
# (pelajaran, blok): (stdin, harapan); harapan None = ambil dari blok text berikutnya
SPEC = {
 (1, 4): ([], T), (1, 5): (['3', '50'], None), (1, 6): (['12', '30', '8', '0'], None), (1, 7): ([], T),
 (3, 5): ([], E('NameError', 7)), (3, 10): ([], O('12\nNone')), (3, 11): ([], O('')),
 (4, 0): ([], E('IndexError', 4, '70\n80')), (4, 1): ([], E('IndexError', 2)), (4, 5): ([], E('KeyError', 3)),
}
MULTI = {
 (1, 5): [(['60', '50'], 'jam: 0\njumlah akhir: 60'), (['5', '40'], 'jam: 3\njumlah akhir: 40'), (['7', '100'], 'jam: 4\njumlah akhir: 112'), (['100', '100'], 'jam: 0\njumlah akhir: 100')],
 (1, 6): [(['0'], 'banyak: 0\njumlah: 0')],
}
EXTRA = [
 # les-01
 ('l1 tabel penelusuran: n diperiksa 2, 6, 10, 14, 18', 'n = 2\nwhile n < 15:\n    print(n)\n    n = n + 4\nprint(n)\n', O('2\n6\n10\n14\n18')),
 ('l1 x =+ 5 mengganti nilai', 'x = 8\nx =+ 5\nprint(x)\n', O('5')),
 ('l1 += sama dengan x = x + a', 'x = 8\ny = 8\nx += 5\ny = y + 5\nprint(x == y)\n', O('True')),
 ('l1 latihan 1', 'n = 30\nwhile n > 8:\n    n -= 7\nprint(n)\n', O('2')),
 ('l1 latihan 1 tabel', 'n = 30\nwhile n > 8:\n    print(n)\n    n -= 7\nprint(n)\n', O('30\n23\n16\n9\n2')),
 ('l1 latihan 2 nol kali', 'k = 7\nwhile k < 4:\n    print("coba")\n    k += 1\nprint("x")\n', O('x')),
 ('l1 latihan 4 diperbaiki', 'sisa = 10\nwhile sisa > 0:\n    sisa -= 2\nprint(sisa)\n', O('0')),
 ('l1 k += 1 untuk k > 0 tidak berhenti', 'k = 10\nwhile k > 0:\n    k += 1\n', T),
 # W12-F01/N03: lima keadaan berhenti while (les-01 §5 tabel, concept s01, spec act-01) dan for yang diakhiri return, dijalankan
 ('N03 kondisi False sejak awal, badan menjauhi batas: 0 putaran, berhenti', 'n = 5\nputaran = 0\nwhile n < 3:\n    n += 1\n    putaran += 1\nprint(n, putaran)\n', O('5 0')),
 ('N03 kondisi menjadi False setelah beberapa putaran', 'n = 0\nputaran = 0\nwhile n < 3:\n    n += 1\n    putaran += 1\nprint(n, putaran)\n', O('3 3')),
 ('N03 return di dalam fungsi menghentikan while yang kondisinya tetap True', 'def f(x):\n    while x > 0:\n        if x == 7:\n            return "berhenti oleh return"\n    return "kondisi False"\n\nprint(f(7))\n', O('berhenti oleh return')),
 ('N03 tanpa return, while yang sama tidak berhenti', 'def f(x):\n    while x > 0:\n        if x == 7:\n            return "berhenti oleh return"\n    return "kondisi False"\n\nprint(f(5))\n', T),
 ('N03 error menghentikan while yang kondisinya selalu True', 'data = [1, 2]\ni = 0\nwhile i >= 0:\n    print(data[i])\n    i += 1\n', E('IndexError', 4, '1\n2')),
 ('N03 kondisi True, variabel menjauhi batas, tanpa return/error: tidak berhenti', 'n = 0\nwhile n < 3:\n    n -= 1\n', T),
 ('N03 kondisi True, variabel tidak diubah: tidak berhenti', 'n = 0\nwhile n < 3:\n    x = n\n', T),
 ('N03 for diakhiri lebih awal oleh return', 'def pertama(d):\n    for x in d:\n        return x\n    return -1\n\nprint(pertama([4, 5, 6]), pertama([]))\n', O('4 -1')),
 # les-02
 ('l2 miskonsepsi range(1, 10)', 'print(list(range(1, 10))[-1])\n', O('9')),
 ('l2 tabel range', 'print(list(range(5)), list(range(4, 9)), list(range(1, 12, 3)), list(range(8, 3)))\n', O('[0, 1, 2, 3, 4] [4, 5, 6, 7, 8] [1, 4, 7, 10] []')),
 # W12-F05: banyak bilangan range(awal, akhir) (langkah 1) = akhir - awal bila awal < akhir, 0 bila awal >= akhir; range(n) = n bila n > 0, selain itu 0
 ('l2 F05 awal < akhir: range(4, 9) → 5 = 9 - 4', 'print(len(list(range(4, 9))), 9 - 4)\n', O('5 5')),
 ('l2 F05 awal == akhir: range(5, 5) → 0', 'print(len(list(range(5, 5))))\n', O('0')),
 ('l2 F05 awal > akhir: range(8, 3) → 0 (akhir - awal = -5 tidak berlaku)', 'print(len(list(range(8, 3))), 3 - 8)\n', O('0 -5')),
 ('l2 F05 menyeluruh -3..12 × -3..12 dan range(n) -3..9; range(1, n + 1) untuk n = 0 kosong', 'ok = True\nfor a in range(-3, 13):\n    for b in range(-3, 13):\n        if len(list(range(a, b))) != (b - a if a < b else 0):\n            ok = False\nfor n in range(-3, 10):\n    if len(list(range(n))) != (n if n > 0 else 0):\n        ok = False\nprint(ok, list(range(1, 0 + 1)), list(range(1, 12, 3)))\n', O('True [] [1, 4, 7, 10]')),
 ('l2 total = 0 di dalam perulangan', 'nilai = [80, 74, 75, 90]\nfor n in nilai:\n    total = 0\n    total += n\nprint(total)\n', O('90')),
 ('l2 nilai awal 0 untuk selisih negatif', 'selisih = [-4, -1, -7]\nterbesar = 0\nfor x in selisih:\n    if x > terbesar:\n        terbesar = x\nprint(terbesar)\n', O('0')),
 ('l2 data[0] pada list kosong', 'data = []\nx = data[0]\n', E('IndexError', 2)),
 ('l2 bersarang: 2 x 3 = 6 baris', 'n = 0\nfor i in range(1, 3):\n    for j in range(1, 4):\n        n += 1\nprint(n)\n', O('6')),
 ('l2 i += 1 di badan for tidak mengubah putaran', 'for i in range(3):\n    print(i)\n    i += 1\n', O('0\n1\n2')),
 ('l2 latihan 1', 'print(list(range(6)), list(range(3, 7)), list(range(0, 11, 5)), list(range(9, 2)))\n', O('[0, 1, 2, 3, 4, 5] [3, 4, 5, 6] [0, 5, 10] []')),
 ('l2 latihan 2', 'n = 0\nfor huruf in "lalala":\n    if huruf == "l":\n        n += 1\nprint(n)\n', O('3')),
 ('l2 latihan 3', 'for i in range(1, 3):\n    for j in range(2, 4):\n        print(i, j)\n', O('1 2\n1 3\n2 2\n2 3')),
 ('l2 latihan 4', 'berat = [3, 9, 6]\ntotal = 0\nfor b in berat:\n    if b > 6:\n        total += b\nprint(total)\n', O('9')),
 ('l2 latihan 5', 'waktu = [60, 60]\ntotal = 0\nbanyak = 0\ntercepat = waktu[0]\nfor w in waktu:\n    total += w\n    banyak += 1\n    if w < tercepat:\n        tercepat = w\nprint("banyak:", banyak)\nprint(f"rata-rata: {total / banyak:.1f} detik")\nprint("tercepat:", tercepat)\n', O('banyak: 2\nrata-rata: 60.0 detik\ntercepat: 60')),
 # les-03
 ('l3 keliling(3 + 1, 5) * 2 = 36 (diagram)', 'def keliling(p, l):\n    return 2 * (p + l)\n\nprint(keliling(3 + 1, 5) * 2)\n', O('36')),
 ('l3 latihan 1', 'def keliling(p, l):\n    return 2 * (p + l)\n\nprint(keliling(2, 3) * 2)\nprint(keliling(3, 2))\n', O('20\n10')),
 ('l3 return False di dalam perulangan', 'def ada_negatif(data):\n    for x in data:\n        if x < 0:\n            return True\n        return False\n\nprint(ada_negatif([4, -1, 7]))\nprint(ada_negatif([2, -5]))\n', O('False\nFalse')),
 ('l3 baris setelah return tidak dijalankan', 'def f(x):\n    return x\n    print("tidak")\n\nprint(f(3))\n', O('3')),
 ('l3 latihan 4', 'def jumlah_karakter(teks, c):\n    jumlah = 0\n    for huruf in teks:\n        if huruf == c:\n            jumlah += 1\n    return jumlah\n\nprint(jumlah_karakter("banyak", "a"), jumlah_karakter("", "a"))\n', O('2 0')),
 ('l3 nilai kembali bertipe list, bukan teks', 'def genap_saja(data):\n    hasil = []\n    for x in data:\n        if x % 2 == 0:\n            hasil.append(x)\n    return hasil\n\nprint(type(genap_saja([3, 8, 6, 1])) == type([]), genap_saja([3, 8, 6, 1]) == "[8, 6]")\n', O('True False')),
 # les-04
 ('l4 total_genap versi rusak: [3, 8] lulus, [2, 3] gagal', 'def total_genap(data):\n    total = 0\n    for i in range(1, len(data)):\n        if data[i] % 2 == 0:\n            total += data[i]\n    return total\n\nprint(total_genap([3, 8]), total_genap([2, 3]))\n', O('8 0')),
 ('l4 total_genap diperbaiki', 'def total_genap(data):\n    total = 0\n    for i in range(len(data)):\n        if data[i] % 2 == 0:\n            total += data[i]\n    return total\n\nprint(total_genap([4, 7, 6]), total_genap([2, 3]), total_genap([3, 8]), total_genap([]), total_genap([1, 3]))\n', O('10 2 8 0 0')),
 ('l4 latihan 2', 'def total_genap(data):\n    total = 0\n    for i in range(1, len(data)):\n        if data[i] % 2 == 0:\n            total += data[i]\n    return total\n\nprint(total_genap([]), total_genap([6, 1]), total_genap([1, 6]))\n', O('0 0 6')),
 ('l4 hitung_kurang: hanya range diperbaiki', 'def hitung_kurang(data, batas):\n    jumlah = 0\n    for x in data:\n        if x <= batas:\n            jumlah += 1\n    return jumlah\n\nprint(hitung_kurang([5, 9, 2], 4), hitung_kurang([3, 1, 8], 3), hitung_kurang([], 4))\n', O('1 2 0')),
 ('l4 hitung_kurang: hanya < diperbaiki', 'def hitung_kurang(data, batas):\n    jumlah = 0\n    for i in range(len(data) - 1):\n        if data[i] < batas:\n            jumlah += 1\n    return jumlah\n\nprint(hitung_kurang([5, 9, 2], 4), hitung_kurang([3, 1, 8], 3), hitung_kurang([], 4))\n', O('0 1 0')),
 ('l4 nilai[0] menghilangkan error tetapi hasil salah', 'nilai = [70, 80]\ni = 0\nwhile i <= len(nilai):\n    print(nilai[0])\n    i += 1\n', O('70\n70\n70')),
 ('l4 latihan 4: i < len + 1 sama dengan <=', 'nilai = [70, 80]\ni = 0\nwhile i < len(nilai) + 1:\n    print(nilai[i])\n    i += 1\n', E('IndexError', 4, '70\n80')),
 ('l4 while i < len(nilai) benar', 'nilai = [70, 80]\ni = 0\nwhile i < len(nilai):\n    print(nilai[i])\n    i += 1\n', O('70\n80')),
 ('l4 latihan 3: kasus uji terbesar menangkap nilai awal 0', 'def terbesar_rusak(data):\n    t = 0\n    for x in data:\n        if x > t:\n            t = x\n    return t\n\ndef terbesar(data):\n    t = data[0]\n    for x in data:\n        if x > t:\n            t = x\n    return t\n\nprint(terbesar([3, 9, 4]), terbesar([9, 2]), terbesar([-5, -2]), terbesar_rusak([-5, -2]))\n', O('9 9 -2 0')),
 ('l4 print penelusuran tidak mengubah nilai kembali', 'def f(data):\n    t = 0\n    for x in data:\n        print("x =", x)\n        t += x\n    return t\n\ndef g(data):\n    t = 0\n    for x in data:\n        t += x\n    return t\n\nprint(f([1, 2]) == g([1, 2]))\n', O('x = 1\nx = 2\nTrue')),
]

# W12-F04: tabel penelusuran "| `v` sebelum diperiksa | `kondisi` | ... |" dicocokkan dengan pemeriksaan kondisi yang DIJALANKAN pada
# program pelajaran yang memuat `while kondisi:` (tepat satu blok); stdin per kondisi bila programnya membaca masukan.
TRACE_STDIN = {'jumlah < batas': ['3', '50']}
# Penelusuran berbentuk teks: "`v` diperiksa dengan nilai A, B, ... (True) lalu Z (False)"
TEXT_TRACE_PROG = {('les-01', 'n'): 'n = 30\nwhile n > 8:\n    n -= 7\nprint(n)\n'}
def trace_tables():
    out = []   # (label, program, stdin, var, kondisi, baris [(nilai, bool)])
    for i in range(1, 5):
        t = open(f'{L}les-0{i}.md', encoding='utf-8').read()
        blocks = [textwrap.dedent(b) for b in re.findall(r'```python\n(.*?)```', t, re.S)]
        for m in re.finditer(r'^\| `(\w+)` sebelum diperiksa \| `([^`]+)` \|.*\n\|[-| ]+\|\n((?:\|.*\|\n)+)', t, re.M):
            var, cond, body = m.group(1), m.group(2), m.group(3)
            rows = [(int(r.split('|')[1].strip()), r.split('|')[2].strip().strip('`')) for r in body.strip().split('\n')]
            progs = [b for b in blocks if f'while {cond}:' in b and not b.startswith('# SENGAJA-SALAH')]
            out.append((f'les-0{i} tabel penelusuran `{cond}`', progs, TRACE_STDIN.get(cond, []), var, cond, rows))
    for f in [f'{L}les-0{i}.md' for i in range(1, 5)] + [os.path.join(MOD, 'remedial/remedial.md')]:
        t = open(f, encoding='utf-8').read(); key = os.path.basename(f)[:-3]
        blocks = [textwrap.dedent(b) for b in re.findall(r'```python\n(.*?)```', t, re.S)]
        for m in re.finditer(r'`(\w+)` diperiksa dengan nilai ([\d, ]+) \(True\),?\s+lalu (\d+) \(False\)', t):
            var = m.group(1); vals = [int(x) for x in m.group(2).replace(',', ' ').split()]; last = int(m.group(3))
            prog = TEXT_TRACE_PROG.get((key, var)) or next((b for b in blocks if re.search(rf'^while {var} ', b, re.M)), None)
            cond = re.search(r'^while (.+):$', prog, re.M).group(1) if prog else None
            out.append((f'{key} teks penelusuran `{var}`', [prog] if prog else [], [], var, cond, [(v, 'True') for v in vals] + [(last, 'False')]))
    return out
def instrument(prog, var, cond):
    return prog.replace(f'while {cond}:\n', f'while True:\n    print("@@", {var}, {cond})\n    if not ({cond}):\n        break\n', 1)
def check_trace(py, progs, stdin, var, cond, rows):
    if len(progs) != 1: return f'program dengan while {cond} ditemukan {len(progs)} (harus 1)'
    r = run(py, instrument(progs[0], var, cond), stdin)
    got = [(int(l.split()[1]), l.split()[2]) for l in r['out'].splitlines() if l.startswith('@@ ')]
    return None if got == rows else f'tabel {rows} ≠ dijalankan {got}'

def run_timeout(py, code, secs=2):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'program.py'); open(p, 'w', encoding='utf-8').write(code)
        try:
            subprocess.run([py, '-I', '-B', p], capture_output=True, timeout=secs, cwd=d, stdin=subprocess.DEVNULL); return False
        except subprocess.TimeoutExpired:
            return True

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
    for e in EXTRA: cases.append((e[0], e[1], [], e[2]))
    traces = trace_tables()
    if len(traces) < 4: print(f'  GAGAL: hanya {len(traces)} tabel/teks penelusuran ditemukan (harapan ≥ 4)'); return 1
    counts, fails = {}, {}
    for ver, py in PYS.items():
        for label, progs, stdin, var, cond, rows in traces:
            counts[ver] = counts.get(ver, 0) + 1; err = check_trace(py, progs, stdin, var, cond, rows)
            if err: fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label}: {err}')
            elif ver == list(PYS)[0]: print(f'  OK {label}: {len(rows)} pemeriksaan kondisi cocok')
        for label, code, stdin, exp in cases:
            counts[ver] = counts.get(ver, 0) + 1
            if exp == T:
                if not run_timeout(py, code): fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label}: berhenti, padahal diklaim tidak pernah berhenti')
                continue
            res = run(py, code, stdin)
            if not judge(res, exp): fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label}: {res} ≠ {str(exp)[:120]}')
        print(f'  CPython {ver}: {len(cases) + len(traces)} kasus')
    finish(counts, fails)

if __name__ == '__main__': sys.exit(main())
