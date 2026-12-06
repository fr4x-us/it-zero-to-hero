"""Pemeriksa dokumentasi modul W9–W16 (INT-02, Issue #54; kontrak docs/CURRICULUM_INTERMODULE_CONTRACT.md).

Status per modul (kontrak §13) — tidak ada PASS palsu:
  NOT_PRODUCED  folder curriculum/mod-wNN/ belum ada; tidak ada klaim isi/cakupan
  PARTIAL       folder ada tetapi berkas wajib, solusi acuan, contoh negatif, atau data cakupan QC-13 belum lengkap,
                atau status dokumentasi belum PRODUCED, atau cakupan masih OPEN; pemeriksaan hanya pada bagian yang ada
  FAIL          ada pemeriksaan yang gagal
  PASS          semua berkas wajib ada, semua pemeriksaan STRUKTUR/HITUNG lulus, data cakupan lengkap dan semua PASS

PASS = lolos pemeriksaan dokumentasi PENULIS; bukan review independen, bukan penerimaan owner, bukan runtime Android.

  python3 docs/validation/check_w09_w16.py                 # semua modul W9–W16
  python3 docs/validation/check_w09_w16.py --require 09    # exit 1 bila W9 bukan PASS (dipakai sebelum PR modul)
  python3 docs/validation/check_w09_w16.py --root DIR      # akar kurikulum lain (uji)"""
import math, re, sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).parent))
from lib import ROOT, CUR
import w916_lib as W
from build_matrix import item_key_errors

REG, TOPIC = W.REG, W.TOPIC
BASE_S = {'TF-1': 45, 'TF-2': 75, 'TF-3': 60, 'TF-4': 90, 'TF-5': 75}
EXTRA = {'D1': 0, 'D2': 30, 'D3': 60}
PTS = {'D1': 2, 'D2': 3, 'D3': 4}
CE_FORMATS = {'CE-S1', 'CE-S2', 'CE-S3', 'CE-S4', 'CE-S5'}
WEIGHTS = {'theory': 30, 'lab': 40, 'project': 20, 'concept': 10}
MR_A = {'K1': 60, 'K2': 20, 'K3': 10, 'K4': 10}
STATUSES = ('PASS', 'PARTIAL', 'FAIL', 'NOT_PRODUCED')

class Result:
    def __init__(self, m):
        self.m, self.errors, self.missing, self.notes, self.counts = m, [], [], [], {}
    def err(self, msg): self.errors.append(msg)
    def miss(self, msg): self.missing.append(msg)
    @property
    def status(self):
        if self.counts.get('exists') is False: return 'NOT_PRODUCED'
        if self.errors: return 'FAIL'
        if self.missing: return 'PARTIAL'
        return 'PASS'

def _load(root, rel):
    p = root / rel
    if not p.exists(): return None
    try:
        return yaml.safe_load(open(p, encoding='utf-8'))
    except yaml.YAMLError as ex:
        return {'__yaml_error__': str(ex)}

def required_files(m):
    meta = REG['modules'][m]; n = REG['theory'][meta['theory']]['slot_count']
    fs = ['module.yaml', 'theory/blueprint.yaml', 'project/spec.md', 'project/rubric.yaml', 'remedial/remedial.md', 'review.md']
    fs += [f'lessons/les-{i:02d}.md' for i in range(1, 5)]
    fs += [f'theory/items/s{i:02d}.yaml' for i in range(1, n + 1)]
    fs += [f'concept/items/s{i:02d}.yaml' for i in range(1, 7)]
    for a in range(1, 4): fs += [f'lab/act-{a:02d}/spec.md', f'lab/act-{a:02d}/checks.yaml']
    return fs

def discover(root=CUR):
    """Kembalikan (modul terdaftar yang ada, folder tak dikenal). Folder mod-w01..mod-w08 tidak disentuh."""
    found, unknown = [], []
    for d in sorted(Path(root).glob('mod-w*')):
        mm = re.fullmatch(r'mod-w(\d\d)', d.name)
        if not mm: unknown.append(d.name); continue
        if mm.group(1) in REG['modules']: found.append(mm.group(1))
        elif int(mm.group(1)) > 8: unknown.append(d.name)
    return found, unknown

# ---------------- module.yaml ----------------
def check_module_yaml(r, M, m, anchors, decision_log, git):
    meta = REG['modules'][m]
    if M is None: return
    if '__yaml_error__' in M: r.err(f'module.yaml YAML tidak sah: {M["__yaml_error__"][:80]}'); return
    exp = {'module_id': f'mod-w{m}', 'week': int(m), 'phase': meta['phase'], 'nominal_minutes': 480}
    for k, v in exp.items():
        if M.get(k) != v: r.err(f'module.yaml {k} = {M.get(k)!r} ≠ {v!r}')
    if M.get('prerequisites') != [meta['prerequisite']]: r.err(f'prerequisites {M.get("prerequisites")} ≠ [{meta["prerequisite"]}] (unlock linear, D-27)')
    st = M.get('status') or {}
    for k in ('documentation', 'reviewed', 'owner_accepted', 'runtime_verified', 'learner_tested'):
        if k not in st: r.err(f'status.{k} tidak ada (TPL-01)')
    if st.get('documentation') != 'PRODUCED': r.miss(f'status.documentation = {st.get("documentation")!r} (belum PRODUCED)')
    if st.get('runtime_verified') not in ('NO', 'NOT_VERIFIED', 'NOT_APPLICABLE', False, None):
        r.err(f'status.runtime_verified = {st.get("runtime_verified")!r}: verifikasi runtime Android tidak boleh diklaim (O-04, LB-2)')
    # TPL-01a + R6-01: penerimaan hanya sah dengan jangkar tepercaya terpisah
    from check_acceptance import trust_errors
    terr, trusted = trust_errors(m, M, anchors, decision_log, git)
    for e in terr: r.err(f'penerimaan: {e}')
    if trusted and r.root == CUR:
        # TPL-01a untuk modul W9+ yang sudah berjangkar (dicatat tugas INT jangkar, MA-P8/MA-P11): isi yang diterima tidak
        # boleh berubah diam-diam; fungsi yang sama dengan W1–W8 (check_acceptance.validate, diuji di sana).
        import check_acceptance as A
        acc = M.get('acceptance') or {}
        errs, _ = A.validate(m, A.current_variants(m), A.baseline_variants(m, trusted), acc, A.current_shared(m), A.baseline_shared(m, trusted))
        for e in errs: r.err(f'penerimaan TPL-01a: {e}')
    los = M.get('learning_objectives') or []
    comps = [lo.get('competency') for lo in los]
    if len(los) != 6: r.err(f'learning_objectives {len(los)} ≠ 6 (1 LO ↔ 1 kompetensi ↔ 1 slot concept)')
    if len(set(comps)) != len(comps) or not all(str(c).startswith(f'comp-w{m}-') for c in comps): r.err(f'kompetensi tidak unik/berprefiks comp-w{m}-: {comps}')
    comp = {c.get('id', '').split('.')[-1]: c for c in (M.get('components') or [])}
    for k, w in WEIGHTS.items():
        if k not in comp: r.err(f'komponen {k} tidak ada'); continue
        if comp[k].get('weight_percent') != w: r.err(f'bobot {k} {comp[k].get("weight_percent")} ≠ {w} (BL:27–30)')
        mp = comp[k].get('max_points')
        if not isinstance(mp, int) or isinstance(mp, bool) or not 0 < mp <= 10000: r.err(f'max_points {k} tidak sah (D-12)')
    sch = M.get('schedule') or {}; ha = REG['ha_a_minutes'][meta['hours']]
    if sch.get('allocation_minutes') != ha: r.err(f'schedule.allocation_minutes ≠ HA-A {meta["hours"]} (D-32): {sch.get("allocation_minutes")}')
    if sch.get('total_minutes') != 480: r.err('schedule.total_minutes ≠ 480 (CA-09)')
    lessons = M.get('lessons') or []
    if lessons and sum(l.get('minutes', 0) for l in lessons) != ha['material_and_practice']:
        r.err(f'jumlah menit pelajaran {sum(l.get("minutes", 0) for l in lessons)} ≠ M {ha["material_and_practice"]} (HA-A)')
    return comp

