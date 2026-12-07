"""W12-R04: semua referensi berkas/skrip di W12 (Markdown, YAML, Python, blok W12 matriks) menunjuk berkas yang ada, dan setiap
rujukan bagian `review.md §N` menunjuk judul yang ada. Tanpa interpreter lintas versi (pemeriksaan statis yang dijalankan)."""
import os, re, glob, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.dirname(os.path.dirname(HERE)); ROOT = os.path.dirname(os.path.dirname(MOD))
# Nama yang BUKAN referensi berkas repository: berkas deliverable pelajar, berkas sementara skrip, dan pola nama
NOT_REPO = {'program.py', 'runner.py', 'solusi.py', 's.py', 'h.py', 'lab/act-0N/spec.md'}
# Penyebutan historis referensi mati yang sudah diperbaiki (register W12-R04) — diizinkan HANYA di review.md
HISTORICAL = {'verification/xver/' + 'xver_w12' + '.py'}   # ditulis terpisah agar skrip ini tidak merujuk dirinya
files = [f for f in glob.glob(os.path.join(MOD, '**', '*'), recursive=True) if os.path.isfile(f) and f.endswith(('.md', '.yaml', '.py'))]
mx = open(os.path.join(ROOT, 'docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md'), encoding='utf-8').read()
srcs = [(f, open(f, encoding='utf-8').read()) for f in files] + [('matriks blok W12', mx[mx.index('\nW12:'):mx.index('<!-- DATA-CAKUPAN:SELESAI -->')])]
pat = re.compile(r'(?<![\w/.])((?:\.\./)*(?:verification|docs|curriculum|xver|w12gen|lab|project|lessons|theory|concept|remedial)/[\w./-]*\w\.(?:py|md|yaml))|`(\w+\.py)`|\b(\w+_w12\.py)\b')
bases = [MOD, ROOT, os.path.join(MOD, 'verification'), HERE, os.path.join(MOD, 'verification', 'w12gen'), os.path.join(ROOT, 'docs', 'validation')]
bad, n = [], 0
for f, t in srcs:
    for m in pat.finditer(t):
        ref = m.group(1) or m.group(2) or m.group(3); n += 1
        if ref in NOT_REPO: continue
        if ref in HISTORICAL and f.endswith('review.md'): continue
        cands = ([os.path.join(os.path.dirname(f), ref)] if os.path.isabs(f) else []) + [os.path.join(b, ref) for b in bases]
        if not any(os.path.isfile(os.path.normpath(c)) for c in cands): bad.append((ref, os.path.relpath(f, ROOT) if os.path.isabs(f) else f))
rv = open(os.path.join(MOD, 'review.md'), encoding='utf-8').read()
heads = set(re.findall(r'^#{2,3} (\d+(?:\.\d+)?)\.? ', rv, re.M))
for f, t in srcs:
    for sec in re.findall(r'review\.md` §(\d+(?:\.\d+)?)|review\.md §(\d+(?:\.\d+)?)', t):
        s = sec[0] or sec[1]; n += 1
        if s not in heads: bad.append((f'review.md §{s}', f))
for s in re.findall(r'(?<![\w.])§(\d+(?:\.\d+)?)(?![\d])', rv):
    n += 1
    if s not in heads: bad.append((f'§{s} (di dalam review.md)', 'review.md'))
for b in sorted(set(bad)): print('  REFERENSI MATI:', b)
print(f'referensi diperiksa: {n}; mati: {len(set(bad))}'); sys.exit(1 if bad else 0)
