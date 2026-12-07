"""Bukti klasifikasi semantik QC-13 W12 (aturan W11-F02 diterapkan sejak produksi), lintas CPython 3.10–3.13.

Aturan: sebuah lokasi `kuat` hanya bila model miskonsepsi konsep itu, yang DIJALANKAN, memberi hasil BERBEDA dari kunci pada butir
itu. Lokasi lab/proyek dicatat `lemah`: program alternatif yang TIDAK memakai konstruksi konsep tetap lulus fixture yang sama
(bukti di bagian 2). Tidak ada pemeriksaan struktur kode yang ditambahkan pada penilaian (D-33 CR-2)."""
import os, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, run, norm, MOD, require, finish
from xver_graded import passes, call
ld = lambda p: yaml.safe_load(open(os.path.join(MOD, p), encoding='utf-8'))
T = {s: {v['variant_id'][-2:]: v for v in ld(f'theory/items/{s}.yaml')['variants']} for s in ('s01', 's02', 's03', 's05', 's08', 's09', 's10', 's11', 's13', 's14', 's15', 's16', 's17', 's19', 's20')}
def sub(code, *pairs):
    for a, b in pairs:
        assert a in code, (a, code[:60]); code = code.replace(a, b)
    return code
cases = []   # (label, kind, data, harapan_berbeda)
def model(concept, s, x, alt, differs=True):
    code = T[s][x]['code']; cases.append((f'{concept} teori {s} {x}: model {"≠" if differs else "="} kunci', 'model', (code, alt(code), T[s][x].get('input_lines') or []), differs))