# ---------------- teori ----------------
def check_theory(r, root, m, comp):
    meta = REG['modules'][m]; T = REG['theory'][meta['theory']]; d = f'mod-w{m}'
    bp = _load(root, f'{d}/theory/blueprint.yaml')
    if not bp: return []
    if bp.get('slot_count') != T['slot_count']: r.err(f'blueprint slot_count {bp.get("slot_count")} ≠ {T["slot_count"]}')
    if bp.get('difficulty_counts') != T['difficulty_counts']: r.err(f'distribusi kesulitan {bp.get("difficulty_counts")} ≠ {T["difficulty_counts"]} (40/40/20)')
    if bp.get('max_points') != T['max_points']: r.err(f'blueprint max_points {bp.get("max_points")} ≠ {T["max_points"]} (TP-B)')
    if comp.get('theory', {}).get('max_points') not in (None, T['max_points']): r.err('module.yaml theory.max_points ≠ blueprint')
    slots = bp.get('slots') or []
    if len(slots) != T['slot_count']: r.err(f'blueprint slots {len(slots)} ≠ {T["slot_count"]}')
    S = 0; codes = []
    for s in slots:
        f, dif = s.get('format'), s.get('difficulty')
        if f not in BASE_S or dif not in EXTRA: r.err(f'slot {s.get("slot")}: format/kesulitan tidak sah'); continue
        if s.get('points') != PTS[dif]: r.err(f'slot {s.get("slot")}: poin {s.get("points")} ≠ TP-B {PTS[dif]}')
        if s.get('estimated_seconds') != BASE_S[f] + EXTRA[dif]: r.err(f'slot {s.get("slot")}: estimated_seconds ≠ A.4')
        S += BASE_S[f] + EXTRA[dif]
    buf = math.ceil(S * 11 / 10); std = max(10, math.ceil(buf / 60) + 2)
    du = bp.get('duration') or {}
    if du.get('standard_minutes') != std: r.err(f'durasi standar {du.get("standard_minutes")} ≠ rumus A.4 {std}')
    if std > T['max_standard_minutes']: r.err(f'durasi {std} > {T["max_standard_minutes"]} menit (U − review 12)')
    if du.get('accessibility_TA_B_minutes') not in (None, min(68, math.ceil(std * 3 / 2))): r.err('TA-B ≠ ⌈standar × 3/2⌉')
    BP = {s.get('slot'): s for s in slots}
    for i in range(1, T['slot_count'] + 1):
        sid = f's{i:02d}'; it = _load(root, f'{d}/theory/items/{sid}.yaml')
        if it is None: continue
        if '__yaml_error__' in it: r.err(f'teori {sid}: YAML tidak sah'); continue
        b = BP.get(sid, {})
        if it.get('slot_id') != f'mod-w{m}.theory.{sid}': r.err(f'teori {sid}: slot_id {it.get("slot_id")}')
        for k_it, k_bp in (('format', 'format'), ('difficulty', 'difficulty'), ('max_points', 'points'), ('competency', 'competency')):
            if b and it.get(k_it) != b.get(k_bp): r.err(f'teori {sid}: {k_it} {it.get(k_it)!r} ≠ blueprint {b.get(k_bp)!r}')
        codes += check_variants(r, it, f'mod-w{m}.theory.{sid}', f'item-w{m}-t-{sid}-', m, it.get('format'))
    return codes

def _structure(fmt, v):
    return tuple(len(v.get(k) or []) for k in ('options', 'items', 'left', 'right', 'lines', 'correction_options'))

def check_variants(r, doc, slot, item_prefix, m, fmt):
    vs = doc.get('variants') or []; codes = []
    ids = [v.get('variant_id') for v in vs]
    if ids != [f'{slot}.vA', f'{slot}.vB']: r.err(f'{slot}: varian harus tepat [vA, vB] berurutan (VR-B, VA-2), ada {ids}'); return codes
    for v, s in zip(vs, 'ab'):
        if v.get('item_id') != item_prefix + s: r.err(f'{v["variant_id"]}: item_id {v.get("item_id")} ≠ {item_prefix + s}')
        if not v.get('item_version'): r.err(f'{v["variant_id"]}: item_version tidak ada (TPL-17)')
        for e in item_key_errors(fmt, v): r.err(f'kunci: {e}')
        if fmt in ('TF-1', 'TF-2', 'TF-4') and v.get('options') and not v.get('distractor_rationale'):
            r.err(f'{v["variant_id"]}: distractor_rationale tidak ada (TPL-08)')
        if 'code' in v:
            for e in W.python_topic_errors(str(v['code']), m):
                if v.get('code_intentionally_invalid') and e.startswith('sintaks tidak sah'): continue
                r.err(f'{v["variant_id"]} code: {e}')
            codes.append(v['variant_id'])
        blob = ' '.join(str(v.get(k, '')) for k in ('accepted_answers', 'options', 'key'))
        for e in W.version_phrase_errors(blob): r.err(f'{v["variant_id"]}: {e}')
    if _structure(fmt, vs[0]) != _structure(fmt, vs[1]): r.err(f'{slot}: struktur varian berbeda {_structure(fmt, vs[0])} vs {_structure(fmt, vs[1])} (VA-1)')
    return codes

# ---------------- concept ----------------
def check_concept(r, root, m, comp):
    d = f'mod-w{m}'; slot_max = (comp.get('concept') or {}).get('slot_max_points') or {}; tot = 0
    for i in range(1, 7):
        sid = f's{i:02d}'; it = _load(root, f'{d}/concept/items/{sid}.yaml')
        if it is None: continue
        if '__yaml_error__' in it: r.err(f'concept {sid}: YAML tidak sah'); continue
        if it.get('slot_id') != f'mod-w{m}.concept.{sid}': r.err(f'concept {sid}: slot_id {it.get("slot_id")}')
        if it.get('format') not in CE_FORMATS: r.err(f'concept {sid}: format {it.get("format")} bukan CE-S1–CE-S5')
        rc = it.get('required_concepts')
        if not isinstance(rc, list) or not rc or len(set(rc)) != len(rc): r.err(f'concept {sid}: required_concepts kosong/ganda (TPL-13)')
        if slot_max and it.get('max_points') != slot_max.get(sid): r.err(f'concept {sid}: max_points {it.get("max_points")} ≠ module {slot_max.get(sid)}')
        tot += it.get('max_points') or 0
        check_variants(r, it, f'mod-w{m}.concept.{sid}', f'item-w{m}-c-{sid}-', m, it.get('format'))
    if comp.get('concept') and all((root / f'{d}/concept/items/s{i:02d}.yaml').exists() for i in range(1, 7)) and tot != comp['concept'].get('max_points'):
        r.err(f'jumlah poin concept {tot} ≠ komponen {comp["concept"].get("max_points")}')

