"""Preservasi data cakupan W9–W11 (termasuk FIX-01) di docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md terhadap main (baseline).

Bukan perbandingan kosong: skrip menguraikan blok DATA-CAKUPAN kedua versi sebagai YAML, mensyaratkan W09, W10, dan W11 masing-masing
memuat 18 konsep dan 6 entri kesetaraan dengan teks konsep tidak kosong, lalu membandingkan (1) struktur YAML per modul dan (2) teks
mentah segmen W09–W11 per byte, dan mencetak ukuran serta SHA-256 setiap segmen. Matriks Codex W13_W16 juga dibandingkan per byte.
Tanpa git/baseline: NOT RUN (exit 2)."""
import hashlib, json, os, re, subprocess, sys, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
BASE = '7f85a57b978706ac45dff43eb345814d0fa9a28b'
F, F2 = 'docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md', 'docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md'
def git_show(p):
    r = subprocess.run(['git', '-C', ROOT, 'show', f'{BASE}:{p}'], capture_output=True, text=True)
    if r.returncode: print(f'NOT RUN: baseline {BASE[:7]} tidak tersedia ({r.stderr.strip()[:80]})'); sys.exit(2)
    return r.stdout
def block(t):
    a, b = t.index('<!-- DATA-CAKUPAN:MULAI -->'), t.index('<!-- DATA-CAKUPAN:SELESAI -->')
    seg = t[a:b]; y = re.search(r'```yaml\n(.*?)```', seg, re.S)
    return seg, yaml.safe_load(y.group(1))
def segment(seg, mod, nxt):
    i = seg.index(f'\n{mod}:'); j = seg.index(f'\n{nxt}:') if nxt else len(seg)
    return seg[i:j]
old_t, new_t = git_show(F), open(os.path.join(ROOT, F), encoding='utf-8').read()
(os_, oy), (ns, ny) = block(old_t), block(new_t)
fails = 0
for mod, nxt in (('W09', 'W10'), ('W10', 'W11'), ('W11', 'W12')):
    o, n = oy.get(mod) or {}, ny.get(mod) or {}
    nc, ne = len(o.get('concepts') or []), len(o.get('equivalence') or [])
    nonempty = nc == 18 and ne == 6 and all((c.get('concept') or '').strip() for c in o['concepts'])
    so, sn = segment(os_, mod, nxt), segment(ns, mod, nxt)
    same_y = json.dumps(o, sort_keys=True, ensure_ascii=False) == json.dumps(n, sort_keys=True, ensure_ascii=False)
    same_t = so == sn
    ok = nonempty and same_y and same_t and len(so) > 1000
    fails += not ok
    print(f'  {mod}: konsep {nc}, kesetaraan {ne}, segmen {len(so)} byte, sha256 baseline {hashlib.sha256(so.encode()).hexdigest()[:16]} '
          f'HEAD {hashlib.sha256(sn.encode()).hexdigest()[:16]}; YAML sama={same_y}; teks sama={same_t} → {"PASS" if ok else "FAIL"}')
fix01 = 'FIX-01' in segment(ns, 'W10', 'W11') or 'enam digit' in segment(ns, 'W10', 'W11')
print(f'  jejak FIX-01 di data W10 HEAD: {"ada" if fix01 else "TIDAK ADA"}'); fails += not fix01
w12 = ny.get('W12') or {}
print(f'  W12 (diisi CB-3.4): konsep {len(w12.get("concepts") or [])}, kesetaraan {len(w12.get("equivalence") or [])}')
c2 = git_show(F2) == open(os.path.join(ROOT, F2), encoding='utf-8').read()
print(f'  matriks Codex W13_W16 identik dengan baseline: {c2}'); fails += not c2
print(f'HASIL: {"PASS" if not fails else "FAIL"} ({fails} gagal)'); sys.exit(1 if fails else 0)
