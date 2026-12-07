"""Audit mandiri W12: model miskonsepsi TAMBAHAN yang dicari aktif (di luar negative_examples), lintas CPython 3.10–3.13.

Setiap model dijalankan pada fixture BERNILAI unit itu:
  - 'GAGAL' = model salah; harus gagal ≥ 1 test bernilai (bila lulus semua, fixture terlalu sempit → skrip FAIL).
  - 'LULUS' = bentuk BENAR yang setara (bukan miskonsepsi); harus lulus semua test (perilaku, bukan struktur; D-33 CR-2).
Model yang ditemukan lolos saat audit (R01, R02, catatan tiga bagian, panjang sebelum strip, nilai_valid tanpa isdigit bila rekap_nilai
memvalidasi sendiri, elemen terakhir dilewati setelah test c08 lama dihapus) sudah ditutup dengan fixture
bernilai dan dimasukkan ke negative_examples; di sini hanya model yang memang sudah ditangkap fixture lama atau yang setara."""
import os, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, MOD, require, finish
from xver_graded import passes
ld = lambda p: yaml.safe_load(open(os.path.join(MOD, p), encoding='utf-8'))
LAB = {a: ld(f'lab/{a}/checks.yaml')['variants'] for a in ('act-01', 'act-02', 'act-03')}
RB = ld('project/rubric.yaml'); PK = [c for c in RB['criteria']['K1']['checks'] if c.get('kind')]
def sub(code, *pairs):
    for a, b in pairs:
        assert a in code, (a, code[:80]); code = code.replace(a, b)
    return code
M = []   # (label, kode, checks, harapan)
def lab(a, i, name, f, want):
    v = LAB[a][i]; M.append((f'{a} v{"AB"[i]}: {name}', f(v['reference_solution']), v['checks'], want))
def proj(name, f, want, fn=None):
    M.append((f'proyek: {name}', f(RB['reference_solution']), [c for c in PK if fn is None or c['function'] == fn], want))

# act-01 (while menuju target)
lab('act-01', 0, 'pembagian bulat tanpa pembulatan ke atas (tanpa while)', lambda r: 'saldo = int(input())\nsetoran = int(input())\ntarget = int(input())\nminggu = 0\nif saldo < target:\n    minggu = (target - saldo) // setoran\nprint(f"minggu: {minggu}")\nprint(f"saldo akhir: {saldo + minggu * setoran}")\n', 'GAGAL')
lab('act-01', 0, 'kondisi saldo != target (tak berhenti bila melewati)', lambda r: sub(r, ('while saldo < target:', 'while saldo != target:')), 'GAGAL')
lab('act-01', 0, 'saldo akhir dihitung ulang dari saldo awal (setara)', lambda r: sub(r, ('saldo = int(input())\n', 'saldo = int(input())\nawal = saldo\n'), ('print(f"saldo akhir: {saldo}")', 'print(f"saldo akhir: {awal + minggu * setoran}")')), 'LULUS')
lab('act-01', 1, 'daya akhir dibatasi tidak negatif', lambda r: sub(r, ('print(f"jam: {jam}")', 'if daya < 0:\n    daya = 0\nprint(f"jam: {jam}")')), 'GAGAL')
lab('act-01', 1, 'kondisi daya != batas', lambda r: sub(r, ('while daya > batas:', 'while daya != batas:')), 'GAGAL')
# act-02 (for range dengan akumulasi)
lab('act-02', 0, 'total dicetak di dalam perulangan', lambda r: sub(r, ('    menit += tambah\nprint(f"total: {total} menit")', '    menit += tambah\n    print(f"total: {total} menit")')), 'GAGAL')
lab('act-02', 0, 'menit hari ke-h = menit + tambah * h (lebih satu)', lambda r: sub(r, ('    print(f"hari {h}: {menit} menit")\n    total += menit\n    menit += tambah\n', '    m = menit + tambah * h\n    print(f"hari {h}: {m} menit")\n    total += m\n')), 'GAGAL')
lab('act-02', 0, 'range(hari) dengan h + 1 saat mencetak (setara)', lambda r: sub(r, ('for h in range(1, hari + 1):\n    print(f"hari {h}:', 'for h in range(hari):\n    print(f"hari {h + 1}:')), 'LULUS')
lab('act-02', 1, 'stok tidak boleh negatif (berhenti mengurangi di 0)', lambda r: sub(r, ('    stok -= pakai\n', '    if stok >= pakai:\n        stok -= pakai\n')), 'GAGAL')
lab('act-02', 1, 'terpakai dihitung hari × pakai sesudah perulangan (setara)', lambda r: sub(r, ('    terpakai += pakai\n', ''), ('print(f"sisa:', 'terpakai = hari * pakai\nprint(f"sisa:')), 'LULUS')
# act-03 (rekap per kunci)
for i, k in ((0, 'modul'), (1, 'kategori')):
    lab('act-03', i, 'menghitung banyak catatan, bukan menjumlah', lambda r, k=k: sub(r, (f'rekap[{k}] += int(bagian[1])', f'rekap[{k}] += 1'), (f'rekap[{k}] = int(bagian[1])', f'rekap[{k}] = 1')), 'GAGAL')
    lab('act-03', i, 'bagian dipisah dengan spasi, bukan ";"', lambda r: sub(r, ('split(";")', 'split()')), 'GAGAL')
    lab('act-03', i, 'nilai disimpan sebagai teks', lambda r, k=k: sub(r, (f'rekap[{k}] = int(bagian[1])', f'rekap[{k}] = bagian[1].strip()'), (f'rekap[{k}] += int(bagian[1])', f'rekap[{k}] = str(int(rekap[{k}]) + int(bagian[1]))')), 'GAGAL')
    lab('act-03', i, 'int() pada bagian yang di-strip (setara)', lambda r: sub(r, ('int(bagian[1])', 'int(bagian[1].strip())')), 'LULUS')
