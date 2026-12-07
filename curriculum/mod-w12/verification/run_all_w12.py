"""Menjalankan seluruh verifikasi penyusun W12 dari checkout PR dan mencetak PASS / FAIL / NOT RUN per langkah.

  python3 -B curriculum/mod-w12/verification/run_all_w12.py            # verifikasi penyusun (generator --check, lintas versi, QC)
  python3 -B curriculum/mod-w12/verification/run_all_w12.py --gates    # + gate repository (validator resmi, hanya baca)

Interpreter lintas versi: PATH (python3.10 … python3.13) atau W12_PYTHONS="3.10=/path/python3,3.11=/path/python3.11".
Interpreter dipakai hanya bila implementasinya CPython dan major.minor sama persis (xver/pyver.py).

Status per langkah (W12-R03, W12-N01):
  PASS              exit 0; untuk langkah lintas versi `@@STATUS` sah dan keempat versi PASS
  FAIL              exit 1 atau exit lain yang tidak dikenal; atau `@@STATUS` hilang, ganda, tidak lengkap, tidak sah, atau
                    bertentangan dengan exit code
  NOT RUN           exit 2 (tidak ada interpreter / baseline git tidak tersedia); lintas versi: semua versi NOT_RUN
  NOT RUN SEBAGIAN  exit 3 (lintas versi): tidak ada FAIL, ≥ 1 versi NOT_RUN, ≥ 1 versi PASS
Integritas git: `git rev-parse HEAD` dan `git status --porcelain` harus berhasil, HEAD berupa SHA 40 heksadesimal, dan keduanya
sama sebelum dan sesudah semua langkah. Kegagalan integritas = FAIL.

Exit code runner (prioritas FAIL di atas NOT RUN):
  0  semua langkah PASS dan integritas git berhasil (HASIL: PASS)
  1  ada FAIL atau integritas git gagal (HASIL: FAIL)
  2  tidak ada FAIL tetapi ada NOT RUN / NOT RUN SEBAGIAN (HASIL: TIDAK LENGKAP; bukan PASS)
Skrip ini tidak menulis berkas repository. Semua hasil adalah CPython desktop, bukan runtime Android (O-04, LB-2 NOT VERIFIED)."""
import os, re, sys, subprocess, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PY = sys.executable
V = os.path.join(ROOT, 'docs', 'validation')
VERSIONS = ('3.10', '3.11', '3.12', '3.13')
X = lambda n: [PY, '-B', os.path.join(HERE, 'xver', n)]
# (nama, perintah, lintas_versi)
STEPS = [
    ('generator --check (34 berkas YAML/spec dibangkitkan ulang di salinan sementara; dibandingkan per byte)', [PY, '-B', os.path.join(HERE, 'w12gen', 'gen_w12.py')], False),
    ('batas panjang sebelum int() lintas versi', X('xver_length.py'), True),
    ('pelajaran, tabel penelusuran, keadaan berhenti while lintas versi', X('xver_lessons.py'), True),
    ('remedial dan contoh spec lintas versi', X('xver_remedial_spec.py'), True),
    ('butir bernilai dan contoh negatif lintas versi', X('xver_graded.py'), True),
    ('bukti klasifikasi semantik kuat/lemah lintas versi', X('semantic.py'), True),
    ('model miskonsepsi tambahan dan fungsi mandiri (audit) lintas versi', X('misconceptions.py'), True),
    ('bukti sebelum/sesudah revisi (dari git 9e506c3, d451957, cb40e2a, 6d9a2d9, dan 23ef701)', X('before_after.py'), True),
    ('red-green evaluator isian F2/F3 (N12/N13; evaluator lama dari git 6d9a2d9) dan instrumentasi int() K4.q1 (N14) lintas versi', X('xver_fields.py'), True),
    ('QC-06 tumpang-tindih materi ↔ butir bernilai', X('qc06_overlap.py'), False),
    ('referensi berkas, skrip, dan bagian review.md (R04)', X('refs_check.py'), False),
    ('preservasi data matriks W9–W11 dan matriks Codex terhadap baseline main', X('matrix_preservation.py'), False),
    ('QC statis: nama field §3a, reachable_values, spec ↔ YAML, visibilitas VC-1–VC-5', X('qc_static.py'), False),
    ('uji regresi runner, propagasi status, dan probe di python/-O/-OO (N01, N10, N10-R)', X('test_runner.py'), False),
    ('red-green runner dan pyver terhadap HEAD review d451957, 6d9a2d9, dan 23ef701 (N01, N10, N10-R)', X('runner_redgreen.py'), False),
]
GATES = [
    ('gate: build_matrix_w09_w16.py (cek, tanpa --write)', [PY, '-B', os.path.join(V, 'build_matrix_w09_w16.py')], False),
    ('gate: check_w09_w16.py --require 12', [PY, '-B', os.path.join(V, 'check_w09_w16.py'), '--require', '12'], False),
] + [(f'gate: regresi --require {m}', [PY, '-B', os.path.join(V, 'check_w09_w16.py'), '--require', m], False) for m in ('09', '10', '11', '13', '14', '15')] + [
    ('gate: test_w09_w16.py', [PY, '-B', os.path.join(V, 'test_w09_w16.py')], False),
    ('gate: run_all.py --official', [PY, '-B', os.path.join(V, 'run_all.py'), '--official'], False),
    ('gate: test_provenance.py', [PY, '-B', os.path.join(V, 'test_provenance.py')], False),
]