# ---- 1. bukti teori `kuat` (model miskonsepsi dijalankan, ≠ kunci)
# c1 nol putaran: model do-while (badan dulu)
model('c1', 's03', 'vA', lambda c: c.replace('n = 10\n', 'n = 10\nprint("ulang")\nn += 1\n', 1))
model('c1', 's03', 'vB', lambda c: c.replace('stok = 0\n', 'stok = 0\nprint("jual")\nstok -= 1\n', 1))
# c3 banyak putaran / nilai akhir: model "berhenti sebelum melewati batas"
model('c3', 's01', 'vA', lambda c: sub(c, ('while n < 10:', 'while n + 3 < 10:')))
model('c3', 's01', 'vB', lambda c: sub(c, ('while n > 5:', 'while n - 4 > 5:')))
model('c3', 's02', 'vA', lambda c: sub(c, ('while i <= 4:', 'while i + 1 <= 4:')))
model('c3', 's02', 'vB', lambda c: sub(c, ('while sisa >= 5:', 'while sisa - 5 >= 5:')))
# c4 urutan kiri ke kanan: model "kecocokan terakhir"/"dari kanan"
model('c4', 's17', 'vA', lambda c: sub(c, ('            return i\n    return -1\n', '            hasil = i\n    return hasil\n'), ('    for i in range(len(data)):', '    hasil = -1\n    for i in range(len(data)):')))
model('c4', 's17', 'vB', lambda c: sub(c, ('            return i\n    return -1\n', '            hasil = i\n    return hasil\n'), ('    for i in range(len(teks)):', '    hasil = -1\n    for i in range(len(teks)):')))
# c5 batas akhir range tidak ikut: model inklusif
model('c5', 's05', 'vA', lambda c: sub(c, ('range(3, 8)', 'range(3, 9)')))
model('c5', 's05', 'vB', lambda c: sub(c, ('range(10, 15)', 'range(10, 16)')))
model('c5', 's08', 'vA', lambda c: sub(c, ('range(1, 4)', 'range(1, 5)')))
model('c5', 's08', 'vB', lambda c: sub(c, ('range(2, 5)', 'range(2, 6)')))
# c7 nilai awal akumulator sebelum perulangan: model nilai awal di luar (hasil yang dimaksud) ≠ kunci (yang di dalam)
model('c7', 's11', 'vA', lambda c: sub(c, ('for x in data:\n    jumlah = 0\n', 'jumlah = 0\nfor x in data:\n')))
model('c7', 's11', 'vB', lambda c: sub(c, ('for p in poin:\n    skor = 0\n', 'skor = 0\nfor p in poin:\n')))
# c8 += / -= dari nilai lama: model "=+ mengganti nilai"
model('c8', 's09', 'vA', lambda c: sub(c, ('x += 3', 'x = +3'), ('x -= 2', 'x = -2')))
model('c8', 's09', 'vB', lambda c: sub(c, ('y -= 4', 'y = -4'), ('y += 7', 'y = +7')))
# c9 akumulator diperbarui setiap putaran: model "hanya nilai terakhir disimpan"
model('c9', 's10', 'vA', lambda c: sub(c, ('total += n', 'total = n')))
model('c9', 's10', 'vB', lambda c: sub(c, ('total += h', 'total = h')))
# c10 argumen menurut posisi: model argumen tertukar
model('c10', 's13', 'vB', lambda c: sub(c, ('kurangi(10, 3)', 'kurangi(3, 10)')))
# c11 return mengirim nilai/menghentikan fungsi: model "print sama dengan return" (s14) dan "return tidak menghentikan" (s17)
model('c11', 's14', 'vA', lambda c: sub(c, ('    print(a + b)\n', '    print(a + b)\n    return a + b\n')))
model('c11', 's14', 'vB', lambda c: sub(c, ('    print("Halo", nama)\n', '    print("Halo", nama)\n    return "Halo " + nama\n')))
model('c11', 's17', 'vA', lambda c: sub(c, ('            return i\n    return -1\n', '            hasil = i\n    return hasil\n'), ('    for i in range(len(data)):', '    hasil = -1\n    for i in range(len(data)):')))
model('c11', 's17', 'vB', lambda c: sub(c, ('            return i\n    return -1\n', '            hasil = i\n    return hasil\n'), ('    for i in range(len(teks)):', '    hasil = -1\n    for i in range(len(teks)):')))
# c12 nilai kembali menggantikan pemanggilan: model operasi pemanggil masuk ke argumen
model('c12', 's13', 'vA', lambda c: sub(c, ('dobel(4) + 1', 'dobel(4 + 1)')))
model('c12', 's13', 'vB', lambda c: sub(c, ('kurangi(10, 3) * 2', 'kurangi(10, 3 * 2)')))
# c14 if k in d: model "else selalu" (nilai lama ditimpa nilai awal)
model('c14', 's16', 'vA', lambda c: sub(c, ('        hitung[k] += 1', '        hitung[k] = 1')))
model('c14', 's16', 'vB', lambda c: sub(c, ('        hitung[w] += 1', '        hitung[w] = 1')))
# c15 urutan sisipan: model "kunci terurut abjad" — vB membedakan, vA TIDAK (urutan kemunculan = urutan abjad)
cases.append(('c15 teori s16 vA: model abjad = kunci (tidak membedakan)', 'sorted', (T['s16']['vA']['code'],), False))
cases.append(('c15 teori s16 vB: model abjad ≠ kunci', 'sorted', (T['s16']['vB']['code'],), True))
# c15 concept s05 (W12-F03): kedua varian — model "kunci terurut abjad" dijalankan dan berbeda dari urutan sisipan
for v in ld('concept/items/s05.yaml')['variants']:
    cases.append((f'c15 concept s05 {v["variant_id"][-2:]}: model abjad ≠ urutan sisipan', 'csorted', (v['code'],), True))
# c16 penelusuran balik menunjuk baris error: model "baris for" ≠ baris yang dilaporkan
for x in ('vA', 'vB'): cases.append((f'c16 teori s19 {x}: baris error ≠ baris for', 'tbline', (T['s19'][x]['code'], 4, 3), True))

