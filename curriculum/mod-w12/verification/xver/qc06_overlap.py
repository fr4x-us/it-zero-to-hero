"""QC-06/QC-11 W12: bandingkan materi tidak dinilai (pelajaran, remedial) dengan butir bernilai (teori, concept, lab, proyek).

Dua tingkat (W12 memakai pola perulangan yang idiomatis, sehingga baris tunggal yang sama tidak dapat dihindari):
  1. JENDELA 3 baris kode berurutan (ternormalisasi) yang sama persis → GAGAL kecuali ada di ACCEPTED_WINDOWS.
     Ini mendeteksi program/potongan program yang disalin (mis. contoh pelajaran yang sama dengan butir).
  2. BARIS atau span tunggal yang sama → dilaporkan sebagai INFO dengan daftar berkasnya; ditinjau manual (review.md §8).
Baris umum (input/konversi/print kosong) dikecualikan."""
import re, yaml, glob, sys, os
sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def norm(s): return ' '.join(s.strip().strip('`').split())
def spans_md(t):
    out = set()
    for b in re.findall(r'```(?:python|text)?\n(.*?)```', t, re.S): out |= {norm(l) for l in b.splitlines()}
    t2 = re.sub(r'```.*?```', '', t, flags=re.S)
    out |= {norm(x) for x in re.findall(r'`([^`]+)`', t2)}
    return out
def walk(o, acc):
    if isinstance(o, dict): [walk(v, acc) for v in o.values()]
    elif isinstance(o, list): [walk(v, acc) for v in o]
    elif isinstance(o, str):
        acc |= {norm(l) for l in o.splitlines()}; acc |= {norm(x) for x in re.findall(r'`([^`]+)`', o)}
GENERIC = re.compile(r'^(\w+ = (int|float)\(input\(\)\)|\w+ = input\(\)|print\(\)|input\(\)|int\(\)|float\(\)|print|#.*|[\w\s]+|-?[\d.]+)$')
TRIVIAL = {'print(x)', 'x = 3', 'x = 5'}
ungraded = {}
for f in sorted(glob.glob(f'{R}/lessons/*.md')) + [f'{R}/remedial/remedial.md']:
    for s in spans_md(open(f, encoding='utf-8').read()): ungraded.setdefault(s, []).append(f.split('mod-w12/')[1])
graded = {}
files = sorted(glob.glob(f'{R}/theory/items/*.yaml')) + sorted(glob.glob(f'{R}/concept/items/*.yaml')) + sorted(glob.glob(f'{R}/lab/*/checks.yaml')) + [f'{R}/project/rubric.yaml']
for f in files:
    d = yaml.safe_load(open(f, encoding='utf-8'))
    keep = {k: v for k, v in d.items() if k not in ('reviewer_examples',)} if isinstance(d, dict) else d
    acc = set(); walk(keep, acc)
    for s in acc: graded.setdefault(s, []).append(f.split('mod-w12/')[1])
hits = []
for s in sorted(set(ungraded) & set(graded)):
    if len(s) < 8 or GENERIC.match(s) or s in TRIVIAL: continue
    hits.append((s, ungraded[s], graded[s]))
# Pola wajib yang memang harus diajarkan dan dipakai butir (review.md §8): tumpang-tindih ini diterima setelah tinjauan semantik
# manual. Hit lain = GAGAL (perlu ditinjau). Daftar ini klaim penyusun yang ditinjau manusia, bukan hasil otomatis.
def windows(code):
    ls = [norm(l) for l in code.splitlines() if l.strip() and not l.strip().startswith('#')]
    return {' ⏎ '.join(ls[i:i + 3]) for i in range(len(ls) - 2)}
def code_strings(o, acc):
    if isinstance(o, dict): [code_strings(v, acc) for v in o.values()]
    elif isinstance(o, list): [code_strings(v, acc) for v in o]
    elif isinstance(o, str) and o.count('\n') >= 2: acc.add(o)
uw = {}
for f in sorted(glob.glob(f'{R}/lessons/*.md')) + [f'{R}/remedial/remedial.md']:
    for b in re.findall(r'```python\n(.*?)```', open(f, encoding='utf-8').read(), re.S):
        for w in windows(b): uw.setdefault(w, []).append(f.split('mod-w12/')[1])
gw = {}
for f in files:
    acc = set(); code_strings(yaml.safe_load(open(f, encoding='utf-8')), acc)
    for c in acc:
        for w in windows(c): gw.setdefault(w, []).append(f.split('mod-w12/')[1])
# Jendela yang sama dan diterima setelah tinjauan manual (alasan di review.md §8). Kosong = tidak ada yang diterima.
ACCEPTED_WINDOWS = set()
wh = sorted(set(uw) & set(gw))
for w in wh: print('  JENDELA SAMA:', repr(w), '| materi:', sorted(set(uw[w])), '| bernilai:', sorted(set(gw[w]))[:4], '| diterima' if w in ACCEPTED_WINDOWS else '| BELUM DITERIMA')
for h in hits: print('  INFO baris sama:', repr(h[0]), '| materi:', sorted(set(h[1])), '| bernilai:', sorted(set(h[2]))[:4])
new = [w for w in wh if w not in ACCEPTED_WINDOWS]
print(f'jendela 3 baris materi: {len(uw)}; bernilai: {len(gw)}; sama: {len(wh)}; di luar daftar diterima: {len(new)}; '
      f'baris/span tunggal sama (INFO): {len(hits)}')
sys.exit(1 if new else 0)
