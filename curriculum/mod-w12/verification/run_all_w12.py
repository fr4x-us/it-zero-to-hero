"""Menjalankan seluruh verifikasi penyusun W12 dari checkout PR dan mencetak PASS / FAIL / NOT RUN per langkah.

  python3 -B curriculum/mod-w12/verification/run_all_w12.py            # verifikasi penyusun (generator --check, lintas versi, QC-06)
  python3 -B curriculum/mod-w12/verification/run_all_w12.py --gates    # + gate repository (validator resmi, hanya baca)

Interpreter lintas versi: PATH (python3.10 … python3.13) atau W12_PYTHONS="3.10=/path/python3,3.11=/path/python3.11".
Status per langkah (W12-R03): PASS hanya bila keempat versi PASS; FAIL bila ada kegagalan di versi mana pun; NOT RUN bila
tidak ada interpreter; NOT RUN SEBAGIAN bila versi yang tersedia PASS tetapi ada versi yang tidak ditemukan (bukan PASS).
Status per versi setiap langkah dibaca dari baris `@@STATUS` skrip dan dirangkum di akhir. Skrip ini tidak menulis berkas
repository; status git diperiksa sebelum dan sesudah. Semua hasil adalah CPython desktop, bukan runtime Android (O-04, LB-2
NOT VERIFIED)."""
import os, sys, subprocess, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PY = sys.executable
V = os.path.join(ROOT, 'docs', 'validation')

STEPS = [
    ('generator --check (34 berkas YAML/spec dibangkitkan ulang di salinan sementara; dibandingkan per byte)', [PY, '-B', os.path.join(HERE, 'w12gen', 'gen_w12.py')]),
    ('batas panjang sebelum int() lintas versi', [PY, '-B', os.path.join(HERE, 'xver', 'xver_length.py')]),
    ('pelajaran lintas versi', [PY, '-B', os.path.join(HERE, 'xver', 'xver_lessons.py')]),
    ('remedial dan contoh spec lintas versi', [PY, '-B', os.path.join(HERE, 'xver', 'xver_remedial_spec.py')]),
    ('butir bernilai dan contoh negatif lintas versi', [PY, '-B', os.path.join(HERE, 'xver', 'xver_graded.py')]),
    ('bukti klasifikasi semantik kuat/lemah lintas versi', [PY, '-B', os.path.join(HERE, 'xver', 'semantic.py')]),
    ('model miskonsepsi tambahan (audit mandiri) lintas versi', [PY, '-B', os.path.join(HERE, 'xver', 'misconceptions.py')]),
    ('QC-06 tumpang-tindih materi ↔ butir bernilai', [PY, '-B', os.path.join(HERE, 'xver', 'qc06_overlap.py')]),
    ('referensi berkas, skrip, dan bagian review.md (R04)', [PY, '-B', os.path.join(HERE, 'xver', 'refs_check.py')]),
    ('bukti sebelum/sesudah revisi (fixture lama dari git 9e506c3)', [PY, '-B', os.path.join(HERE, 'xver', 'before_after.py')]),
    ('preservasi data matriks W9–W11 dan matriks Codex terhadap baseline main', [PY, '-B', os.path.join(HERE, 'xver', 'matrix_preservation.py')]),
]
GATES = [
    ('gate: build_matrix_w09_w16.py (cek, tanpa --write)', [PY, '-B', os.path.join(V, 'build_matrix_w09_w16.py')]),
    ('gate: check_w09_w16.py --require 12', [PY, '-B', os.path.join(V, 'check_w09_w16.py'), '--require', '12']),
] + [(f'gate: regresi --require {m}', [PY, '-B', os.path.join(V, 'check_w09_w16.py'), '--require', m]) for m in ('09', '10', '11', '13', '14', '15')] + [
    ('gate: test_w09_w16.py', [PY, '-B', os.path.join(V, 'test_w09_w16.py')]),
    ('gate: run_all.py --official', [PY, '-B', os.path.join(V, 'run_all.py'), '--official']),
    ('gate: test_provenance.py', [PY, '-B', os.path.join(V, 'test_provenance.py')]),
]

def git(*a):
    return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True).stdout

def main():
    steps = STEPS + (GATES if '--gates' in sys.argv else [])
    head, before = git('rev-parse', 'HEAD').strip(), git('status', '--porcelain')
    print(f'HEAD {head}\nstatus git sebelum: {"bersih" if not before else "ADA PERUBAHAN"}\n{before}')
    rows = []
    for name, cmd in steps:
        t0 = time.time(); r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True); dt = time.time() - t0
        st = {0: 'PASS', 2: 'NOT RUN', 3: 'NOT RUN SEBAGIAN'}.get(r.returncode, 'FAIL')
        lines = [l for l in (r.stdout + r.stderr).strip().splitlines() if l.strip()]
        vs = next((l[len('@@STATUS '):] for l in lines if l.startswith('@@STATUS ')), '')
        if vs and st == 'PASS' and any(not x.endswith('=PASS') for x in vs.split()): st = 'FAIL'   # pengaman: exit 0 tetapi ada versi bukan PASS
        tail = [l for l in lines if not l.startswith('@@STATUS')][-3:]
        rows.append((st, name, r.returncode, dt, vs))
        print(f'\n[{st}] {name} (exit {r.returncode}, {dt:.0f} s)' + (f'\n    per versi: {vs}' if vs else ''))
        for l in tail: print('    ' + l[:200])
    after = git('status', '--porcelain')
    same = after == before and git('rev-parse', 'HEAD').strip() == head
    print(f'\nstatus git sesudah: {"sama dengan sebelum" if same else "BERUBAH"}\n{after if not same else ""}')
    print('\nRINGKASAN')
    for st, name, rc, dt, vs in rows: print(f'  {st:16} {name}' + (f'  [{vs}]' if vs else ''))
    per = {}
    for st, name, rc, dt, vs in rows:
        for x in vs.split():
            v, s_ = x.split('=', 1); per.setdefault(v, set()).add(s_)
    if per:
        print('STATUS PER VERSI (gabungan langkah lintas versi):')
        for v in sorted(per): print(f'  {v}: ' + ('FAIL' if 'FAIL' in per[v] else 'NOT RUN' if 'NOT_RUN' in per[v] else 'PASS'))
    bad = [r for r in rows if r[0] == 'FAIL'] or ([] if same else ['git'])
    print('HASIL: ' + ('FAIL' if bad else ('PASS' if all(r[0] == 'PASS' for r in rows) else 'TIDAK LENGKAP (ada NOT RUN; bukan PASS)')))
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main())