# proyek
proj('nilai_valid batas atas eksklusif (< 100)', lambda r: sub(r, ('int(t) <= 100', 'int(t) < 100')), 'GAGAL')
proj('nilai_valid menolak 0 (> 0)', lambda r: sub(r, ('int(t) <= 100', 'int(t) <= 100 and int(t) > 0')), 'GAGAL')
proj('nilai_valid menerima tanda plus ("+5" dianggap sah)', lambda r: sub(r, ('    t = teks.strip()\n', '    t = teks.strip()\n    if len(t) > 1 and t[0] == "+":\n        t = t[1:]\n')), 'GAGAL')
proj('rekap_nilai kunci dalam urutan lain', lambda r: sub(r, ('hasil = {"valid": 0, "tidak_valid": 0, "total": 0, "tertinggi": 0, "lulus": 0}', 'hasil = {"total": 0, "valid": 0, "tidak_valid": 0, "tertinggi": 0, "lulus": 0}')), 'GAGAL')
proj('hitung_remedial n <= batas - 1 (setara untuk bilangan bulat)', lambda r: sub(r, ('        if n < batas:', '        if n <= batas - 1:')), 'LULUS')

# N02: fungsi yang TIDAK saling bergantung. (1) nilai_valid salah, rekap_nilai memvalidasi sendiri dengan benar; harus gagal pada test
# nilai_valid langsung. (2) nilai_valid benar, rekap_nilai memvalidasi sendiri dengan salah; harus gagal pada test rekap_nilai.
GOOD = 't.isdigit() and len(t) <= 3 and int(t) <= 100'
def indep_nv(bad):   # nilai_valid memakai kondisi `bad`; rekap_nilai memakai kondisi benar sendiri
    r = RB['reference_solution']
    return sub(r, (GOOD, bad), ('        if nilai_valid(teks):\n', '        t = teks.strip()\n        if ' + GOOD + ':\n'))
def indep_rk(bad, pre=''):   # nilai_valid benar; rekap_nilai memakai kondisi `bad` sendiri
    r = RB['reference_solution']
    return sub(r, ('        if nilai_valid(teks):\n', '        t = teks.strip()\n' + pre + '        if ' + bad + ':\n'))
NVF = [c for c in PK if c['function'] == 'nilai_valid']; RKF = [c for c in PK if c['function'] == 'rekap_nilai']
for nm, bad in [('0 < nilai < 100', 't.isdigit() and len(t) <= 3 and 0 < int(t) < 100'), ('batas atas eksklusif', 't.isdigit() and len(t) <= 3 and int(t) < 100'),
                ('menolak 0', 't.isdigit() and len(t) <= 3 and 0 < int(t) <= 100'), ('tanpa isdigit', 'len(t) >= 1 and len(t) <= 3 and int(t) <= 100'),
                ('tanpa batas panjang', 't.isdigit() and int(t) <= 100'), ('tanpa batas atas', 't.isdigit() and len(t) <= 3'),
                ('panjang sebelum strip', 't.isdigit() and len(teks) <= 3 and int(t) <= 100'), ('menolak nol depan', 't.isdigit() and (t[0] != "0" or t == "0") and len(t) <= 3 and int(t) <= 100'),
                ('tanpa strip', 'teks.isdigit() and len(teks) <= 3 and int(teks) <= 100'),
                # putaran 3 (N06, N07): sebelumnya hanya tertangkap lewat rekap_nilai c08; kini harus gagal pada test nilai_valid sendiri
                ('menerima minus', '(t.isdigit() or (len(t) > 1 and t[0] == "-" and t[1:].isdigit())) and len(t) <= 3 and int(t) <= 100'),
                ('menolak nol depan pada nilai bukan nol', 't.isdigit() and (t[0] != "0" or int(t) == 0) and len(t) <= 3 and int(t) <= 100')]:
    M.append((f'proyek mandiri: nilai_valid {nm}, rekap_nilai benar sendiri', indep_nv(bad), NVF, 'GAGAL'))
    M.append((f'proyek mandiri: nilai_valid benar, rekap_nilai {nm} sendiri', indep_rk(bad.replace('teks.', 't.').replace('int(teks)', 'int(t)').replace('len(teks)', 'len(teks)')), RKF, 'GAGAL'))