# c13 nilai kembali dikirim lewat return: model "print sama dengan return" (s14, sama dengan bukti c11)
model('c13', 's14', 'vA', lambda c: sub(c, ('    print(a + b)\n', '    print(a + b)\n    return a + b\n')))
model('c13', 's14', 'vB', lambda c: sub(c, ('    print("Halo", nama)\n', '    print("Halo", nama)\n    return "Halo " + nama\n')))
# c10 (TF-2 s15 elemen c/d dan e): model argumen tertukar — nilai parameter yang dicetak berbeda
for x, fn, cl, sw, prm in (('vA', 'luas', 'luas(3, 4)', 'luas(4, 3)', '    print(p, l)\n'), ('vB', 'selisih', 'selisih(9, 2)', 'selisih(2, 9)', '    print(a, b)\n')):
    code = T['s15'][x]['code'].replace('):\n', '):\n' + prm, 1)
    cases.append((f'c10 teori s15 {x}: model argumen tertukar ≠ kunci', 'model', (code, sub(code, (cl, sw)), []), True))
    # c11 (TF-2 s15 elemen b/c): model "return tidak menghentikan fungsi" — baris print sesudah return ikut dijalankan
    stop = 'selesai' if x == 'vA' else 'beres'; ret = '    return hasil\n' if x == 'vA' else '    return beda\n'
    cases.append((f'c11 teori s15 {x}: model return tidak menghentikan ≠ kunci', 'model', (T['s15'][x]['code'], sub(T['s15'][x]['code'], (ret, ''), (f'    print("{stop}")\n', f'    print("{stop}")\n' + ret)), []), True))
# c5 (TF-2 s06, semua opsi): model "batas akhir ikut" — himpunan pernyataan benar menurut model ≠ kunci
S06 = {'vA': [('a', (4,), [0, 1, 2, 3]), ('b', (2, 10, 3), [2, 5, 8]), ('c', (1, 5), [1, 2, 3, 4, 5]), ('d', (6, 2), []), ('e', (0, 7, 2), [0, 2, 4, 6, 8])],
       'vB': [('a', (2, 6), [2, 3, 4, 5, 6]), ('b', (3,), [0, 1, 2]), ('c', (1, 12, 4), [1, 5, 9]), ('d', (5, 15, 5), [5, 10, 15]), ('e', (9, 4), [])]}
for x, st in S06.items():
    key = ld('theory/items/s06.yaml')['variants'][0 if x == 'vA' else 1]['key']
    prog = f'st = {st!r}\nok = []\nmo = []\nfor i, a, w in st:\n    if list(range(*a)) == w:\n        ok.append(i)\n    m = list(a)\n    if len(m) == 1:\n        m[0] += 1\n    else:\n        m[1] += 1\n    if list(range(*m)) == w:\n        mo.append(i)\nprint(ok)\nprint(mo)\n'
    cases.append((f'c5 teori s06 {x}: pilihan model batas-ikut ≠ kunci {key}', 'tf2', (prog, key), True))
# c18 (s20): hanya kasus uji kunci yang membedakan versi rusak dari versi benar; model "kasus uji apa pun menunjukkan bug" salah
S20 = {'vA': ('jumlah_positif', 'range(1, len(data))', 'range(len(data))', {'a': [[3, -1, 2]], 'b': [[-4, 5, 6]], 'c': [[]], 'd': [[0, 2, 3]]}),
       'vB': ('hitung_huruf', 'range(len(teks) - 1)', 'range(len(teks))', {'a': ['adam', 'a'], 'b': ['', 'a'], 'c': ['data', 'a'], 'd': ['bola', 'o']})}
for x, (fn, bug, fix, opts) in S20.items():
    code = T['s20'][x]['code']; key = T['s20'][x]['key']
    for o, args in opts.items():
        cases.append((f'c18 teori s20 {x} opsi {o}: versi rusak {"≠" if o == key else "="} versi benar', 'fix', (code, sub(code, (bug, fix)), fn, args), o == key))