SENTINEL = '@@STATUS'
def status_lines(lines):
    """W12-N10: baris mesin dikenali per TOKEN, bukan per awalan string. Kandidat = baris yang token pertamanya diawali
    '@@STATUS' (tanpa membedakan huruf besar/kecil). Kandidat sah hanya bila token pertamanya TEPAT '@@STATUS'; kandidat lain
    (mis. '@@STATUS_BROKEN …', '@@STATUS:…', '@@status …') adalah baris cacat dan membuat langkah FAIL (fail-closed).
    Teks '@@STATUS' di tengah baris biasa (mis. nama skenario uji) bukan baris mesin. Kembalikan (sah, cacat)."""
    ok, bad = [], []
    for l in lines:
        toks = l.split()
        if not toks or not toks[0].upper().startswith(SENTINEL): continue
        (ok if toks[0] == SENTINEL else bad).append(l)
    return ok, bad

def parse_status(lines):
    """Kembalikan (dict versi→status, lain_fail, galat). Menolak baris hilang/ganda/cacat, versi hilang/ganda/asing, nilai tidak sah."""
    found, bad = status_lines(lines)
    if bad: return None, False, f'baris status mesin cacat {bad[0][:60]!r} (sentinel harus token utuh {SENTINEL!r})'
    if not found: return None, False, '@@STATUS tidak ada'
    if len(found) > 1: return None, False, f'@@STATUS ganda ({len(found)} baris)'
    toks = found[0].split()[1:]; st = {}; lain = False
    for t in toks:
        if t.count('=') != 1: return None, False, f'token tidak sah {t!r}'
        k, v = t.split('=')
        if k == 'lain':
            if v != 'FAIL' or lain: return None, False, f'token lain tidak sah {t!r}'
            lain = True; continue
        if k not in VERSIONS: return None, False, f'versi tidak dikenal {k!r}'
        if k in st: return None, False, f'versi ganda {k}'
        if v not in ('PASS', 'FAIL', 'NOT_RUN'): return None, False, f'status tidak sah {t!r}'
        st[k] = v
    if set(st) != set(VERSIONS): return None, False, f'versi tidak lengkap {sorted(st)}'
    return st, lain, None

def classify(rc, out, cross):
    """Status satu langkah dari exit code dan keluarannya. Kembalikan (status, ringkasan versi, galat)."""
    lines = [l.strip() for l in out.splitlines() if l.strip()]
    if not cross:
        if any(status_lines(lines)): return 'FAIL', '', '@@STATUS (atau sentinel cacat) pada langkah tanpa versi'
        return {0: 'PASS', 2: 'NOT RUN'}.get(rc, 'FAIL'), '', None if rc in (0, 1, 2) else f'exit code tidak dikenal {rc}'
    st, lain, err = parse_status(lines)
    if err: return 'FAIL', '', f'status mesin rusak: {err}'
    vals = list(st.values()); vs = ' '.join(f'{k}={st[k]}' for k in VERSIONS) + (' lain=FAIL' if lain else '')
    has_f, has_n, has_p = 'FAIL' in vals or lain, 'NOT_RUN' in vals, 'PASS' in vals
    expect = {0: not has_f and not has_n, 1: has_f, 2: not has_f and not has_p and has_n, 3: not has_f and has_n and has_p}
    if rc not in expect: return 'FAIL', vs, f'exit code tidak dikenal {rc}'
    if not expect[rc]: return 'FAIL', vs, f'exit code {rc} bertentangan dengan @@STATUS'
    return {0: 'PASS', 1: 'FAIL', 2: 'NOT RUN', 3: 'NOT RUN SEBAGIAN'}[rc], vs, None

