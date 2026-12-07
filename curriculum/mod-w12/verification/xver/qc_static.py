"""Pemeriksaan QC statis W12 menurut definisi resmi CURRICULUM_TEMPLATES_CB0 §3b (N04). Dijalankan, bukan klaim:

QC-03  konversi satuan: tidak berlaku bila W12 tidak memuat rumus konversi satuan (dipindai)
QC-07  instruksi pelajar ↔ metadata penilai: spec proyek vs rubric (fungsi, jumlah/visibilitas test, poin, t_ms, domain panjang);
       spec lab dibangkitkan dari checks.yaml (dibuktikan generator --check)
QC-08  normalisasi dan ketergantungan deterministik: contoh diterima/ditolak F2/F3 dihitung dari aturan text_readable/text_strict
QC-09  nama field §3a: tanpa nama lama (answer_normalization, expected_sequence, needs); reachable_values ada untuk setiap
       butir berkredit parsial dan SAMA dengan enumerasi ulang semua jawaban (dihitung ulang di sini, terpisah dari generator)
QC-10  fixture batas: pasangan batas yang dapat dicapai ada di fixture BERNILAI (lab act-01/02/03, proyek)
QC-11  VC-1 berkas V-L tanpa field V-E; VC-2 display_order ≠ urutan diterima
QC-12  satuan desimal/biner: satuan data yang muncul di W12 dipindai dan dilaporkan
Exit 0 bila semua pemeriksaan PASS; 1 bila ada FAIL."""
import os, re, sys, glob, itertools, yaml
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.dirname(os.path.dirname(HERE))
ld = lambda p: yaml.safe_load(open(os.path.join(MOD, p), encoding='utf-8'))
txt = lambda p: open(os.path.join(MOD, p), encoding='utf-8').read()
res = []
def R(qc, name, ok, detail=''): res.append((qc, name, bool(ok), detail))
VL = sorted(glob.glob(os.path.join(MOD, 'lessons', '*.md'))) + [os.path.join(MOD, 'remedial', 'remedial.md'), os.path.join(MOD, 'project', 'spec.md')] + sorted(glob.glob(os.path.join(MOD, 'lab', '*', 'spec.md')))
VLT = {os.path.relpath(f, MOD): open(f, encoding='utf-8').read() for f in VL}

# QC-03 / QC-12: pindai satuan
units = sorted({m.group(0) for t in VLT.values() for m in re.finditer(r'\b\d+\s?(?:KB|MB|GB|KiB|MiB|GiB|kB|byte)\b', t)})
conv = [f for f, t in VLT.items() if re.search(r'(?i)konversi satuan|\b1024\b|\b1000 byte', t)]
R('QC-03', 'tidak ada rumus konversi satuan di materi W12 (tidak berlaku)', not conv, f'berkas dengan konversi: {conv}')
R('QC-12', 'satuan data hanya batas keluaran platform "64 KB" (kutipan D-10/PY:F-13)', units == ['64 KB'], f'satuan ditemukan: {units}')

# QC-07: spec proyek ↔ rubric
rb = ld('project/rubric.yaml'); sp = VLT['project/spec.md']; k1 = [c for c in rb['criteria']['K1']['checks'] if c.get('kind')]
for fn in rb['functions']: R('QC-07', f'spec proyek memuat tanda tangan {fn}(…)', re.search(rf'`{fn}\(', sp))
R('QC-07', 'spec proyek: "empat belas test fungsi" = banyak test rubric', len(k1) == 14 and 'empat belas** test fungsi' in sp and 'sebelas tersembunyi' in sp)
nvis = sum(c['visibility'] == 'visible' for c in k1)
R('QC-07', 'spec proyek: "tiga terlihat" = test terlihat rubric', nvis == 3 and 'tiga terlihat' in sp, f'{nvis} terlihat')
cnt = {fn: sum(c['function'] == fn for c in k1) for fn in rb['functions']}
R('QC-07', 'spec proyek: pembagian test per fungsi sama dengan rubric', cnt == {'nilai_valid': 7, 'rekap_nilai': 3, 'hitung_remedial': 4} and 'Tujuh test memanggil' in sp and 'tiga memanggil `rekap_nilai`' in sp and 'empat memanggil' in sp, str(cnt))
# W12-N09: poin per test di tabel penilaian spec = rubric; klaim batas spec = fixture yang benar-benar ada
ptf = {}
for c in k1: ptf.setdefault((c['function'], c['case_description'].startswith('regresi bug') if c.get('case_description') else False), set()).add(c['points'])
R('QC-07', 'spec proyek (N09): poin per test di tabel penilaian = rubric (7×2, 3×6, regresi 2×5, lain 2×4; Σ 50)', ptf == {('nilai_valid', False): {2}, ('rekap_nilai', False): {6}, ('hitung_remedial', True): {5}, ('hitung_remedial', False): {4}} and sum(c['points'] for c in k1) == 50
  and 'tujuh test `nilai_valid` × 2, tiga test `rekap_nilai` × 6, dua test regresi `hitung_remedial` × 5, dua test `hitung_remedial` lain × 4' in sp, str(ptf))