# ---------------- lab dan pemeriksaan bernilai ----------------
def _cid(c):
    return c.get('check_id') or c.get('id') or '?'

def _leak(desc, chk):
    vals = []
    if chk.get('kind') == 'python_io':
        vals = [str(x) for x in (chk.get('stdin') or [])] + str(chk.get('expected_stdout', '')).split('\n')
    elif chk.get('kind') == 'python_call':
        vals = [str(x) for x in (chk.get('args') or [])] + [str(chk.get('expected_return'))]
    return [v.strip() for v in vals if len(v.strip()) >= 2 and v.strip() in str(desc)]

def check_python_variant(r, var, m, checks, label, fn_based):
    ref = var.get('reference_solution')
    if not ref: r.miss(f'{label}: reference_solution belum ada (KA-02.8)'); return
    for e in W.python_topic_errors(ref, m): r.err(f'{label} solusi acuan: {e}')
    for e in W.input_prompt_errors(ref): r.err(f'{label}: {e}')
    if fn_based:
        for e in W.module_level_io_errors(ref): r.err(f'{label}: {e}')
    idx = [c.get('test_index') for c in checks]
    if idx != list(range(1, len(checks) + 1)): r.err(f'{label}: test_index {idx} bukan 1..n berurutan (KA-02.5)')
    tsum = 0
    for c in checks:
        cid = _cid(c); t = c.get('t_ms')
        if not isinstance(t, int) or isinstance(t, bool) or t <= 0: r.err(f'{cid}: t_ms tidak sah (KA-02.5)')
        else: tsum += t
        if c.get('visibility') not in ('visible', 'hidden'): r.err(f'{cid}: visibility harus visible/hidden')
        if c.get('visibility') == 'hidden':
            if not str(c.get('case_description', '')).strip(): r.err(f'{cid}: test tersembunyi tanpa case_description (D-36)')
            lk = _leak(c.get('case_description', ''), c)
            if lk: r.err(f'{cid}: case_description membocorkan nilai {lk} (D-36 HF-A)')
        if c.get('kind') == 'python_io':
            for e in W.float_token_errors(str(c.get('expected_stdout', ''))): r.err(f'{cid}: {e}')
            for e in W.version_phrase_errors(str(c.get('expected_stdout', ''))): r.err(f'{cid}: {e}')
        res = W.python_check_result(ref, c)
        if res != 'PASS': r.err(f'{cid}: solusi acuan di CPython desktop → {res} (KA-02.8)')
    if tsum > TOPIC['python']['t_ms_budget_per_variant']: r.err(f'{label}: Σ t_ms {tsum} > 3.000 (D-24/D-35)')
    negs = var.get('negative_examples') or []
    if not negs: r.miss(f'{label}: negative_examples belum ada (KA-02.8)')
    for n in negs:
        if all(W.python_check_result(str(n.get('code', '')), c) == 'PASS' for c in checks):
            r.err(f'{label}: contoh negatif {n.get("name")!r} lulus semua test (test terlalu lemah, KA-02.8)')

def check_sql_variant(r, var, m, checks, label):
    if not var.get('schema_sql') or not (var.get('fixtures') or {}).get('visible') or not (var.get('fixtures') or {}).get('hidden'):
        r.miss(f'{label}: schema_sql/fixtures visible+hidden belum lengkap (SQ-3)'); return
    fx = var['fixtures']
    if fx['visible'] == fx['hidden']: r.err(f'{label}: fixture terlihat = tersembunyi (SQ-3)')
    if m == '13':
        for k in ('visible', 'hidden'):
            cnt = {}
            for s in fx[k]:
                mm = re.match(r'\s*INSERT\s+INTO\s+(\w+)', s, re.I)
                if mm: cnt[mm.group(1).lower()] = cnt.get(mm.group(1).lower(), 0) + 1
            if any(v > TOPIC['sql']['w13_max_rows_per_table'] for v in cnt.values()): r.err(f'{label}: > 50 baris per tabel (SQ-2)')
            if not any('NULL' in s.upper() for s in fx[k]): r.err(f'{label}: fixture {k} tanpa NULL (SQ-2)')
        tables = set(re.findall(r'CREATE\s+TABLE\s+(\w+)', var['schema_sql'], re.I))
        if not set(TOPIC['sql']['w13_tables']) <= {t.lower() for t in tables}: r.err(f'{label}: skema W13 bukan tema toko {sorted(tables)} (SQ-2)')
    for c in checks:
        cid = _cid(c)
        if not c.get('reference_query'): r.miss(f'{cid}: reference_query belum ada (KA-04.7)'); continue
        for k in ('visible', 'hidden'):
            for e in W.sql_check_errors(var, c, k): r.err(f'{cid}: {e}')
        negs = c.get('negative_examples') or []
        if not negs: r.miss(f'{cid}: negative_examples belum ada (KA-04.7)')
        for q in negs:
            if all(W.sql_result(var, c, q, k) for k in ('visible', 'hidden')): r.err(f'{cid}: query negatif {q[:40]!r} lolos semua fixture (KA-04.7)')

def check_html_variant(r, var, checks, label):
    ref = var.get('reference_solution')
    if not ref: r.miss(f'{label}: reference_solution belum ada'); return
    types = set(TOPIC['html']['rule_types'])
    for c in checks:
        for rule in c.get('rules') or []:
            if rule.get('type') not in types: r.err(f'{_cid(c)}: jenis aturan {rule.get("type")} tidak dikenal'); continue
            if not W.html_rule_ok(ref, rule): r.err(f'{_cid(c)}: solusi acuan gagal aturan {rule}')
        if not c.get('rules'): r.err(f'{_cid(c)}: tanpa rules (HT-2)')
    negs = var.get('negative_examples') or []
    if not negs: r.miss(f'{label}: negative_examples belum ada')
    for n in negs:
        try:
            if all(W.html_rule_ok(str(n.get('code', '')), rule) for c in checks for rule in (c.get('rules') or []) if rule.get('type') in types):
                r.err(f'{label}: contoh negatif {n.get("name")!r} lulus semua aturan')
        except Exception as ex:
            r.err(f'{label}: contoh negatif tidak dapat diurai ({type(ex).__name__})')

def check_git_variant(r, var, checks, label):
    steps = var.get('reference_steps')
    if not steps: r.miss(f'{label}: reference_steps belum ada (KA-05.7)'); return
    types = set(TOPIC['git']['rule_types'])
    try:
        g = W.git_play(steps)
    except W.GitError as ex:
        r.err(f'{label}: langkah acuan ditolak model GS-A: {ex}'); return
    for c in checks:
        rule = c.get('rule') or {}
        if rule.get('type') not in types: r.err(f'{_cid(c)}: jenis aturan Git {rule.get("type")} tidak dikenal'); continue
        if not W.git_rule_ok(g, rule): r.err(f'{_cid(c)}: langkah acuan tidak memenuhi {rule}')
    negs = var.get('negative_steps') or []
    if not negs: r.miss(f'{label}: negative_steps belum ada (KA-05.7)')
    for n in negs:
        try:
            gn = W.git_play(n)
            if all(W.git_rule_ok(gn, c.get('rule') or {}) for c in checks if (c.get('rule') or {}).get('type') in types):
                r.err(f'{label}: urutan negatif lulus semua pemeriksaan (KA-05.7)')
        except W.GitError:
            pass