SHA = re.compile(r'^[0-9a-f]{40}$')
def git_state(run=subprocess.run, root=ROOT):
    """Kembalikan (head, status, galat). Galat bila perintah git gagal atau SHA tidak sah."""
    try:
        h = run(['git', '-C', root, 'rev-parse', 'HEAD'], capture_output=True, text=True)
        s = run(['git', '-C', root, 'status', '--porcelain'], capture_output=True, text=True)
    except Exception as e:
        return None, None, f'git tidak dapat dijalankan ({type(e).__name__})'
    if h.returncode or s.returncode: return None, None, f'perintah git gagal (rev-parse {h.returncode}, status {s.returncode}): {(h.stderr + s.stderr).strip()[:120]}'
    head = h.stdout.strip()
    if not SHA.match(head): return None, None, f'HEAD bukan SHA 40 heksadesimal: {head[:50]!r}'
    return head, s.stdout, None

def verdict(rows, git_ok):
    sts = [r[0] for r in rows]
    if not git_ok or 'FAIL' in sts: return 'FAIL', 1
    if any(s != 'PASS' for s in sts): return 'TIDAK LENGKAP (ada NOT RUN; bukan PASS)', 2
    return 'PASS', 0

def main(argv=None, steps=None, git=None, runner=subprocess.run, cwd=ROOT):
    argv = sys.argv[1:] if argv is None else argv
    steps = (STEPS + (GATES if '--gates' in argv else [])) if steps is None else steps
    git = git or git_state
    head, before, gerr = git()
    print(f'HEAD {head}\nstatus git sebelum: ' + (f'GAGAL ({gerr})' if gerr else ('bersih' if not before else 'ADA PERUBAHAN') + f'\n{before}'))
    rows = []
    for name, cmd, cross in steps:
        t0 = time.time()
        try: r = runner(cmd, cwd=cwd, capture_output=True, text=True); rc, out = r.returncode, (r.stdout or '') + (r.stderr or '')
        except Exception as e: rc, out = 1, f'perintah tidak dapat dijalankan: {e}'
        st, vs, err = classify(rc, out, cross); dt = time.time() - t0
        rows.append((st, name, rc, dt, vs, err))
        tail = [l for l in out.strip().splitlines() if l.strip() and not any(status_lines([l]))][-3:]
        print(f'\n[{st}] {name} (exit {rc}, {dt:.0f} s)' + (f'\n    per versi: {vs}' if vs else '') + (f'\n    galat status: {err}' if err else ''))
        for l in tail: print('    ' + l[:200])
    head2, after, gerr2 = git()
    git_ok = not gerr and not gerr2 and head2 == head and after == before
    print('\nintegritas git: ' + ('OK (HEAD dan status sama sebelum/sesudah)' if git_ok else
          f'GAGAL ({gerr or gerr2 or ("HEAD berubah" if head2 != head else "status tree berubah")})'))
    print('\nRINGKASAN')
    for st, name, rc, dt, vs, err in rows: print(f'  {st:16} {name}' + (f'  [{vs}]' if vs else ''))
    per = {}
    for st, name, rc, dt, vs, err in rows:
        for x in vs.split():
            v, s_ = x.split('=', 1); per.setdefault(v, set()).add(s_)
    if per:
        print('STATUS PER VERSI (gabungan langkah lintas versi):')
        for v in sorted(per): print(f'  {v}: ' + ('FAIL' if 'FAIL' in per[v] else 'NOT RUN' if 'NOT_RUN' in per[v] else 'PASS'))
    text, code = verdict(rows, git_ok)
    print(f'HASIL: {text}\nEXIT: {code}')
    return code

if __name__ == '__main__':
    sys.exit(main())