# c17/c18 concept s06 (W12-N11): semua opsi menyebut penelusuran balik yang sama, jadi bukti datang dari dua dimensi lain.
#  - print tracing: keluaran print(i) yang DIJALANKAN = urutan di opsi kunci, ≠ urutan opsi model "range ikut batas akhir / print
#    melewati error" (model B);
#  - uji ulang: perbaikan lain yang menghilangkan error DIJALANKAN dan memberi hasil ≠ kasus uji (model C salah);
#  - strategi pengetahuan parsial: A (hanya penelusuran balik) tidak menyingkirkan opsi; B dan C memilih opsi ≠ kunci; D = kunci.
import re as _re
C06 = ld('concept/items/s06.yaml')
for v in C06['variants']:
    x = v['variant_id'][-2:]; prog = v['code']; tx = {o['id']: o['text'] for o in v['options']}
    body = '        hasil += kata[i]' if 'kata[i]' in prog else '        total += data[i]'
    seqs = {L: [int(q) for q in _re.findall(r'\d+', t.split('tercetak', 1)[1].split(';', 1)[0])] for L, t in tx.items()}
    call_ = _re.search(r'Kasus uji `([^`]+)`', v['stem']).group(1)
    rt_ok = {L: 'dijalankan ulang' in t for L, t in tx.items()}
    real = seqs[v['key']]
    p_ok = {L: seqs[L] == real for L in tx}
    cases.append((f'c17 concept s06 {x}: print(i) dijalankan = urutan opsi kunci {real}', 'trace', (prog.replace(body, '        print(i)\n' + body), call_, real), True))
    bad = [L for L in tx if not p_ok[L]]
    mb = prog.replace('range(n + 1)', 'range(n + 2)').replace('range(len(data) - n, len(data) + 1)', 'range(len(data) - n, len(data) + 2)').replace(body, '        print(i)')
    cases.append((f'c17 concept s06 {x}: model B (range ikut batas akhir, print melewati error) = urutan opsi {bad} ≠ nyata', 'trace', (mb, call_, seqs[bad[0]]), True))
    cases.append((f'c17 concept s06 {x}: dua opsi urutan salah memuat urutan model yang sama', 'static', len(bad) == 2 and seqs[bad[0]] == seqs[bad[1]] != real, True))
    wrong = prog.replace('range(n + 1)', 'range(n - 1)').replace('range(len(data) - n, len(data) + 1)', 'range(len(data) - n - 1, len(data))')
    fixed = prog.replace('range(n + 1)', 'range(n)').replace('range(len(data) - n, len(data) + 1)', 'range(len(data) - n, len(data))')
    cases.append((f'c18 concept s06 {x}: perbaikan lain tanpa error memberi hasil ≠ perbaikan benar (hilangnya error bukan bukti)', 'nofixproof', (wrong, fixed, call_), True))
    pick = lambda pb, rb: [L for L in tx if (pb is None or p_ok[L] == pb) and (rb is None or rt_ok[L] == rb)]
    cases.append((f'c16/c17/c18 concept s06 {x}: strategi A {pick(None, None)} tak menentukan; B {pick(False, True)} dan C {pick(True, False)} ≠ kunci {v["key"]}; D = kunci',
                  'static', len(pick(None, None)) == 4 and pick(False, True) != [v['key']] and len(pick(False, True)) == 1 and pick(True, False) != [v['key']]
                  and len(pick(True, False)) == 1 and pick(True, True) == [v['key']] and all(t.count('IndexError') == 1 for t in tx.values()), True))

# ---- 2. bukti lemah lab/proyek: program alternatif TANPA konstruksi konsep lulus fixture yang sama
lab = {a: ld(f'lab/{a}/checks.yaml')['variants'] for a in ('act-01', 'act-02', 'act-03')}
ALT = {
 ('act-01', 0): ('tanpa while (aritmetika langsung)', 'saldo = int(input())\nsetoran = int(input())\ntarget = int(input())\nminggu = 0\nif saldo < target:\n    minggu = (target - saldo + setoran - 1) // setoran\nprint(f"minggu: {minggu}")\nprint(f"saldo akhir: {saldo + minggu * setoran}")\n'),
 ('act-01', 1): ('tanpa while (aritmetika langsung)', 'daya = int(input())\npakai = int(input())\nbatas = int(input())\njam = 0\nif daya > batas:\n    jam = (daya - batas + pakai - 1) // pakai\nprint(f"jam: {jam}")\nprint(f"daya akhir: {daya - jam * pakai}")\n'),
 ('act-02', 0): ('tanpa for/range (while dengan penghitung)', 'hari = int(input())\nmenit = int(input())\ntambah = int(input())\ntotal = 0\nh = 1\nwhile h <= hari:\n    print(f"hari {h}: {menit} menit")\n    total = total + menit\n    menit = menit + tambah\n    h = h + 1\nprint(f"total: {total} menit")\n'),
 ('act-02', 1): ('tanpa for/range (while dengan penghitung)', 'hari = int(input())\nstok = int(input())\npakai = int(input())\nterpakai = 0\nh = 1\nwhile h <= hari:\n    print(f"hari {h}: stok {stok}")\n    terpakai = terpakai + pakai\n    stok = stok - pakai\n    h = h + 1\nprint(f"sisa: {stok}, terpakai: {terpakai}")\n'),
}
def no_in(fn, k, L):
    return (f'def {fn}(catatan):\n    rekap = {{}}\n    for baris in catatan:\n        bagian = baris.split(";")\n'
            f'        if len(bagian) == 2 and bagian[1].strip().isdigit() and len(bagian[1].strip()) <= {L} and int(bagian[1]) > 0:\n'
            f'            {k} = bagian[0].strip()\n            ada = False\n            for kunci in rekap.keys():\n                if kunci == {k}:\n                    ada = True\n'
            f'            if ada:\n                rekap[{k}] = rekap[{k}] + int(bagian[1])\n            else:\n                rekap[{k}] = int(bagian[1])\n    return rekap\n')