KIND_OF = {'python': ('python_io', 'python_call'), 'sql': ('sql_query', 'sql_state'), 'html': ('html_rules',), 'git': ('git_state',)}

def scored_check_errors(c):
    """INT02-F04: definisi satu pemeriksaan bernilai lengkap (tanpa definisi = FAIL, bukan PASS)."""
    cid, k, e = _cid(c), c.get('kind'), []
    p = c.get('points')
    if not isinstance(p, int) or isinstance(p, bool) or p < 1: e.append(f'{cid}: points harus bilangan bulat ≥ 1')
    if k == 'python_io':
        if not isinstance(c.get('stdin'), list): e.append(f'{cid}: stdin harus daftar baris (KA-02.1)')
        if not isinstance(c.get('expected_stdout'), str) or not c['expected_stdout'].strip(): e.append(f'{cid}: expected_stdout hilang/kosong (KA-02.3)')
    elif k == 'python_call':
        if not isinstance(c.get('function'), str) or not c['function']: e.append(f'{cid}: function hilang (KA-03.1)')
        if not isinstance(c.get('args'), list): e.append(f'{cid}: args harus daftar (KA-03.2)')
        if 'expected_return' not in c or c['expected_return'] is None: e.append(f'{cid}: expected_return hilang/null (KA-03.2)')
    elif k in ('sql_query', 'sql_state'):
        er = c.get('expected_rows')
        if not isinstance(er, dict) or not all(isinstance(er.get(x), list) for x in ('visible', 'hidden')): e.append(f'{cid}: expected_rows visible+hidden hilang (KA-04.4)')
        if k == 'sql_state' and not c.get('check_table'): e.append(f'{cid}: sql_state tanpa check_table (SQ-8)')
    elif k == 'html_rules':
        if not isinstance(c.get('rules'), list) or not c['rules']: e.append(f'{cid}: tanpa rules (HT-2)')
    elif k == 'git_state':
        rule = c.get('rule')
        if not isinstance(rule, dict) or not rule.get('type'):
            e.append(f'{cid}: tanpa rule (GT-3)')
        else:
            rule_type = rule['type']
            fields = {'historical_file_equals': ('branch', 'file'), 'branch_origin': ('branch', 'source'),
                      'conflict_resolved': ('branch', 'source', 'file')}.get(rule_type, ())
            for name in fields:
                if not isinstance(rule.get(name), str) or not rule[name].strip():
                    e.append(f'{cid}: {name} wajib teks tidak kosong ({rule_type})')
            if rule_type == 'historical_file_equals' and not isinstance(rule.get('content'), str):
                e.append(f'{cid}: content wajib teks ({rule_type})')
            if rule_type == 'historical_file_equals' or (rule_type == 'branch_origin' and 'first_parent_index' in rule):
                index = rule.get('first_parent_index')
                if type(index) is not int or index < 1:
                    e.append(f'{cid}: first_parent_index wajib bilangan bulat positif ({rule_type})')
    return e

def check_scored_unit(r, unit, m, checks, kind, label):
    """Satu varian lab atau satu rubrik proyek yang memuat pemeriksaan berjenis kode/SQL/HTML/Git."""
    if not checks: r.err(f'{label}: tanpa pemeriksaan bernilai (INT02-F04)'); return
    bad = [_cid(c) for c in checks if c.get('kind') not in KIND_OF[kind]]
    if bad: r.err(f'{label}: pemeriksaan tanpa kind yang sah untuk {kind}: {bad[:3]}'); return
    ids = [_cid(c) for c in checks]
    if len(set(ids)) != len(ids): r.err(f'{label}: ID pemeriksaan ganda')
    defs = [e for c in checks for e in scored_check_errors(c)]
    for e in defs: r.err(e)
    if defs: return
    if kind == 'python': check_python_variant(r, unit, m, checks, label, any(c.get('kind') == 'python_call' for c in checks))
    elif kind == 'sql': check_sql_variant(r, unit, m, checks, label)
    elif kind == 'html': check_html_variant(r, unit, checks, label)
    elif kind == 'git': check_git_variant(r, unit, checks, label)

def check_lab(r, root, m, comp):
    d = f'mod-w{m}'; meta = REG['modules'][m]; lab = comp.get('lab') or {}
    amax = lab.get('activity_max_points') or []; kinds = []
    for a in range(1, 4):
        act = f'act-{a:02d}'; doc = _load(root, f'{d}/lab/{act}/checks.yaml')
        if doc is None: continue
        if '__yaml_error__' in doc: r.err(f'lab {act}: YAML tidak sah'); continue
        aid = f'mod-w{m}.lab.{act}'
        if doc.get('activity_id') != aid: r.err(f'lab {act}: activity_id {doc.get("activity_id")}')
        kind = doc.get('lab_kind'); kinds.append(kind)
        if kind not in meta['lab_kinds']: r.err(f'lab {act}: lab_kind {kind!r} bukan {meta["lab_kinds"]} (registri W{m})'); continue
        if len(amax) == 3 and doc.get('max_points') != amax[a - 1]: r.err(f'lab {act}: max_points {doc.get("max_points")} ≠ module {amax[a - 1]}')
        vs = doc.get('variants') or []
        if [v.get('variant_id') for v in vs] != [f'{aid}.vA', f'{aid}.vB']: r.err(f'lab {act}: varian harus tepat [vA, vB] (VR-B)'); continue
        shapes = []
        for v in vs:
            checks = v.get('checks') or []
            if not checks: r.miss(f'{v["variant_id"]}: belum ada pemeriksaan'); continue
            for c in checks:
                if not str(c.get('check_id', '')).startswith(v['variant_id'] + '.c'): r.err(f'{_cid(c)}: ID tidak cocok dengan varian')
                p = c.get('points')
                if not isinstance(p, int) or isinstance(p, bool) or p < 1: r.err(f'{_cid(c)}: points harus bilangan bulat ≥ 1 (LW-B)')
            if len({_cid(c) for c in checks}) != len(checks): r.err(f'{v["variant_id"]}: check_id ganda')
            if sum(c.get('points') or 0 for c in checks) != doc.get('max_points'): r.err(f'{v["variant_id"]}: Σ poin ≠ max_points {doc.get("max_points")}')
            shapes.append(([c.get('points') for c in checks], [c.get('visibility') for c in checks], [c.get('kind') for c in checks]))
            check_scored_unit(r, v, m, checks, kind, v['variant_id'])
        if len(shapes) == 2 and shapes[0] != shapes[1]: r.err(f'lab {act}: struktur poin/visibilitas/jenis vA ≠ vB (VA-1)')
    if m == '16' and kinds and len(kinds) == 3 and 'python' not in kinds: r.err('W16: minimal satu aktivitas lab kode Python (D-36)')
    if amax and sum(amax) != lab.get('max_points'): r.err(f'Σ activity_max_points {sum(amax)} ≠ lab max_points {lab.get("max_points")}')

# ---------------- proyek ----------------
CAP_CR2 = {'parse_line': 4, 'validasi': 4, 'total_per_modul': 4, 'buat_laporan': 3}   # D-33 B.2 CR-2

