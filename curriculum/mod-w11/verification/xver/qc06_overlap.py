"""QC-06/QC-11: pindai baris kode dan span kode yang SAMA PERSIS antara materi tidak dinilai (pelajaran, remedial)
dan butir bernilai (teori, concept, lab, proyek). Baris umum (input/konversi/print kosong) dikecualikan."""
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
    for s in spans_md(open(f, encoding='utf-8').read()): ungraded.setdefault(s, []).append(f.split('mod-w11/')[1])
graded = {}
files = sorted(glob.glob(f'{R}/theory/items/*.yaml')) + sorted(glob.glob(f'{R}/concept/items/*.yaml')) + sorted(glob.glob(f'{R}/lab/*/checks.yaml')) + [f'{R}/project/rubric.yaml']
for f in files:
    d = yaml.safe_load(open(f, encoding='utf-8'))
    keep = {k: v for k, v in d.items() if k not in ('reviewer_examples',)} if isinstance(d, dict) else d
    acc = set(); walk(keep, acc)
    for s in acc: graded.setdefault(s, []).append(f.split('mod-w11/')[1])
hits = []
for s in sorted(set(ungraded) & set(graded)):
    if len(s) < 8 or GENERIC.match(s) or s in TRIVIAL: continue
    hits.append((s, ungraded[s], graded[s]))
# Pola wajib yang memang harus diajarkan dan dipakai butir (review.md §8): tumpang-tindih ini diterima setelah tinjauan semantik
# manual. Hit lain = GAGAL (perlu ditinjau). Daftar ini klaim penyusun yang ditinjau manusia, bukan hasil otomatis.
ACCEPTED = {'isdigit()', 'split(";")', 'len(bagian) == 2', 'len(b) == 2', 'bagian[1]', 'bagian = input().split(";")', 'teks = input().strip()',
            'kode = input().strip().upper()', 'not (p or q)', 'not (p and q)'}
for h in hits: print('  SAMA:', repr(h[0]), '| materi:', sorted(set(h[1])), '| bernilai:', sorted(set(h[2]))[:4], '| diterima' if h[0] in ACCEPTED else '| BELUM DITERIMA')
new = [h[0] for h in hits if h[0] not in ACCEPTED]
print(f'span materi tidak dinilai: {len(ungraded)}; span bernilai: {len(graded)}; sama persis (non-generik, ≥8 karakter): {len(hits)}; '
      f'di luar daftar diterima: {len(new)}')
sys.exit(1 if new else 0)
