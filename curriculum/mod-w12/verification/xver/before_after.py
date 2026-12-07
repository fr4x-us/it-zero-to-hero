"""Bukti sebelum/sesudah revisi review W12 (R01, R02, audit mandiri, N02, putaran 3 N06–N08), lintas CPython 3.10–3.13.

Fixture LAMA dibaca dari commit yang direview (9e506c3, d451957, cb40e2a) lewat git; fixture BARU dari checkout. Untuk setiap model yang ditutup:
  - pada fixture lama model itu LULUS semua test bernilai (celah memang ada; bila tidak, klaim celah salah → FAIL);
  - pada fixture baru model itu GAGAL ≥ 1 test bernilai;
  - solusi acuan baru lulus semua fixture baru.
Tanpa git atau commit lama: NOT RUN (exit 2), bukan PASS."""
import os, sys, subprocess, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from pyver import PYS, MOD, ROOT, require, finish
from xver_graded import passes
BASE = '9e506c3d06637abae6347b2c2be9886e6236b846'    # HEAD review putaran 1
BASE2 = 'd45195752c71144fb757e389b01d5e976cbc7eba'   # HEAD review putaran 2 (N02)
BASE3 = 'cb40e2a5265620a22f5dbcd5fcebbf6d59ec41c1'   # HEAD review putaran 3 (N06–N08, L-5)
BASE4 = '6d9a2d9ae9a9b1f6053f294e906efa62b720f761'   # HEAD review putaran 4 (N11)
BASE5 = '23ef7010677dab809e6b35f9c89b13e6baa1957b'   # HEAD review putaran 5 (N14)
def old(p, base=BASE):
    r = subprocess.run(['git', '-C', ROOT, 'show', f'{base}:curriculum/mod-w12/{p}'], capture_output=True, text=True)
    if r.returncode: print(f'NOT RUN: git show {base[:7]}:{p} gagal ({r.stderr.strip()[:80]})'); print('@@STATUS ' + ' '.join(f'{v}=NOT_RUN' for v in ('3.10', '3.11', '3.12', '3.13'))); sys.exit(2)
    return yaml.safe_load(r.stdout)
new = lambda p: yaml.safe_load(open(os.path.join(MOD, p), encoding='utf-8'))
L_OLD, L_NEW = old('lab/act-03/checks.yaml')['variants'], new('lab/act-03/checks.yaml')['variants']
P_OLD, P_NEW = old('project/rubric.yaml'), new('project/rubric.yaml')
pk = lambda rb: [c for c in rb['criteria']['K1']['checks'] if c.get('kind')]
negs = lambda d: {n['name']: n['code'] for n in d['negative_examples']}
M = []   # (temuan, label, kode, fixture lama, fixture baru)
for i in (0, 1):
    n = negs(L_NEW[i]); x = 'AB'[i]
    M.append(('R01', f'lab act-03 v{x}: menolak semua angka bernol di depan', n['menolak semua angka bernol di depan'], L_OLD[i]['checks'], L_NEW[i]['checks']))
    M.append(('audit', f'lab act-03 v{x}: len(bagian) >= 2 (catatan tiga bagian diterima)', n['menerima catatan dengan lebih dari dua bagian (len(bagian) >= 2)'], L_OLD[i]['checks'], L_NEW[i]['checks']))
M.append(('audit', 'lab act-03 vB: panjang dihitung sebelum strip', negs(L_NEW[1])['panjang dihitung sebelum strip'], L_OLD[1]['checks'], L_NEW[1]['checks']))
n = negs(P_NEW); ref = P_NEW['reference_solution']
M.append(('R01', 'proyek: nilai_valid menolak semua nilai bernol di depan', n['nilai_valid menolak semua nilai bernol di depan (085 dianggap tidak sah)'], pk(P_OLD), pk(P_NEW)))
M.append(('R02', 'proyek: hitung_remedial memakai konstanta 75', n['hitung_remedial mengabaikan parameter batas (konstanta 75)'], pk(P_OLD), pk(P_NEW)))
# audit: nilai_valid tanpa isdigit, sedangkan rekap_nilai memvalidasi sendiri (tidak memanggil nilai_valid)
indep = ref.replace('t.isdigit() and len(t) <= 3 and int(t) <= 100', 'len(t) >= 1 and len(t) <= 3 and int(t) <= 100').replace(
    '        if nilai_valid(teks):\n', '        u = teks.strip()\n        if u.isdigit() and len(u) <= 3 and int(u) <= 100:\n')