def _rubric_checks(r, K, c, want_points, need_items=False):
    """Kriteria MR-A: wajib punya butir bernilai, poin bulat ≥ 1, ID unik, Σ = anggaran (MR-8)."""
    xs = (c.get('items') if need_items else c.get('checks')) or []
    if not xs: r.err(f'rubrik {K}: kriteria tanpa butir bernilai (INT02-F04)'); return []
    ids = [x.get('id') for x in xs]
    if not all(ids) or len(set(ids)) != len(ids): r.err(f'rubrik {K}: ID butir hilang/ganda')
    for x in xs:
        p = x.get('points')
        if not isinstance(p, int) or isinstance(p, bool) or p < 1: r.err(f'rubrik {x.get("id")}: points harus bilangan bulat ≥ 1')
        if need_items:
            if not isinstance(x.get('options'), dict) or x.get('key') not in (x.get('options') or {}): r.err(f'rubrik {x.get("id")}: kunci K4 bukan opsi')
        elif not x.get('kind') and not str(x.get('rule', '')).strip(): r.err(f'rubrik {x.get("id")}: tanpa rule/kind (pemeriksaan tidak terdefinisi)')
    s = sum(x.get('points') if isinstance(x.get('points'), int) else 0 for x in xs)
    if s != want_points: r.err(f'rubrik {K}: Σ butir {s} ≠ {want_points} (MR-8/A.2a)')
    return xs

def check_project(r, root, m, comp):
    rb = _load(root, f'mod-w{m}/project/rubric.yaml')
    if rb is None: return
    if '__yaml_error__' in rb: r.err('rubrik: YAML tidak sah'); return
    if rb.get('max_points') != 100: r.err(f'rubrik max_points {rb.get("max_points")} ≠ 100')
    crit = rb.get('criteria') or {}
    if m == '16':
        want = TOPIC['capstone']['rubric_points']
        got = {k: (crit.get(k) or {}).get('points') for k in want}
        if got != want: r.err(f'capstone CR-1–CR-6 {got} ≠ D-33 {want}')
        extra = sorted(set(crit) - set(want))
        if extra: r.err(f'capstone: kriteria di luar CR-1–CR-6 {extra}')
        mc = rb.get('mandatory_criteria') or {}
        if sorted(mc) != TOPIC['capstone']['mandatory_criteria'] or not all(str(v).strip() for v in mc.values()): r.err(f'capstone MC-1–MC-4 tidak lengkap/kosong: {sorted(mc)}')
        if rb.get('functions') != TOPIC['capstone']['functions']: r.err(f'capstone functions {rb.get("functions")} ≠ CD-1 {TOPIC["capstone"]["functions"]}')
        if (rb.get('sql') or {}).get('schema_sql') and ' '.join(rb['sql']['schema_sql'].split()) != ' '.join(TOPIC['sql']['capstone_schema'].split()):
            r.err('capstone schema_sql ≠ B.1a (KA-04.3)')
        units = {'python': rb.get('python'), 'sql': rb.get('sql'), 'git': rb.get('git')}
        per = {k: 0 for k in want}; split = {}; cr2 = {}
        for uname, unit in [(k, u) for k, u in units.items() if u] + [(k, crit.get(k) or {}) for k in want]:
            for x in (unit.get('checks') or []) + (unit.get('items') or []):
                p = x.get('points'); p = p if isinstance(p, int) and not isinstance(p, bool) else 0
                if p < 1: r.err(f'{_cid(x)}: points harus bilangan bulat ≥ 1')
                cr = x.get('criterion')
                if cr not in per: r.err(f'{_cid(x)}: criterion {cr!r} wajib salah satu CR-1–CR-6'); continue
                per[cr] += p; split[(cr, uname)] = split.get((cr, uname), 0) + p
                if cr == 'CR-1' and (uname != 'python' or x.get('function') != 'buat_laporan'): r.err(f'{_cid(x)}: CR-1 hanya test buat_laporan (D-33 B.2)')
                if cr == 'CR-2':
                    if uname != 'python' or x.get('kind') != 'python_call': r.err(f'{_cid(x)}: CR-2 hanya test fungsi (D-33 B.2)')
                    else: cr2[x.get('function')] = cr2.get(x.get('function'), 0) + p
        if per != want: r.err(f'capstone: Σ poin pemeriksaan per kriteria {per} ≠ {want} (CR-1–CR-6; kriteria tanpa butir bernilai = 0)')
        if cr2 != CAP_CR2: r.err(f'capstone CR-2 per fungsi {cr2} ≠ D-33 {CAP_CR2}')
        if split.get(('CR-3', 'python'), 0) != 10 or split.get(('CR-3', 'sql'), 0) != 10: r.err('capstone CR-3 harus Python 10 + SQL 10 (D-33 B.2)')
        if split.get(('CR-5', 'git'), 0) != 10: r.err('capstone CR-5 harus 10 poin dari keadaan Git (D-33 B.2)')
        # komposisi rinci D-33 B.2 (INT02-F04): jumlah dan poin per butir
        pts = lambda cr, u: [x.get('points') for x in (((units.get(u) or {}).get('checks') or []) if u in units else ((crit.get(cr) or {}).get('checks') or []) + ((crit.get(cr) or {}).get('items') or [])) if x.get('criterion') == cr]
        comp_want = [('CR-1', 'python', [5] * 7, 'CR-1 = 7 test × 5 poin'), ('CR-3', 'python', [2] * 5, 'CR-3 Python = 5 kasus × 2 poin'),
                     ('CR-3', 'sql', [3, 4, 3], 'CR-3 SQL = query 1/2/3 = 3/4/3 poin'), ('CR-4', 'crit', [2] * 5, 'CR-4 = 5 field README × 2 poin'),
                     ('CR-5', 'git', [2, 2, 3, 3], 'CR-5 = 3 + 3 + 2 + 2 poin')]
        for cr, u, w, why in comp_want:
            got = pts(cr, u)
            if (sorted(got) if cr == 'CR-5' else got) != w: r.err(f'capstone {why} (D-33 B.2); didapat {got}')
        for kind, unit in units.items():
            if not unit: r.miss(f'capstone: bagian {kind} rubrik belum ada'); continue
            check_scored_unit(r, unit, m, unit.get('checks') or [], kind, f'capstone {kind}')
            if kind == 'python' and unit.get('reference_solution'):
                defined = re.findall(r'^def\s+(\w+)\s*\(', unit['reference_solution'], re.M)
                if sorted(defined) != sorted(TOPIC['capstone']['functions']): r.err(f'capstone: fungsi acuan {defined} ≠ CD-1')
        return
    for K, b in MR_A.items():
        c = crit.get(K)
        if not isinstance(c, dict): r.err(f'rubrik {K}: kriteria tidak ada (MR-A)'); continue
        if c.get('points') != b: r.err(f'rubrik {K} {c.get("points")} ≠ MR-A {b}')
        _rubric_checks(r, K, c, b, need_items=(K == 'K4'))
    want_kind = REG['modules'][m]['lab_kinds'][0]
    kind = rb.get('project_kind')
    if kind is None:
        r.miss(f'rubrik: project_kind belum ditetapkan (W{m} = {want_kind})'); return
    if kind != want_kind:
        r.err(f'project_kind {kind!r} tidak sesuai modul W{m} ({want_kind}; brief D-33 A.3)'); return
    coded = [c for K in ('K1', 'K2', 'K3') for c in ((crit.get(K) or {}).get('checks') or []) if c.get('kind')]
    if not [c for c in ((crit.get('K1') or {}).get('checks') or []) if c.get('kind')]:
        r.err(f'rubrik K1: tanpa pemeriksaan berjenis {KIND_OF[kind]} (kebenaran nilai harus diuji objektif)')
    if coded: check_scored_unit(r, rb, m, coded, kind, f'proyek W{m}')