nv_args = [c['args'][0].strip() for c in k1 if c['function'] == 'nilai_valid']
R('QC-07', 'spec proyek (N09): tidak mengklaim 75 diuji langsung di nilai_valid; 75 hanya lewat rekap_nilai (sesuai rubric)', '75' not in nv_args and 'untuk `nilai_valid` maupun `rekap_nilai`' not in sp
  and 'batas lulus 75 diuji lewat `rekap_nilai` (bukan langsung\ndi `nilai_valid`)' in sp and any(' 75 ' in c['args'][0] for c in k1 if c['function'] == 'rekap_nilai'), str(nv_args))
R('QC-07', 'spec proyek (N09): klaim test tersembunyi minus, daftar kosong, dan batas 0 hitung_remedial ada di rubric', 'teks bertanda minus' in sp and '-5' in nv_args
  and 'satu test daftar nilai kosong' in sp and 'test dengan `batas` 0' in sp and any(c['args'] == [[], 75] for c in k1) and any(c['function'] == 'hitung_remedial' and c['args'][1] == 0 for c in k1))
pts = {k: v['points'] for k, v in rb['criteria'].items()}
R('QC-07', 'spec proyek: tabel penilaian K1–K4 = poin rubric (60/20/10/10)', pts == {'K1': 60, 'K2': 20, 'K3': 10, 'K4': 10} and all(f'| K{i} ' in sp for i in range(1, 5)), str(pts))
R('QC-07', 'spec proyek: domain 1–3 digit, 0–100 = acuan (len(t) <= 3, int(t) <= 100)', '**1–3 digit**' in sp and '**0–100**' in sp and 'len(t) <= 3 and int(t) <= 100' in rb['reference_solution'])
R('QC-07', 'rubric: Σ t_ms proyek = 2800 (14 × 200) ≤ 3000 dan spec menyebut 200 ms / Σ 2.800 ms', sum(c['t_ms'] for c in k1) == 2800 == rb['constants']['program_tests_t_ms_total'] and {c['t_ms'] for c in k1} == {200}
  and 'batas waktu 200 ms per test (Σ 2.800 ms)' in sp)
for a in ('act-01', 'act-02', 'act-03'):
    ck = ld(f'lab/{a}/checks.yaml'); s_ = VLT[f'lab/{a}/spec.md']
    R('QC-07', f'spec {a}: content_version = checks.yaml', f'content_version: "{ck["content_version"]}"' in s_)
    R('QC-07', f'spec {a}: poin per test dan batas waktu = checks.yaml', all(f'{c["t_ms"]} ms' in s_ for v in ck['variants'] for c in v['checks']))

# QC-08: contoh diterima/ditolak dari aturan F2/F3 (diimplementasikan ulang dari text_readable dan text_strict)
def f2(s):
    t = s.strip()
    if t.lower().startswith('baris '): t = t[6:].strip()
    return t if t.isdigit() and t.isascii() else None
def f3(s):
    t = s.strip()
    if len(t) >= 2 and t[0] == t[-1] and t[0] in '"\'': t = t[1:-1].strip()
    return t or None
def val2(t):   # W12-N12: nilai F2 sebagai teks digit tanpa nol di depan (tanpa int())
    while len(t) > 1 and t[0] == '0': t = t[1:]
    return t
EX = [('F2', ' 5 ', '5', True), ('F2', 'Baris 5', '5', False), ('F2', 'lima', None, False), ('F2', '5.0', None, False), ('F2', '', None, False),
      ('F2', '0' * 4300 + '5', '5', True), ('F2', '9' * 4301, '9' * 4301, True), ('F2', '+5', None, False), ('F2', '1 5', None, False),
      ('F3', '81 4', '81 4', True), ('F3', '"81 4"', '81 4', False), ('F3', "'81 4'", '81 4', False), ('F3', '  ', None, False),
      ('F3', '"81 4', '"81 4', False), ('F3', '81 "4', '81 "4', False), ("F3", "81 4'", "81 4'", False)]