M.append(('proyek mandiri: nilai_valid menerima tanda plus, rekap_nilai benar sendiri', indep_nv(GOOD).replace('    t = teks.strip()\n    return', '    t = teks.strip()\n    if len(t) > 1 and t[0] == "+":\n        t = t[1:]\n    return'), NVF, 'GAGAL'))
M.append(('proyek mandiri: kedua fungsi benar, rekap_nilai tidak memanggil nilai_valid (setara)', indep_nv(GOOD), PK, 'LULUS'))
# putaran 3 (N08): hitung_remedial tidak memanggil fungsi lain, jadi model ini selalu mandiri (dua fungsi lain = acuan)
HRF = 'hitung_remedial'
proj('hitung_remedial mengganti batas 0 dengan 75', lambda r: sub(r, ('    jumlah = 0\n    for n in daftar_nilai:', '    if batas == 0:\n        batas = 75\n    jumlah = 0\n    for n in daftar_nilai:')), 'GAGAL', HRF)
proj('hitung_remedial tanpa nilai kembali untuk daftar kosong', lambda r: sub(r, ('    jumlah = 0\n    for n in daftar_nilai:', '    if len(daftar_nilai) == 0:\n        return\n    jumlah = 0\n    for n in daftar_nilai:')), 'GAGAL', HRF)
proj('hitung_remedial mengembalikan False untuk daftar kosong (tipe bool)', lambda r: sub(r, ('    jumlah = 0\n    for n in daftar_nilai:', '    if len(daftar_nilai) == 0:\n        return False\n    jumlah = 0\n    for n in daftar_nilai:')), 'GAGAL', HRF)
proj('hitung_remedial menghitung nilai tepat di batas hanya bila batas 0', lambda r: sub(r, ('        if n < batas:', '        if n < batas or (batas == 0 and n == 0):')), 'GAGAL', HRF)
proj('hitung_remedial langsung 0 bila batas 0 (setara: tidak ada nilai domain < 0)', lambda r: sub(r, ('    jumlah = 0\n    for n in daftar_nilai:', '    if batas == 0:\n        return 0\n    jumlah = 0\n    for n in daftar_nilai:')), 'LULUS', HRF)
proj('hitung_remedial langsung 0 bila daftar kosong (setara)', lambda r: sub(r, ('    jumlah = 0\n    for n in daftar_nilai:', '    if len(daftar_nilai) == 0:\n        return 0\n    jumlah = 0\n    for n in daftar_nilai:')), 'LULUS', HRF)
proj('nilai_valid 085 sah karena int() mengabaikan nol depan (setara)', lambda r: sub(r, ('    return t.isdigit() and len(t) <= 3 and int(t) <= 100\n', '    if not t.isdigit() or len(t) > 3:\n        return False\n    n = int(t)\n    return n >= 0 and n <= 100\n')), 'LULUS', 'nilai_valid')

# tipe nilai kembali (KA-03.2)
proj('nilai_valid mengembalikan 1/0, bukan True/False', lambda r: sub(r, ('    return t.isdigit() and len(t) <= 3 and int(t) <= 100\n', '    if t.isdigit() and len(t) <= 3 and int(t) <= 100:\n        return 1\n    return 0\n')), 'GAGAL', 'nilai_valid')
proj('rekap_nilai total bertipe float', lambda r: sub(r, ('hasil["total"] += n', 'hasil["total"] += n / 1')), 'GAGAL', 'rekap_nilai')
proj('hitung_remedial mengembalikan float', lambda r: sub(r, ('    for n in daftar_nilai:\n        if n < batas:\n            jumlah += 1\n    return jumlah\n', '    for n in daftar_nilai:\n        if n < batas:\n            jumlah += 1\n    return jumlah / 1\n')), 'GAGAL', 'hitung_remedial')

if __name__ == '__main__':
    require(); counts, fails = {}, {}
    for ver, py in PYS.items():
        for label, code, checks, want in M:
            counts[ver] = counts.get(ver, 0) + 1
            failed = [c.get('check_id', c.get('id'))[-3:] for c in checks if not passes(py, code, c)]
            ok = bool(failed) if want == 'GAGAL' else not failed
            if not ok: fails[ver] = fails.get(ver, 0) + 1; print(f'  GAGAL [{ver}] {label}: harapan {want}, test gagal {failed}')
            elif ver == list(PYS)[0]: print(f'  OK {label}: {want}' + (f' (gagal {", ".join(failed)})' if failed else ''))
    finish(counts, fails, label='model')