# ---------------- pelajaran, review, glosarium, jembatan ----------------
FM = re.compile(r'\A---\n(.*?)\n---\n', re.S)
def _gn(s):
    return ' '.join(re.sub(r'\s*\([^)]*\)', '', str(s)).lower().split())

GLOSS = {_gn(k): _gn(v) for k, v in TOPIC['glossary'].items()}
GLOSS_EN = {v: k for k, v in GLOSS.items()}

def check_lessons(r, root, m):
    bridges = set()
    for i in range(1, 5):
        p = root / f'mod-w{m}/lessons/les-{i:02d}.md'
        if not p.exists(): continue
        t = p.read_text(encoding='utf-8'); mm = FM.match(t)
        if not mm: r.err(f'les-{i:02d}: front matter YAML tidak ada (TPL-04)'); continue
        fm = yaml.safe_load(mm.group(1)) or {}
        for k in ('lesson_id', 'content_version', 'duration_minutes', 'competencies', 'accessibility'):
            if k not in fm: r.err(f'les-{i:02d}: front matter {k} tidak ada (TPL-04/TPL-16)')
        if fm.get('lesson_id') != f'mod-w{m}.les-{i:02d}': r.err(f'les-{i:02d}: lesson_id {fm.get("lesson_id")}')
        bridges |= set(fm.get('bridges') or [])
        if '<' in re.sub(r'```.*?```|`[^`]*`', '', t, flags=re.S) and re.search(r'<[a-zA-Z/!][^>]*>', re.sub(r'```.*?```|`[^`]*`', '', t, flags=re.S)):
            r.err(f'les-{i:02d}: HTML mentah di luar blok kode (CF-A)')
        if '## Glosarium' not in t: r.err(f'les-{i:02d}: bagian Glosarium tidak ada (TPL-04)')
        else:
            for l in t.split('## Glosarium', 1)[1].splitlines():
                g = re.match(r'\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|', l)
                if not g or g.group(1) in ('Istilah', '---') or set(g.group(1)) <= set('-: '): continue
                idn, en = _gn(g.group(1)), _gn(g.group(2))
                if en in GLOSS_EN and GLOSS_EN[en] != idn: r.err(f'les-{i:02d} glosarium: "{g.group(1)}" untuk "{g.group(2)}" ≠ kanonik "{GLOSS_EN[en]}" (KA-09)')
                if idn in GLOSS and GLOSS[idn] != en: r.err(f'les-{i:02d} glosarium: "{g.group(1)}" → "{g.group(2)}" ≠ kanonik "{GLOSS[idn]}" (KA-09)')
        for blk in re.findall(r'```python\n(.*?)```', t, re.S):
            if 'KA-PRATINJAU' in blk or 'SENGAJA-SALAH' in blk: continue
            for e in W.python_topic_errors(blk, m):
                if 'sintaks tidak sah' not in e: r.err(f'les-{i:02d} blok python: {e}')
    for ka, mods in TOPIC['bridges'].items():
        if m in mods and all((root / f'mod-w{m}/lessons/les-{i:02d}.md').exists() for i in range(1, 5)) and ka not in bridges:
            r.err(f'jembatan {ka} wajib di W{m} tetapi tidak ada pelajaran dengan bridges: [{ka}]')

def check_review(r, root, m):
    p = root / f'mod-w{m}/review.md'
    if not p.exists(): return
    t = p.read_text(encoding='utf-8')
    miss = [f'QC-{i:02d}' for i in range(1, 14) if f'QC-{i:02d}' not in t]
    if miss: r.err(f'review.md tanpa {miss} (TPL-19)')

# ---------------- QC-13: cakupan (data di matriks milik agen, I54:K-5) ----------------
def coverage_data(matrix_key, docroot=ROOT):
    f = docroot / REG['matrices'][matrix_key]['file']
    if not f.exists(): return None, f'{f.name} tidak ada'
    t = f.read_text(encoding='utf-8')
    mm = re.search(r'<!-- DATA-CAKUPAN:MULAI -->\s*```yaml\n(.*?)```\s*<!-- DATA-CAKUPAN:SELESAI -->', t, re.S)
    if not mm: return None, 'blok DATA-CAKUPAN tidak ada'
    try:
        return yaml.safe_load(mm.group(1)) or {}, None
    except yaml.YAMLError as ex:
        return None, f'blok DATA-CAKUPAN YAML tidak sah: {ex}'

def _covers(c):
    return {'*'} if c == '*' else set(c or '')

SEM = ('kuat', 'lemah')
NEED = {'concept': {'A', 'B'}, 'theory': {'A', 'B'}, 'lab': {'A', 'B'}, 'project': {'*'}}

def coverage_verdict(row):
    """QC-13 a/b, FAIL CLOSED (INT02-F03): hanya bukti dengan `semantic`/`concept_semantic` = 'kuat' yang EKSPLISIT
    dihitung kuat. Bukti tanpa anotasi semantik tidak dihitung sama sekali (bukan dianggap kuat).
    'kuat'/'lemah' adalah ANOTASI PENULIS, bukan review semantik independen."""
    ev = []
    if row.get('concept_variants'):
        ev.append(('concept', _covers(row['concept_variants']), row.get('concept_semantic')))
    for a in row.get('alternatives') or []:
        if isinstance(a, dict) and a.get('component') in NEED:
            ev.append((a['component'], _covers(a.get('variants')), a.get('semantic')))
    def proof(items):
        comp = {}
        for c, s, _ in items: comp.setdefault(c, []).append(s)
        if any(s >= NEED[c] for c, ls in comp.items() for s in ls): return '(a)'
        if any(set().union(*ls) >= NEED[c] for c, ls in comp.items()): return '(b)'
        return None
    p = proof([x for x in ev if x[2] == 'kuat'])
    if p: return 'PASS', p
    if proof([x for x in ev if x[2] in SEM]): return 'OPEN', 'hanya bukti semantik lemah (anotasi penulis)'
    return 'GAP', 'tidak ada bukti (a) atau (b) beranotasi semantik eksplisit'

def _range(loc, pat):
    """Kembalikan (prefiks, daftar nomor) atau pesan kesalahan untuk lokasi `X.cNN` / `X.cNN–cMM`."""
    mm = re.fullmatch(pat + r'\.c(\d\d)(?:–c(\d\d))?', loc)
    if not mm: return None, 'bentuk lokasi tidak sah'
    a, b = int(mm.group(2)), int(mm.group(3) or mm.group(2))
    if b < a: return None, f'rentang terbalik c{a:02d}–c{b:02d}'
    if mm.group(3) and b == a: return None, 'rentang satu titik ditulis sebagai rentang'
    return mm.group(1), list(range(a, b + 1))

def _scored(c):
    """Pemeriksaan bernilai: poin bulat ≥ 1 dan memiliki kunci/aturan penilaian."""
    p = c.get('points')
    if not isinstance(p, int) or isinstance(p, bool) or p < 1: return False
    keys = ('expected', 'accepted_answers', 'accepted_sequences', 'expected_stdout', 'expected_return', 'expected_rows', 'rules', 'rule', 'key')
    return any(c.get(k) not in (None, [], '', {}) for k in keys) or ('expected_return' in c)