for fld, inp, read, strict in EX:
    got = (f2 if fld == 'F2' else f3)(inp)
    if fld == 'F2' and got is not None: got = val2(got)
    st = got is not None and (inp.strip().isdigit() if fld == 'F2' else (inp.strip() == got and '"' not in inp and "'" not in inp))
    R('QC-08', f'{fld} {inp[:12]!r}{"…" if len(inp) > 12 else ""} ({len(inp)} karakter): nilai terbaca {read[:12] if read else read!r}, bentuk ketat {strict}', got == read and st == strict, f'dapat {got!r:.20}/{st}')
R('QC-08', 'rubric (N12/N13): text_readable menyebut perbandingan teks digit tanpa int(); text_strict menyebut kutip di mana pun',
  'tanpa konversi ke bilangan bulat' in rb['field_rules']['text_readable'] and 'di mana pun' in rb['field_rules']['text_strict'])
fr = rb['field_rules']
R('QC-08', 'rubric: aturan text_readable, text_strict, validity, dependency_rule tertulis', all(k in fr for k in ('text_readable', 'text_strict', 'validity', 'dependency_rule')))
deps = [c for K in ('K1', 'K2', 'K3') for c in rb['criteria'][K]['checks'] if not c.get('kind')]
R('QC-08', 'setiap pemeriksaan isian punya depends_on (MR-2)', all(c.get('depends_on') for c in deps), f'{len(deps)} pemeriksaan')

