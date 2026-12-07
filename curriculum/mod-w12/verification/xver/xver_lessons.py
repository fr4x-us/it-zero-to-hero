"""Lintas versi CPython 3.10–3.13: setiap blok python pelajaran W12 (keluaran tertulis di blok text berikutnya, atau harapan
eksplisit), klaim tabel, latihan, pembahasan, dan klaim teks yang dapat dijalankan. Blok SENGAJA-SALAH dinilai dari jenis error
dan nomor baris, atau dari batas waktu (perulangan yang tidak pernah berhenti)."""
import sys, os, re, textwrap, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, judge, norm, MOD, require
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
 # les-02
 ('l2 miskonsepsi range(1, 10)', 'print(list(range(1, 10))[-1])\n', O('9')),
 ('l2 tabel range', 'print(list(range(5)), list(range(4, 9)), list(range(1, 12, 3)), list(range(8, 3)))\n', O('[0, 1, 2, 3, 4] [4, 5, 6, 7, 8] [1, 4, 7, 10] []')),
 ('l2 banyak = akhir - awal', 'print(len(range(4, 9)) == 9 - 4)\n', O('True')),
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
    fails = n = 0
    for ver, py in PYS.items():
        for label, code, stdin, exp in cases:
            n += 1
            if exp == T:
                if not run_timeout(py, code): fails += 1; print(f'  GAGAL [{ver}] {label}: berhenti, padahal diklaim tidak pernah berhenti')
                continue
            res = run(py, code, stdin)
            if not judge(res, exp): fails += 1; print(f'  GAGAL [{ver}] {label}: {res} ≠ {str(exp)[:120]}')
        print(f'  CPython {ver}: {len(cases)} kasus')
    print(f'TOTAL {n} pemeriksaan, {fails} gagal'); return 1 if fails else 0

if __name__ == '__main__': sys.exit(main())