def _resolve(root, m, a):
    if not isinstance(a, dict): return 'lokasi bukan pemetaan'
    comp, loc, var = a.get('component'), str(a.get('location', '')), a.get('variants')
    if comp == 'theory':
        n = REG['theory'][REG['modules'][m]['theory']]['slot_count']
        if not re.fullmatch(r's\d\d', loc) or not 1 <= int(loc[1:]) <= n: return f'teori {loc}: slot tidak dikenal (s01–s{n:02d})'
        it = _load(root, f'mod-w{m}/theory/items/{loc}.yaml')
        if not it or not isinstance(it.get('variants'), list) or len(it['variants']) != 2: return f'teori {loc} tidak ada/varian tidak lengkap'
        if var not in ('AB', 'A', 'B'): return f'teori {loc}: varian {var!r} tidak sah'
        mp = it.get('max_points')
        if not isinstance(mp, int) or isinstance(mp, bool) or mp < 1: return f'teori {loc}: tanpa poin'
        el = a.get('elements')
        if it.get('format') == 'TF-2':
            el = el or {}
            if set(el) != set(var): return f'teori {loc}: elemen TF-2 harus dianotasi tepat untuk varian {var}'
            for x in var:
                v = it['variants']['AB'.index(x)]; ids = el.get(x) or []
                if not ids or any(i not in [o.get('id') for o in v.get('options') or []] for i in ids): return f'teori {loc} v{x}: elemen TF-2 tidak ada'
        elif el:
            return f'teori {loc}: {it.get("format")} hanya kunci/jawaban yang dihitung; anotasi elemen ditolak'
        return None
    if comp == 'lab':
        act, ns = _range(loc, r'(act-0[1-3])')
        if act is None: return f'lab {loc}: {ns}'
        if var not in ('AB', 'A', 'B'): return f'lab {loc}: varian {var!r} tidak sah'
        d = _load(root, f'mod-w{m}/lab/{act}/checks.yaml')
        if not d: return f'lab {loc}: berkas tidak ada'
        for x in var:
            v = [v for v in d.get('variants') or [] if str(v.get('variant_id', '')).endswith('.v' + x)]
            have = {str(c.get('check_id', '')).split('.')[-1]: c for c in (v[0].get('checks') if v else []) or []}
            for n in ns:
                c = have.get(f'c{n:02d}')
                if not c or not _scored(c): return f'lab {loc} v{x} c{n:02d}: pemeriksaan tidak ada/tanpa poin/tanpa kunci'
        return None
    if comp == 'project':
        if var != '*': return f'proyek {loc}: varian harus "*" (MPV-A)'
        rb = _load(root, f'mod-w{m}/project/rubric.yaml') or {}
        pts = {}
        for K, c in (rb.get('criteria') or {}).items():
            for x in ((c or {}).get('checks') or []) + ((c or {}).get('items') or []):
                pts[str(x.get('id') or x.get('check_id') or '').split('project.')[-1]] = x
        for unit in ('python', 'sql', 'git'):
            for x in ((rb.get(unit) or {}).get('checks') or []): pts[str(x.get('check_id', '')).split('project.')[-1]] = x
        if re.fullmatch(r'[A-Z][\w-]*\.q\d+', loc):
            ids = [loc]
        else:
            pre, ns = _range(loc, r'([A-Z][\w-]*|py|sql|git)')
            if pre is None: return f'proyek {loc}: {ns}'
            ids = [f'{pre}.c{n:02d}' for n in ns]
        for i in ids:
            x = pts.get(i)
            if x is None: return f'proyek {i}: kriteria tidak ada'
            p = x.get('points')
            if not isinstance(p, int) or isinstance(p, bool) or p < 1: return f'proyek {i}: tanpa poin'
        return None
    return f'komponen {comp!r} tidak dikenal'

def _concept_elements_errors(it, row):
    """Bukti concept_variants (INT02-F03): CE-S2/S3/S4 wajib elemen bernilai per varian; CE-S1/CE-S5 otomatis
    (kunci / baris salah + koreksi), anotasi elemen ditolak (sama dengan aturan W1–W8 build_matrix.concept_elements)."""
    cv = row.get('concept_variants') or ''; fmt = it.get('format'); el = row.get('concept_elements')
    if not cv:
        return ['concept_elements tanpa concept_variants'] if el else []
    err = []
    if row.get('concept_semantic') not in SEM: err.append('concept_semantic wajib eksplisit kuat/lemah bila concept_variants diisi (fail closed)')
    vs = it.get('variants') or []
    if len(vs) != 2: return err + ['butir concept tidak memiliki dua varian']
    if fmt in ('CE-S1', 'CE-S5'):
        if el: err.append(f'{fmt}: anotasi elemen ditolak (kunci/baris salah ditentukan otomatis)')
        for x in cv:
            v = vs['AB'.index(x)]
            if fmt == 'CE-S1' and not v.get('key'): err.append(f'v{x}: CE-S1 tanpa kunci')
            if fmt == 'CE-S5' and not (v.get('error_line') and v.get('correction_key')): err.append(f'v{x}: CE-S5 tanpa baris salah/koreksi')
        return err
    el = el or {}
    if set(el) != set(cv): err.append(f'concept_elements harus tepat untuk varian {cv} (ada {sorted(el)})')
    for x in cv:
        v = vs['AB'.index(x)]
        pool = {'CE-S2': [o.get('id') for o in v.get('options') or []], 'CE-S3': [i.get('id') for i in v.get('items') or []],
                'CE-S4': [l.get('id') for l in v.get('left') or [] if l.get('id') in (v.get('key_mapping') or {})]}.get(fmt, [])
        ids = el.get(x) or []
        if not ids or any(i not in pool for i in ids): err.append(f'v{x}: elemen {ids} tidak ada/tidak dinilai di {fmt}')
    return err

def _self_certified(obj):
    v = obj.get('independent_review') if isinstance(obj, dict) else None
    return v is not None and v != 'NOT_RUN'