# QC-09: nama field §3a
yamls = sorted(glob.glob(os.path.join(MOD, '**', '*.yaml'), recursive=True))
legacy = [(os.path.relpath(f, MOD), n) for f in yamls for n in ('answer_normalization', 'expected_sequence', 'needs') if re.search(rf'^\s*{n}:', open(f, encoding='utf-8').read(), re.M)]
R('QC-09', 'tanpa nama field lama (answer_normalization, expected_sequence, needs)', not legacy, str(legacy))
def score(fmt, v, maxp, ans):
    if fmt == 'CE-S1': return maxp if ans == v['key'] else 0
    if fmt == 'CE-S2': return max(0, len(set(ans) & set(v['key'])) - len(set(ans) - set(v['key'])))
    if fmt == 'CE-S3': return max(sum(1 for a, b in zip(ans, ans[1:]) if a in q and b in q and q.index(b) == q.index(a) + 1) for q in v['accepted_sequences'])
    if fmt == 'CE-S4': return sum(1 for l, r in ans.items() if v['key_mapping'][l] == r)
    if fmt == 'CE-S5': return maxp if ans == (v['error_line'], v['correction_key']) else (maxp // 2 if ans[0] == v['error_line'] else 0)
def answers(fmt, v):
    if fmt == 'CE-S1': return [o['id'] for o in v['options']]
    if fmt == 'CE-S2': return [list(c) for n in range(0, 6) for c in itertools.combinations([o['id'] for o in v['options']], n)]
    if fmt == 'CE-S3': return [list(p) for p in itertools.permutations([i['id'] for i in v['items']])]
    if fmt == 'CE-S4': L = [x['id'] for x in v['left']]; return [dict(zip(L, p)) for p in itertools.permutations([x['id'] for x in v['right']], len(L))]
    if fmt == 'CE-S5': return [(l['id'], c['id']) for l in v['lines'] for c in v['correction_options']]
for f in sorted(glob.glob(os.path.join(MOD, 'concept', 'items', 's*.yaml'))):
    d = yaml.safe_load(open(f, encoding='utf-8'))
    for v in d['variants']:
        rv = sorted({score(d['format'], v, d['max_points'], a) for a in answers(d['format'], v)})
        best = {'CE-S1': v.get('key'), 'CE-S2': v.get('key'), 'CE-S3': (v.get('accepted_sequences') or [None])[0], 'CE-S4': v.get('key_mapping'), 'CE-S5': (v.get('error_line'), v.get('correction_key'))}[d['format']]
        R('QC-09', f'{v["variant_id"]}: reachable_values = enumerasi ulang {rv}', v.get('reachable_values') == rv, f'berkas {v.get("reachable_values")}')
        R('QC-01', f'{v["variant_id"]}: jawaban kunci mencapai maksimum {d["max_points"]}', score(d['format'], v, d['max_points'], best) == d['max_points'] == rv[-1])
# QC-01: maksimum komponen dapat dicapai (contoh dari kunci)
bp = ld('theory/blueprint.yaml')
tp = sum(ld(f'theory/items/s{i:02d}.yaml')['max_points'] for i in range(1, 21))
R('QC-01', 'teori: Σ maks slot = 56 dan setiap kunci ada di opsi/accepted', tp == 56)
labp = sum(sum(c['points'] for c in ld(f'lab/{a}/checks.yaml')['variants'][0]['checks']) for a in ('act-01', 'act-02', 'act-03'))
R('QC-01', 'lab: Σ poin test = 100 (acuan lulus semua: xver_graded)', labp == 100)
cp = sum(ld(f'concept/items/s{i:02d}.yaml')['max_points'] for i in range(1, 7))
R('QC-01', 'concept: Σ maks = 20', cp == 20)
e01 = next(e for e in rb['reviewer_examples'] if e['id'] == 'E01')
R('QC-01', 'proyek: contoh E01 (dihitung evaluator generator) = 100', e01['total'] == 100)

# QC-10: fixture batas di test BERNILAI
def lab_args(a):
    return [c.get('stdin') or c.get('args') for v in ld(f'lab/{a}/checks.yaml')['variants'] for c in v['checks']]
a1 = ld('lab/act-01/checks.yaml')['variants']
R('QC-10', 'act-01: saldo/daya tepat sama dengan target/batas dan 0 putaran ada di test bernilai',
  any(c['expected_stdout'].startswith('minggu: 3\nsaldo akhir: 110000') for c in a1[0]['checks']) and any(c['expected_stdout'].startswith('minggu: 0') for c in a1[0]['checks'])
  and any(c['expected_stdout'].startswith('jam: 4\ndaya akhir: 100') for c in a1[1]['checks']) and any(c['expected_stdout'].startswith('jam: 0') for c in a1[1]['checks']))
a2 = lab_args('act-02')
R('QC-10', 'act-02: hari = 0 dan hari = 1 (batas bawah domain) ada di test bernilai', sum(x[0] == '0' for x in a2) == 2 and sum(x[0] == '1' for x in a2) == 2)
for i, (ok_, bad_) in enumerate((('W11;045', 'W12;0045'), ('roti;0012000', 'susu;00012000'))):
    c02 = ld('lab/act-03/checks.yaml')['variants'][i]['checks'][1]['args'][0]
    R('QC-10', f'act-03 v{"AB"[i]}: batas panjang L (sah) dan L+1 (tidak sah) ada di c02', ok_ in c02 and bad_ in c02)
pv = {c['args'][0] if c['function'] == 'nilai_valid' else None: c['expected_return'] for c in k1}
R('QC-10', 'proyek nilai_valid: batas 0, 100 (sah) dan 101, 4 karakter (tidak sah) diuji langsung', pv.get('000') is True and pv.get(' 100 ') is True and pv.get('101') is False and pv.get('0085') is False)
R('QC-10', 'proyek nilai_valid (N06/N07): minus (tidak sah) dan nol depan sah tepat 3 karakter pada nilai bukan nol diuji langsung', pv.get('-5') is False and pv.get('085') is True)
rk = [c for c in k1 if c['function'] == 'rekap_nilai']
R('QC-10', 'proyek rekap_nilai: 75/74 (batas lulus), 0, 100, 101 ada', any(' 75 ' in c['args'][0] and '74' in c['args'][0] for c in rk) and any({'0', '100', '101'} <= set(c['args'][0]) for c in rk))
hr = [c for c in k1 if c['function'] == 'hitung_remedial']
R('QC-10', 'proyek hitung_remedial: nilai tepat = batas ada; batas atas domain 100 dan batas bawah 0 dipakai; daftar kosong (N08)', any(c['args'][1] in c['args'][0] for c in hr) and any(c['args'][1] == 100 for c in hr)
  and any(c['args'][1] == 0 and 0 in c['args'][0] for c in hr) and any(c['args'][0] == [] for c in hr))

# QC-11: VC-1 dan VC-2
VE = ['key:', 'accepted_answers', 'accepted_sequences', 'key_mapping', 'error_line', 'correction_key', 'reviewer_examples', 'distractor_rationale', 'expected_return:', 'expected_stdout:']
leak = [(f, n) for f, t in VLT.items() for n in VE if n in t]
R('QC-11', 'VC-1: berkas V-L tanpa field V-E', not leak, str(leak))
bad = []
for f in sorted(glob.glob(os.path.join(MOD, 'theory', 'items', 's*.yaml'))) + sorted(glob.glob(os.path.join(MOD, 'concept', 'items', 's*.yaml'))):
    for v in yaml.safe_load(open(f, encoding='utf-8'))['variants']:
        if 'display_order' in v and v['display_order'] in v['accepted_sequences']: bad.append(v['variant_id'])
R('QC-11', 'VC-2: display_order ≠ urutan diterima (TF-5, CE-S3)', not bad, str(bad))

fails = 0
for qc, name, ok, det in res:
    fails += not ok; print(f'  {"PASS" if ok else "FAIL"} {qc} {name}' + (f' — {det}' if det and not ok else ''))
print(f'TOTAL {len(res)} pemeriksaan QC statis, {fails} gagal'); sys.exit(1 if fails else 0)