assert indep != ref and 'if nilai_valid(teks)' not in indep
M.append(('audit', 'proyek: nilai_valid tanpa isdigit, rekap_nilai memvalidasi sendiri', indep, pk(P_OLD), pk(P_NEW)))
plus = ref.replace('    t = teks.strip()\n', '    t = teks.strip()\n    if len(t) > 1 and t[0] == "+":\n        t = t[1:]\n')
M.append(('audit', 'proyek: tanda plus diterima ("+5" sah)', plus, pk(P_OLD), pk(P_NEW)))
# N02 (baseline d451957): nilai_valid salah pada batas inklusif atau tanda, sedangkan rekap_nilai memvalidasi sendiri dengan benar
P_OLD2 = old('project/rubric.yaml', BASE2)
def indep(bad):
    return ref.replace('t.isdigit() and len(t) <= 3 and int(t) <= 100', bad).replace(
        '        if nilai_valid(teks):\n', '        t = teks.strip()\n        if t.isdigit() and len(t) <= 3 and int(t) <= 100:\n')
for nm, bad in [('model auditor: 0 < int(t) < 100', 't.isdigit() and len(t) <= 3 and 0 < int(t) < 100'),
                ('batas atas eksklusif (< 100)', 't.isdigit() and len(t) <= 3 and int(t) < 100'),
                ('menolak 0 (> 0)', 't.isdigit() and len(t) <= 3 and 0 < int(t) <= 100')]:
    code = indep(bad); assert code != ref and 'if nilai_valid(teks)' not in code
    M.append(('N02', f'proyek: nilai_valid {nm}, rekap_nilai benar sendiri', code, pk(P_OLD2), pk(P_NEW)))
# Putaran 3 (baseline cb40e2a): model yang lulus SEMUA fixture bernilai cb40e2a dan harus gagal fixture baru c13–c16.
# N06/N07: nilai_valid salah, rekap_nilai memvalidasi sendiri dengan benar (fungsi lain benar); N08/L-5: hitung_remedial salah (dua fungsi lain = acuan)
P_OLD3 = old('project/rubric.yaml', BASE3)
for tag, nm, bad in [('N06', 'menerima teks bertanda minus', '(t.isdigit() or (len(t) > 1 and t[0] == "-" and t[1:].isdigit())) and len(t) <= 3 and int(t) <= 100'),
                     ('N07', 'menolak nol depan pada nilai bukan nol (085)', 't.isdigit() and (t[0] != "0" or int(t) == 0) and len(t) <= 3 and int(t) <= 100')]:
    code = indep(bad); assert code != ref and 'if nilai_valid(teks)' not in code
    M.append((tag, f'proyek: nilai_valid {nm}, rekap_nilai benar sendiri', code, pk(P_OLD3), pk(P_NEW)))
M.append(('N08', 'proyek: hitung_remedial mengganti batas 0 dengan 75', n['hitung_remedial mengganti batas 0 dengan 75'], pk(P_OLD3), pk(P_NEW)))
M.append(('N08', 'proyek: hitung_remedial tanpa nilai kembali untuk daftar kosong', n['hitung_remedial tanpa nilai kembali untuk daftar kosong'], pk(P_OLD3), pk(P_NEW)))
M.append(('N08', 'proyek: hitung_remedial mengembalikan False untuk daftar kosong (tipe bool)', ref.replace('    jumlah = 0\n    for n in daftar_nilai:', '    if len(daftar_nilai) == 0:\n        return False\n    jumlah = 0\n    for n in daftar_nilai:'), pk(P_OLD3), pk(P_NEW)))
M.append(('N08', 'proyek: hitung_remedial menghitung nilai tepat di batas hanya bila batas 0', ref.replace('        if n < batas:', '        if n < batas or (batas == 0 and n == 0):'), pk(P_OLD3), pk(P_NEW)))