def check_coverage(r, root, m, data):
    """Kembalikan ringkasan {PASS, OPEN, GAP, eq_PASS, eq_OPEN} atau None bila data belum ada."""
    md = (data or {}).get(f'W{m}')
    if not md or not md.get('concepts'):
        r.miss('data cakupan QC-13 belum ada di matriks (I54:K-5)'); return None
    out = {'PASS': 0, 'OPEN': 0, 'GAP': 0, 'eq_PASS': 0, 'eq_OPEN': 0}
    rows = [x for x in md.get('concepts') or [] if isinstance(x, dict)]
    slots = [f's{i:02d}' for i in range(1, 7)]
    items = {sid: (_load(root, f'mod-w{m}/concept/items/{sid}.yaml') or {}) for sid in slots}
    for sid in slots:
        got = [x.get('concept') for x in rows if x.get('slot') == sid]
        if got != (items[sid].get('required_concepts') or []): r.err(f'cakupan {sid}: konsep data {got} ≠ required_concepts berkas (D-39 no. 10)')
    seen = set()
    for row in rows:
        tag = f'{row.get("slot")} "{row.get("concept")}"'
        if row.get('slot') not in slots: r.err(f'cakupan {tag}: slot tidak dikenal (s01–s06)'); continue
        if (row.get('slot'), row.get('concept')) in seen: r.err(f'cakupan {tag}: baris ganda')
        seen.add((row.get('slot'), row.get('concept')))
        if row.get('class') not in ('inti', 'pendukung'): r.err(f'cakupan {tag}: kelas harus inti/pendukung')
        if row.get('concept_variants') not in ('AB', 'A', 'B', ''): r.err(f'cakupan {tag}: concept_variants tidak sah'); continue
        for e in _concept_elements_errors(items[row['slot']], row): r.err(f'cakupan {tag}: {e}')
        if _self_certified(row): r.err(f'cakupan {tag}: independent_review tidak boleh diisi penulis (anotasi penulis ≠ review semantik independen)')
        for a in row.get('alternatives') or []:
            e = _resolve(root, m, a)
            if e: r.err(f'cakupan {tag}: {e}')
            if not isinstance(a, dict) or a.get('semantic') not in SEM:
                r.err(f'cakupan {tag}: semantic wajib eksplisit kuat/lemah pada {a!r} (fail closed; tidak dianggap kuat)')
        v, _ = coverage_verdict(row); out[v] += 1
        if v == 'GAP': r.err(f'cakupan GAP: {tag} (QC-13)')
        if v == 'OPEN': r.miss(f'cakupan OPEN (semantik lemah): {tag}')
    eqs = [e for e in md.get('equivalence') or [] if isinstance(e, dict)]
    cnt = {}
    for e in eqs:
        cnt[e.get('slot')] = cnt.get(e.get('slot'), 0) + 1
        if e.get('slot') not in slots: r.err(f'register kesetaraan: slot tidak dikenal {e.get("slot")!r}')
        if _self_certified(e): r.err(f'register kesetaraan {e.get("slot")}: independent_review tidak boleh diisi penulis')
    for s, k in cnt.items():
        if k > 1: r.err(f'register kesetaraan {s}: entri ganda ({k})')
    eq = {e.get('slot'): e for e in eqs}
    for sid in slots:
        e = eq.get(sid)
        if not e: r.miss(f'register kesetaraan {sid} belum ada (QC-04/VA-1)'); continue
        for k in ('competency_core', 'vA', 'vB', 'comparison'):
            if not str(e.get(k, '')).strip(): r.err(f'register kesetaraan {sid}: {k} kosong')
        if e.get('status') == 'PASS': out['eq_PASS'] += 1
        elif e.get('status') == 'OPEN': out['eq_OPEN'] += 1; r.miss(f'register kesetaraan {sid}: OPEN')
        else: r.err(f'register kesetaraan {sid}: status {e.get("status")!r} bukan PASS/OPEN')
    return out

# ---------------- posisi kunci dan dependensi produksi ----------------
def key_balance(r, root, m):
    from collections import Counter
    c = Counter()
    for f in sorted((root / f'mod-w{m}').rglob('*.yaml')):
        try: d = yaml.safe_load(open(f, encoding='utf-8'))
        except yaml.YAMLError: continue
        for v in (d.get('variants') or []) if isinstance(d, dict) else []:
            if isinstance(v, dict) and isinstance(v.get('key'), str) and v['key'] in 'abcd': c[v['key']] += 1
            if isinstance(v, dict) and isinstance(v.get('correction_key'), str): c[v['correction_key']] += 1
    n = sum(c.values())
    if n >= 16:
        vals = [c.get(k, 0) for k in 'abcd']
        if max(vals) - min(vals) > 3: r.err(f'posisi kunci tidak seimbang {dict(sorted(c.items()))} (selisih > 3; kalibrasi W1–W8 ≤ 3)')
    return dict(sorted(c.items()))

def production_dependency_errors(m, anchors):
    deps = REG['modules'][m].get('production_depends_on') or []
    return [f'CB-4b W16 diproduksi sebelum {d} diterima dan merged (I54:K-1)' for d in deps if d[-2:] not in anchors]

# ---------------- utama ----------------
def check_module(m, root=CUR, docroot=ROOT, anchors=None, decision_log=None, git=None, data_cache=None):
    from check_acceptance import load_anchors, Git
    r = Result(m); root = Path(root); r.root = root
    if not (root / f'mod-w{m}').is_dir():
        r.counts['exists'] = False; return r
    r.counts['exists'] = True
    anchors = load_anchors() if anchors is None else anchors
    decision_log = (ROOT / 'docs/DECISIONS_LOG.md').read_text(encoding='utf-8') if decision_log is None else decision_log
    git = Git() if git is None else git
    for f in required_files(m):
        if not (root / f'mod-w{m}' / f).exists(): r.miss(f'berkas wajib belum ada: {f}')
    for e in production_dependency_errors(m, anchors): r.err(e)
    M = _load(root, f'mod-w{m}/module.yaml')
    comp = check_module_yaml(r, M, m, anchors, decision_log, git) or {}
    check_theory(r, root, m, comp); check_concept(r, root, m, comp); check_lab(r, root, m, comp); check_project(r, root, m, comp)
    check_lessons(r, root, m); check_review(r, root, m)
    r.counts['key_positions'] = key_balance(r, root, m)
    key = REG['modules'][m]['matrix']
    if data_cache is None: data_cache = {}
    if key not in data_cache: data_cache[key] = coverage_data(key, docroot)
    data, why = data_cache[key]
    if data is None: r.err(f'matriks {key}: {why}')
    r.counts['coverage'] = check_coverage(r, root, m, data) if data is not None else None
    return r

def run(root=CUR, docroot=ROOT, quiet=False):
    found, unknown = discover(root); res = {}
    cache = {}
    for m in REG['modules']:
        res[m] = check_module(m, root, docroot, data_cache=cache)
    if not quiet:
        for u in unknown: print(f'  GAGAL folder modul tak dikenal: {u} (registri W9–W16)')
        for m, r in res.items():
            print(f'  W{m} ({REG["modules"][m]["task"]}, {REG["modules"][m]["agent"]}): {r.status}'
                  + (f' — {len(r.errors)} gagal' if r.errors else '') + (f'; {len(r.missing)} belum lengkap' if r.missing else ''))
            for e in r.errors[:25]: print(f'    GAGAL {e}')
            for e in r.missing[:10]: print(f'    BELUM {e}')
    return res, unknown

def summary(res, unknown):
    c = {s: [m for m, r in res.items() if r.status == s] for s in STATUSES}
    return c, (not unknown and not c['FAIL'] and not c['PARTIAL'])

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = Path(argv[argv.index('--root') + 1]) if '--root' in argv else CUR
    print('[W9–W16] pemeriksa modul (kontrak KA-01–KA-10; CPython/SQLite desktop, bukan runtime Android)')
    res, unknown = run(root)
    c, ok = summary(res, unknown)
    print('  ringkasan: ' + ', '.join(f'{s} {len(c[s])}' + (f' {["W" + x for x in c[s]]}' if c[s] and s != 'NOT_PRODUCED' else '') for s in STATUSES))
    print(f'  modul PASS (dokumentasi penulis): {len(c["PASS"])}/8; cakupan QC-13 W9–W16 terbukti: {len(c["PASS"])}/8'
          + ('' if c['PASS'] else ' — BUKAN PASS: belum ada modul yang lolos'))
    if '--require' in argv:
        want = argv[argv.index('--require') + 1].zfill(2)
        st = res[want].status if want in res else 'TIDAK TERDAFTAR'
        print(f'  --require W{want}: {st}')
        return st == 'PASS' and ok
    return ok

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