ALT[('act-03', 0)] = ('tanpa if k in d (mencari kunci dengan perulangan keys)', no_in('rekap_menit', 'modul', 3))
ALT[('act-03', 1)] = ('tanpa if k in d (mencari kunci dengan perulangan keys)', no_in('rekap_belanja', 'kategori', 7))
for (a, i), (nm, code) in ALT.items():
    for c in lab[a][i]['checks']: cases.append((f'lemah lab {a} v{"AB"[i]} {c["check_id"][-3:]}: {nm} lulus', 'graded', (code, c), True))
rb = ld('project/rubric.yaml'); pk = [c for c in rb['criteria']['K1']['checks'] if c.get('kind')]
for c in pk:   # bentuk setara memakai while + indeks (bukan for atas list) dan tertinggi dari nilai sah pertama: tetap lulus
    cases.append((f'lemah proyek {c["id"][-3:]}: bentuk setara (while + indeks) lulus', 'graded', (rb['equivalent_solution_example'], c), True))

def check(py, kind, d):
    if kind == 'model':
        a, b = run(py, d[0], d[2]), run(py, d[1], d[2]); return (a['type'], norm(a['out'])) != (b['type'], norm(b['out']))
    if kind == 'sorted':
        r = run(py, d[0] + 'urut = {}\nfor k in sorted(hitung.keys()):\n    urut[k] = hitung[k]\nprint(urut)\n', [])
        o = norm(r['out']).split('\n'); return o[0] != o[1]
    if kind == 'csorted':
        r = run(py, d[0] + 'print(r)\nurut = {}\nfor k in sorted(r.keys()):\n    urut[k] = r[k]\nprint(urut)\n', [])
        o = norm(r['out']).split('\n'); return r['type'] is None and o[0] != o[1]
    if kind == 'tbline':
        r = run(py, d[0], []); return r['type'] == 'IndexError' and r['line'] == d[1] and d[1] != d[2]
    if kind == 'graded': return passes(py, d[0], d[1])
    if kind == 'tf2':
        r = run(py, d[0], []); ok, mo = norm(r['out']).split('\n'); assert ok == repr(d[1]), (ok, d[1]); return ok != mo
    if kind == 'fix': return call(py, d[0], d[2], d[3]) != call(py, d[1], d[2], d[3])
    if kind == 'trace':
        r = run(py, d[0] + d[1] + '\n', []); return [int(q) for q in norm(r['out']).split('\n') if q.strip().isdigit()] == d[2]
    if kind == 'nofixproof':
        a_, b_ = run(py, d[0] + f'print({d[2]})\n', []), run(py, d[1] + f'print({d[2]})\n', [])
        return a_['type'] is None and b_['type'] is None and norm(a_['out']) != norm(b_['out'])
    if kind == 'static': return d

if __name__ == '__main__':
    require(); counts, fails = {}, {}
    for ver, py in PYS.items():
        for label, kind, d, want in cases:
            counts[ver] = counts.get(ver, 0) + 1
            if check(py, kind, d) != want: fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label}')
            elif ver == list(PYS)[0]: print(f'  OK {label}')
        print(f'  CPython {ver}: {len(cases)} kasus')
    finish(counts, fails)