# W12-N11 (baseline 6d9a2d9): strategi A "pilih opsi yang menyebut IndexError di baris 4" (hanya membaca penelusuran balik).
# LAMA: tepat satu opsi → kunci (3/3, RED). BARU: semua opsi menyebutnya → strategi tidak menentukan (GREEN).
C_OLD, C_NEW = old('concept/items/s06.yaml', BASE4)['variants'], new('concept/items/s06.yaml')['variants']
def tb_only(v): return [o['id'] for o in v['options'] if 'IndexError` di baris 4' in o['text']]
N11 = []
for vo, vn in zip(C_OLD, C_NEW):
    x = vn['variant_id'][-2:]
    N11.append((f'N11 concept s06 {x}: hanya penelusuran balik → LAMA {tb_only(vo)} (kunci {vo["key"]}) → BARU {tb_only(vn)}',
                tb_only(vo) == [vo['key']] and len(tb_only(vn)) == 4))
    pr = lambda v: [o['id'] for o in v['options'] if 'print(i)' in o['text']]
    N11.append((f'N11 concept s06 {x}: opsi yang memuat hasil print(i) → LAMA {pr(vo)} (hanya kunci; print tidak dibedakan) → BARU {pr(vn)} (dua urutan berbeda)',
                pr(vo) == [vo['key']] and len(pr(vn)) == 4 and len({o['text'].split('tercetak', 1)[1].split(';', 1)[0] for o in vn['options']}) == 2))
    ul = lambda v: [o['id'] for o in v['options'] if 'dijalankan ulang' in o['text'] or 'jalankan ulang' in o['text']]
    N11.append((f'N11 concept s06 {x}: opsi yang menyebut uji ulang → LAMA {ul(vo)} → BARU {ul(vn)} (dua dari empat; kunci di antaranya)',
                vo['key'] in ul(vo) and len(ul(vn)) == 2 and vn['key'] in ul(vn)))

# W12-N14 (baseline 23ef701): klaim kunci K4.q1 b diuji terhadap nilai_valid acuan. LAMA: "int(t) tidak dijalankan untuk teks yang
# tidak sah" — salah, karena "101" dan "999" tidak sah tetapi lolos cek digit dan panjang sehingga int(t) dijalankan (RED).
# BARU: "int(t) dilewati jika cek digit atau panjang gagal" — sesuai (GREEN). Bukti int() dipanggil: xver_fields.py (N14).
q1 = lambda rb: rb['criteria']['K4']['items'][0]
Q_OLD, Q_NEW = q1(old('project/rubric.yaml', BASE5)), q1(P_NEW)
def nv_ok(t):   # nilai_valid acuan, ditulis ulang tanpa int(): cek digit, panjang, lalu nilai sebagai teks digit
    u = t.strip(); return u.isdigit() and len(u) <= 3 and (len(u.lstrip('0')) < 3 or u.lstrip('0') == '100')
runs_int = lambda t: t.strip().isdigit() and len(t.strip()) <= 3
invalid_but_int = [t for t in ('101', '999', '8O', '0085', '085') if runs_int(t) and not nv_ok(t)]
N11.append((f'N14 K4.q1 kunci b: LAMA "{Q_OLD["options"]["b"][-45:]}" salah untuk {invalid_but_int} (tidak sah, int() tetap dijalankan) → BARU "{Q_NEW["options"]["b"][-45:]}"',
            Q_OLD['key'] == Q_NEW['key'] == 'b' and 'teks yang tidak sah' in Q_OLD['options']['b'] and invalid_but_int == ['101', '999']
            and 'dilewati jika cek digit atau panjang gagal' in Q_NEW['options']['b'] and Q_OLD['points'] == Q_NEW['points'] == 2 and Q_OLD['lo'] == Q_NEW['lo']))

if __name__ == '__main__':
    require(); counts, fails = {}, {}
    for ver, py in PYS.items():
        F = lambda: fails.__setitem__(ver, fails.get(ver, 0) + 1)
        for tag, label, code, fo, fn in M:
            counts[ver] = counts.get(ver, 0) + 2
            fo_fail = [c.get('check_id', c.get('id'))[-3:] for c in fo if not passes(py, code, c)]
            fn_fail = [c.get('check_id', c.get('id'))[-3:] for c in fn if not passes(py, code, c)]
            if fo_fail: F(); print(f'  GAGAL [{ver}] {tag} {label}: pada fixture lama sudah gagal {fo_fail} (bukan celah)')
            if not fn_fail: F(); print(f'  GAGAL [{ver}] {tag} {label}: masih lulus semua fixture baru')
            if ver == list(PYS)[0] and not fo_fail and fn_fail: print(f'  OK {tag} {label}: lama lulus semua ({len(fo)} test) → baru gagal {fn_fail}')
        for nm, chk in (('lab act-03 vA', L_NEW[0]), ('lab act-03 vB', L_NEW[1])):
            counts[ver] += 1
            if not all(passes(py, chk['reference_solution'], c) for c in chk['checks']): F(); print(f'  GAGAL [{ver}] acuan {nm} tidak lulus fixture baru')
        counts[ver] += 1
        if not all(passes(py, ref, c) for c in pk(P_NEW)): F(); print(f'  GAGAL [{ver}] acuan proyek tidak lulus fixture baru')
        for lab_, ok_ in N11:
            counts[ver] += 1
            if not ok_: F(); print(f'  GAGAL [{ver}] {lab_}')
            elif ver == list(PYS)[0]: print(f'  OK {lab_}')
    finish(counts, fails)
