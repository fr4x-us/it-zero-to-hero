"""Uji positif/negatif pemeriksa W9–W16 dan konsistensi kontrak (INT-02, Issue #54).

Modul uji dibangkitkan SEMENTARA di direktori temp dengan teks bertanda SINTETIS; tidak ada materi W9–W16 yang ditulis
ke repositori. Setiap mutasi negatif harus menghasilkan status yang tepat (FAIL atau PARTIAL), tidak pernah PASS.

  python3 docs/validation/test_w09_w16.py"""
import contextlib, copy, io, re, shutil, sys, tempfile
from pathlib import Path
from unittest.mock import patch
import yaml
sys.path.insert(0, str(Path(__file__).parent))
from lib import ROOT, CUR, Report
import w916_lib as W
import check_w09_w16 as C
import build_matrix_w09_w16 as BM

REG, TOPIC = W.REG, W.TOPIC
STD = [('TF-1', 'D1')] * 5 + [('TF-1', 'D2')] * 4 + [('TF-1', 'D3'), ('TF-2', 'D1'), ('TF-2', 'D2'), ('TF-2', 'D3'),
       ('TF-3', 'D1'), ('TF-3', 'D1'), ('TF-3', 'D2'), ('TF-3', 'D3'), ('TF-4', 'D2'), ('TF-4', 'D3'), ('TF-5', 'D2')]
CAP = [('TF-1', 'D1')] * 3 + [('TF-1', 'D2')] * 2 + [('TF-2', 'D3'), ('TF-3', 'D1'), ('TF-3', 'D2'), ('TF-4', 'D2'), ('TF-4', 'D3')]

def dump(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(yaml.safe_dump(d, sort_keys=False, allow_unicode=True), encoding='utf-8')

class Keys:
    def __init__(self): self.i = 0
    def next(self):
        k = 'abcd'[self.i % 4]; self.i += 1; return k

def theory_item(m, s, fmt, dif, keys):
    vs = []
    for x in 'AB':
        v = {'item_id': f'item-w{m}-t-{s}-{x.lower()}', 'variant_id': f'mod-w{m}.theory.{s}.v{x}', 'item_version': '1.0',
             'stem': f'SINTETIS soal {s} v{x}', 'explanation': 'SINTETIS'}
        if fmt in ('TF-1', 'TF-4'):
            k = keys.next(); v['options'] = [{'id': o, 'text': f'opsi {o}'} for o in 'abcd']; v['key'] = k
            v['distractor_rationale'] = {o: 'SINTETIS' for o in 'abcd' if o != k}
        elif fmt == 'TF-2':
            v['options'] = [{'id': o, 'text': f'opsi {o}'} for o in 'abcde']; v['key'] = ['a', 'c']; v['distractor_rationale'] = {'b': 'S', 'd': 'S', 'e': 'S'}
        elif fmt == 'TF-3':
            v['accepted_answers'] = ['7']; v['normalization'] = 'SINTETIS'
        else:
            v['items'] = [{'id': i, 'text': f'langkah {i}'} for i in 'ABCD']; v['accepted_sequences'] = [list('ABCD')]; v['display_order'] = list('DCBA')
        vs.append(v)
    return {'slot_id': f'mod-w{m}.theory.{s}', 'competency': f'comp-w{m}-x{(int(s[1:]) - 1) % 6 + 1}-01', 'format': fmt, 'difficulty': dif,
            'max_points': {'D1': 2, 'D2': 3, 'D3': 4}[dif], 'estimated_seconds': C.BASE_S[fmt] + C.EXTRA[dif], 'content_version': '1.0', 'variants': vs}

def py_unit(m, label, base):
    """Satu varian/unit Python I/O sintetis: membaca angka, mencetak hasil perkalian."""
    ref = f'a = float(input())\nprint(a * {base})\n'
    return ref, [
        {'kind': 'python_io', 'test_index': 1, 'visibility': 'visible', 't_ms': 500, 'stdin': ['1.5'], 'expected_stdout': f'{1.5 * base}\n'},
        {'kind': 'python_io', 'test_index': 2, 'visibility': 'hidden', 't_ms': 500, 'stdin': ['2'], 'expected_stdout': f'{2.0 * base}\n',
         'case_description': 'SINTETIS: bilangan bulat sebagai input'}], [{'name': 'faktor salah', 'code': 'a = float(input())\nprint(a * 3)\n'}]

SQL_SCHEMA = ('CREATE TABLE pelanggan (id INTEGER PRIMARY KEY, nama TEXT, kota TEXT);\nCREATE TABLE produk (id INTEGER PRIMARY KEY, nama TEXT, harga INTEGER);\n'
              'CREATE TABLE pesanan (id INTEGER PRIMARY KEY, pelanggan_id INTEGER);\nCREATE TABLE item_pesanan (id INTEGER PRIMARY KEY, pesanan_id INTEGER, produk_id INTEGER, jumlah INTEGER);\n')

def sql_fixture(names):
    return [f"INSERT INTO pelanggan VALUES ({i + 1}, '{n}', {'NULL' if i % 2 else repr('Kobe')})" for i, n in enumerate(names)]

HTML_REF = ('<!DOCTYPE html><html lang="id"><head><title>S</title><style>.kartu { padding: 8px; }</style></head>'
            '<body><h1>SINTETIS</h1><nav><a href="#a">a</a><a href="#b">b</a><a href="#c">c</a></nav><img src="x.png" alt="sintetis"></body></html>')
GIT_REF = ['git init', {'edit': {'file': 'README.txt', 'content': 'satu\n'}}, 'git add README.txt', 'git commit -m "awal"',
           'git branch fitur', 'git switch fitur', {'edit': {'file': 'README.txt', 'content': 'dua\n'}}, 'git add .', 'git commit -m "fitur"',
           'git switch main', 'git merge fitur']
GIT_RULES = [{'type': 'commit_count', 'branch': 'main', 'op': '>=', 'value': 2}, {'type': 'branch_exists', 'branch': 'fitur'},
             {'type': 'merged', 'source': 'fitur', 'into': 'main'}, {'type': 'no_conflict_markers', 'branch': 'main'}]

CAP_REF = '''def parse_line(baris):
    bagian = baris.strip().split(";")
    if len(bagian) == 3:
        return {"tanggal": bagian[0].strip(), "modul": bagian[1].strip(), "menit": bagian[2].strip()}
    return {}

def validasi(record):
    if len(record) == 0:
        return False
    t = record["tanggal"]
    if len(t) != 10 or t[4] != "-" or t[7] != "-":
        return False
    if not (t[0:4].isdigit() and t[5:7].isdigit() and t[8:10].isdigit()):
        return False
    k = record["modul"]
    if len(k) != 3 or k[0] != "W" or not k[1:3].isdigit():
        return False
    if int(k[1:3]) < 1 or int(k[1:3]) > 16:
        return False
    return record["menit"].isdigit() and int(record["menit"]) > 0

def total_per_modul(records):
    total = {}
    for r in records:
        if validasi(r):
            if r["modul"] in total:
                total[r["modul"]] += int(r["menit"])
            else:
                total[r["modul"]] = int(r["menit"])
    return total

def buat_laporan(records):
    hasil = []
    t = total_per_modul(records)
    for k in t.keys():
        hasil.append(f"{k}: {t[k]} menit")
    return hasil
'''

def make_module(root, m):
    meta = REG['modules'][m]; d = root / f'mod-w{m}'; ha = REG['ha_a_minutes'][meta['hours']]; T = REG['theory'][meta['theory']]
    keys = Keys(); kind = meta['lab_kinds'][0]
    mins = [40, 35, 40, 35] if ha['material_and_practice'] == 150 else [12, 11, 11, 11]
    comp = [{'id': f'mod-w{m}.theory', 'weight_percent': 30, 'max_points': T['max_points']},
            {'id': f'mod-w{m}.lab', 'weight_percent': 40, 'max_points': 100, 'activity_max_points': [30, 40, 30]},
            {'id': f'mod-w{m}.project', 'weight_percent': 20, 'max_points': 100},
            {'id': f'mod-w{m}.concept', 'weight_percent': 10, 'max_points': 12, 'slot_max_points': {f's{i:02d}': 2 for i in range(1, 7)}}]
    dump(d / 'module.yaml', {'module_id': f'mod-w{m}', 'phase': meta['phase'], 'week': int(m), 'title': f'SINTETIS {meta["title"]}',
         'status': {'documentation': 'PRODUCED', 'reviewed': 'CLAUDE_SELF_REVIEW', 'owner_accepted': 'NO', 'runtime_verified': 'NOT_VERIFIED', 'learner_tested': 'NO'},
         'prerequisites': [meta['prerequisite']], 'nominal_minutes': 480,
         'learning_objectives': [{'id': f'LO{i}', 'competency': f'comp-w{m}-x{i}-01', 'text': 'SINTETIS'} for i in range(1, 7)],
         'lessons': [{'id': f'mod-w{m}.les-{i:02d}', 'file': f'lessons/les-{i:02d}.md', 'minutes': mins[i - 1]} for i in range(1, 5)],
         'components': comp, 'schedule': {'allocation_minutes': dict(ha), 'total_minutes': 480}})
    comp_slots = STD if T['slot_count'] == 20 else CAP
    S = sum(C.BASE_S[f] + C.EXTRA[x] for f, x in comp_slots); import math
    std = max(10, math.ceil(math.ceil(S * 11 / 10) / 60) + 2)
    slots = []
    for i, (f, x) in enumerate(comp_slots, 1):
        s = f's{i:02d}'; it = theory_item(m, s, f, x, keys); dump(d / f'theory/items/{s}.yaml', it)
        slots.append({'slot': s, 'competency': it['competency'], 'format': f, 'difficulty': x, 'points': it['max_points'], 'estimated_seconds': it['estimated_seconds']})
    dump(d / 'theory/blueprint.yaml', {'module_id': f'mod-w{m}', 'slot_count': T['slot_count'], 'difficulty_counts': T['difficulty_counts'], 'max_points': T['max_points'],
         'duration': {'S_seconds': S, 'standard_minutes': std, 'accessibility_TA_B_minutes': math.ceil(std * 3 / 2)}, 'slots': slots})
    for i in range(1, 7):
        s = f's{i:02d}'; vs = []
        for x in 'AB':
            k = keys.next()
            vs.append({'item_id': f'item-w{m}-c-{s}-{x.lower()}', 'variant_id': f'mod-w{m}.concept.{s}.v{x}', 'item_version': '1.0', 'stem': 'SINTETIS',
                       'options': [{'id': o, 'text': f'alasan {o}'} for o in 'abcd'], 'key': k, 'feedback': 'SINTETIS'})
        dump(d / f'concept/items/{s}.yaml', {'slot_id': f'mod-w{m}.concept.{s}', 'competency': f'comp-w{m}-x{i}-01', 'required_concepts': [f'konsep sintetis {s}'],
             'format': 'CE-S1', 'max_points': 2, 'variants': vs})
    kinds = ['python', 'python', 'python'] if m == '16' else [kind] * 3
    for a, (mx, k) in enumerate(zip((30, 40, 30), kinds), 1):
        aid = f'mod-w{m}.lab.act-{a:02d}'; vs = []
        for x, base in zip('AB', (100, 10)):
            v = {'variant_id': f'{aid}.v{x}'}
            if k == 'python':
                ref, checks, negs = py_unit(m, aid, base); v.update(reference_solution=ref, negative_examples=negs)
            elif k == 'sql':
                names = ['Aiko', 'Budi', 'Citra', 'Dewi'] if x == 'A' else ['Eko', 'Fajar', 'Gita', 'Hana']
                v.update(schema_sql=SQL_SCHEMA, fixtures={'visible': sql_fixture(names), 'hidden': sql_fixture(names[::-1] + ['Indra'])})
                q = 'SELECT nama FROM pelanggan WHERE kota IS NULL ORDER BY nama ASC'
                run = lambda fx: [list(r) for r in __import__('sqlite3').connect(':memory:').executescript(SQL_SCHEMA + ';'.join(fx) + ';').execute(q).fetchall()]
                checks = [{'kind': 'sql_query', 'reference_query': q, 'order_required': True, 'column_names': None,
                           'expected_rows': {'visible': run(v['fixtures']['visible']), 'hidden': run(v['fixtures']['hidden'])},
                           'negative_examples': ['SELECT nama FROM pelanggan ORDER BY nama ASC']},
                          {'kind': 'sql_query', 'reference_query': 'SELECT COUNT(*) FROM pelanggan', 'order_required': False,
                           'expected_rows': {'visible': [[4]], 'hidden': [[5]]}, 'negative_examples': ['SELECT COUNT(kota) FROM pelanggan']}]
            elif k == 'html':
                v.update(reference_solution=HTML_REF, negative_examples=[{'name': 'tanpa alt', 'code': HTML_REF.replace(' alt="sintetis"', '')}])
                checks = [{'kind': 'html_rules', 'rules': [{'type': 'doctype'}, {'type': 'html_lang'}, {'type': 'element_count', 'tag': 'h1', 'op': '==', 'value': 1}]},
                          {'kind': 'html_rules', 'rules': [{'type': 'attribute_nonempty', 'tag': 'img', 'attribute': 'alt'}, {'type': 'descendant_count', 'parent': 'nav', 'tag': 'a', 'op': '>=', 'value': 3},
                                                           {'type': 'css_declaration', 'selector': '.kartu', 'property': 'padding'}]}]
            else:
                v.update(reference_steps=GIT_REF, negative_steps=[GIT_REF[:4]])
                checks = [{'kind': 'git_state', 'rule': GIT_RULES[0]}, {'kind': 'git_state', 'rule': GIT_RULES[2]}]
            for j, c in enumerate(checks, 1):
                c['check_id'] = f'{aid}.v{x}.c{j:02d}'; c['points'] = mx // 2
            v['checks'] = checks; vs.append(v)
        dump(d / f'lab/act-{a:02d}/checks.yaml', {'activity_id': aid, 'lab_kind': k, 'max_points': mx, 'variants': vs})
        (d / f'lab/act-{a:02d}/spec.md').write_text('# SINTETIS\n', encoding='utf-8')
    if m == '16':
        rb = {'component': f'mod-w{m}.project', 'max_points': 100, 'functions': TOPIC['capstone']['functions'],
              'mandatory_criteria': {f'MC-{i}': 'SINTETIS' for i in range(1, 5)},
              'criteria': {k: {'points': p} for k, p in TOPIC['capstone']['rubric_points'].items()}}
        rb['criteria']['CR-4']['checks'] = [{'id': f'mod-w16.project.CR-4.c{j:02d}', 'rule': 'SINTETIS field README', 'points': 2, 'criterion': 'CR-4'} for j in range(1, 6)]
        rb['criteria']['CR-6']['items'] = [{'id': 'mod-w16.project.CR-6.q1', 'points': 10, 'criterion': 'CR-6'}]
        call = lambda j, f, a, e, p, cr, vis='visible': {'check_id': f'mod-w16.project.py.c{j:02d}', 'kind': 'python_call', 'test_index': j, 'visibility': vis,
                                                         't_ms': 150, 'function': f, 'args': a, 'expected_return': e, 'points': p, 'criterion': cr,
                                                         **({'case_description': 'SINTETIS: kasus data campuran'} if vis == 'hidden' else {})}
        recs = [{'tanggal': '2026-01-05', 'modul': 'W09', 'menit': '30'}, {'tanggal': '2026-01-06', 'modul': 'W10', 'menit': '20'},
                {'tanggal': '2026-01-07', 'modul': 'W09', 'menit': '15'}, {'tanggal': '2026-13-07', 'modul': 'W99', 'menit': 'x'}]
        bad = [{'tanggal': '2026-01-08', 'modul': 'W11', 'menit': 'x'}, {'tanggal': '2026/01/09', 'modul': 'W11', 'menit': '5'}]
        cr1 = [([recs], ['W09: 45 menit', 'W10: 20 menit']), ([recs[:1]], ['W09: 30 menit']), ([recs[1:2]], ['W10: 20 menit']), ([[]], []),
               ([recs[3:]], []), ([recs[:2]], ['W09: 30 menit', 'W10: 20 menit']), ([recs[1:3]], ['W10: 20 menit', 'W09: 15 menit'])]
        pchecks = [call(i + 1, 'buat_laporan', a, e, 5, 'CR-1', 'hidden') for i, (a, e) in enumerate(cr1)]
        pchecks += [call(8, 'parse_line', ['2026-01-05;W09;30'], recs[0], 4, 'CR-2'), call(9, 'validasi', [recs[0]], True, 4, 'CR-2'),
                    call(10, 'total_per_modul', [recs[:2]], {'W09': 30, 'W10': 20}, 4, 'CR-2'), call(11, 'buat_laporan', [recs[:1]], ['W09: 30 menit'], 3, 'CR-2'),
                    call(12, 'validasi', [{}], False, 2, 'CR-3'), call(13, 'parse_line', ['a;b'], {}, 2, 'CR-3'), call(14, 'validasi', [bad[0]], False, 2, 'CR-3'),
                    call(15, 'validasi', [bad[1]], False, 2, 'CR-3'), call(16, 'total_per_modul', [[]], {}, 2, 'CR-3')]
        sch = TOPIC['sql']['capstone_schema']
        fx = {'visible': ["INSERT INTO modul VALUES ('W09', 'Python')", "INSERT INTO modul VALUES ('W10', 'Tipe')", "INSERT INTO sesi VALUES (1, '2026-01-05', 'W09', 30)"],
              'hidden': ["INSERT INTO modul VALUES ('W11', 'Kondisi')", "INSERT INTO modul VALUES ('W12', 'Loop')", "INSERT INTO sesi VALUES (1, '2026-01-05', 'W12', 25)"]}
        q2 = 'SELECT modul.kode, modul.nama FROM modul LEFT JOIN sesi ON sesi.kode_modul = modul.kode WHERE sesi.id IS NULL ORDER BY modul.kode ASC'
        rb['python'] = {'reference_solution': CAP_REF, 'negative_examples': [{'name': 'tanpa validasi', 'code': CAP_REF.replace('        if validasi(r):\n', '        if True:\n')}], 'checks': pchecks}
        q1 = 'SELECT kode_modul, SUM(menit) AS total_menit FROM sesi GROUP BY kode_modul ORDER BY kode_modul ASC'
        q3 = 'SELECT tanggal, SUM(menit) AS total_menit FROM sesi GROUP BY tanggal ORDER BY total_menit DESC, tanggal ASC LIMIT 3'
        sq = lambda j, q, vis, hid, neg, p: {'check_id': f'mod-w16.project.sql.c{j:02d}', 'kind': 'sql_query', 'reference_query': q, 'order_required': True,
                                             'expected_rows': {'visible': vis, 'hidden': hid}, 'negative_examples': [neg], 'points': p, 'criterion': 'CR-3'}
        rb['sql'] = {'schema_sql': sch, 'fixtures': fx, 'checks': [
            sq(1, q1, [['W09', 30]], [['W12', 25]], 'SELECT kode_modul, COUNT(*) FROM sesi GROUP BY kode_modul ORDER BY kode_modul', 3),
            sq(2, q2, [['W10', 'Tipe']], [['W11', 'Kondisi']], 'SELECT kode, nama FROM modul ORDER BY kode', 4),
            sq(3, q3, [['2026-01-05', 30]], [['2026-01-05', 25]], 'SELECT tanggal, 0 AS total_menit FROM sesi ORDER BY tanggal ASC LIMIT 3', 3)]}
        gr = [(GIT_RULES[0], 3), (GIT_RULES[2], 3), (GIT_RULES[3], 2), ({'type': 'file_equals', 'branch': 'main', 'file': 'README.txt', 'content': 'dua\n'}, 2)]
        rb['git'] = {'reference_steps': GIT_REF, 'negative_steps': [GIT_REF[:4]],
                     'checks': [{'check_id': f'mod-w16.project.git.c{j:02d}', 'kind': 'git_state', 'rule': ru, 'points': pt, 'criterion': 'CR-5'} for j, (ru, pt) in enumerate(gr, 1)]}
        dump(d / 'project/rubric.yaml', rb)
    else:
        if kind == 'python':
            ref, ch, negs = py_unit(m, 'proyek', 100); extra = {'reference_solution': ref, 'negative_examples': negs}
            k1 = [dict(c, id=f'mod-w{m}.project.K1.c{j:02d}', points=30) for j, c in enumerate(ch, 1)]
        elif kind == 'html':
            extra = {'reference_solution': HTML_REF, 'negative_examples': [{'name': 'tanpa h1', 'code': HTML_REF.replace('<h1>SINTETIS</h1>', '')}]}
            k1 = [{'id': f'mod-w{m}.project.K1.c01', 'kind': 'html_rules', 'rules': [{'type': 'element_count', 'tag': 'h1', 'op': '==', 'value': 1}], 'points': 60}]
        elif kind == 'git':
            extra = {'reference_steps': GIT_REF, 'negative_steps': [GIT_REF[:4]]}
            k1 = [{'id': f'mod-w{m}.project.K1.c01', 'kind': 'git_state', 'rule': GIT_RULES[2], 'points': 60}]
        else:
            lab = yaml.safe_load(open(d / 'lab/act-01/checks.yaml', encoding='utf-8'))['variants'][0]
            extra = {'schema_sql': lab['schema_sql'], 'fixtures': lab['fixtures']}
            k1 = [dict(lab['checks'][0], id=f'mod-w{m}.project.K1.c01', points=60)]; k1[0].pop('check_id')
        rb = {'component': f'mod-w{m}.project', 'max_points': 100, 'project_kind': kind, **extra,
              'criteria': {'K1': {'points': 60, 'checks': k1},
                           'K2': {'points': 20, 'checks': [{'id': f'mod-w{m}.project.K2.c01', 'rule': 'SINTETIS', 'points': 20}]},
                           'K3': {'points': 10, 'checks': [{'id': f'mod-w{m}.project.K3.c01', 'rule': 'SINTETIS', 'points': 10}]},
                           'K4': {'points': 10, 'items': [{'id': f'mod-w{m}.project.K4.q{i}', 'options': {o: 'x' for o in 'abcd'}, 'key': keys.next(), 'points': 2} for i in range(1, 6)]}}}
        dump(d / 'project/rubric.yaml', rb)
    (d / 'project/spec.md').write_text('# SINTETIS\n', encoding='utf-8')
    (d / 'remedial/remedial.md').parent.mkdir(parents=True, exist_ok=True); (d / 'remedial/remedial.md').write_text('# SINTETIS\n', encoding='utf-8')
    (d / 'review.md').write_text('# SINTETIS\n' + ' '.join(f'QC-{i:02d}' for i in range(1, 14)) + '\n', encoding='utf-8')
    br = [k for k, ms in TOPIC['bridges'].items() if m in ms]
    for i in range(1, 5):
        fm = {'lesson_id': f'mod-w{m}.les-{i:02d}', 'content_version': '1.0', 'duration_minutes': mins[i - 1], 'competencies': [f'comp-w{m}-x{i}-01'],
              'accessibility': {'diagrams': []}, **({'bridges': br} if i == 1 and br else {})}
        (d / f'lessons/les-{i:02d}.md').parent.mkdir(parents=True, exist_ok=True)
        (d / f'lessons/les-{i:02d}.md').write_text('---\n' + yaml.safe_dump(fm, allow_unicode=True) + '---\n\n# SINTETIS\n\n```python\nx = 1\nprint(x)\n```\n\n## Glosarium\n\n| Istilah | Bahasa Inggris | Arti |\n|---|---|---|\n| variabel | variable | SINTETIS |\n', encoding='utf-8')

def coverage_rows(m):
    return {'concepts': [{'slot': f's{i:02d}', 'concept': f'konsep sintetis s{i:02d}', 'class': 'inti', 'concept_variants': 'AB', 'concept_semantic': 'kuat', 'alternatives': []} for i in range(1, 7)],
            'equivalence': [{'slot': f's{i:02d}', 'competency_core': 'SINTETIS', 'vA': 'S', 'vB': 'S', 'comparison': 'S', 'status': 'PASS'} for i in range(1, 7)]}

def make_docroot(tmp, filled):
    """Bangun matriks sintetis dengan ringkasan awal yang sengaja belum dihasilkan."""
    for meta in REG['matrices'].values():
        data = {
            f'W{m}': filled.get(m, {'concepts': [], 'equivalence': []})
            for m in meta['modules']
        }
        p = tmp / meta['file']
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(
            f'# Matriks SINTETIS\n\nPemilik eksklusif: **{meta["owner"]}**\n\n'
            '<!-- DATA-CAKUPAN:MULAI -->\n```yaml\n'
            + yaml.safe_dump(data, sort_keys=False, allow_unicode=True)
            + '```\n<!-- DATA-CAKUPAN:SELESAI -->\n\n'
            + f'{BM.BEGIN}\nSINTETIS: ringkasan belum dihasilkan\n{BM.END}\n',
            encoding='utf-8',
        )
    return tmp

def status(root, docroot, m, anchors=None):
    return C.check_module(m, root, docroot, anchors=anchors or {}, decision_log='', git=None)

def check_production_layouts(rep, tmp):
    """Uji tahap awal kedua aliran tanpa memakai modul atau matriks produksi."""
    for modules in ((), ('09',), ('13',), ('09', '13')):
        label = '+'.join(f'W{m}' for m in modules) or 'kosong'
        root = tmp / label / 'curriculum'
        root.mkdir(parents=True)
        for m in modules:
            make_module(root, m)
        docroot = make_docroot(root.parent, {m: coverage_rows(m) for m in modules})
        found, unknown = C.discover(root)
        rep.check(found == list(modules) and not unknown,
                  f'fixture {label}: discovery {found}, folder asing {unknown}')
        results, unknown = C.run(root, docroot, quiet=True)
        actual = {m: result.status for m, result in results.items()}
        expected = {m: 'PASS' if m in modules else 'NOT_PRODUCED' for m in REG['modules']}
        rep.check(actual == expected, f'fixture {label}: status {actual}')
        counts, ok = C.summary(results, unknown)
        rep.check(ok and counts['PASS'] == list(modules),
                  f'fixture {label}: gate global menerima tahap ini; PASS hanya untuk modul yang ada')

        for key, meta in REG['matrices'].items():
            with contextlib.redirect_stdout(io.StringIO()):
                written = BM.main(['--write', '--matrix', key, '--agent', meta['owner']], root, docroot)
            rep.check(written is True, f'fixture {label}: matriks {key} dapat dihasilkan oleh pemilik')
        with contextlib.redirect_stdout(io.StringIO()):
            fresh = BM.main([], root, docroot)
        rep.check(fresh is True, f'fixture {label}: kedua matriks cocok setelah dihasilkan')

        if not modules:
            # Modul tidak ada, sehingga CLI berhenti sebelum membaca matriks mana pun.
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                require_w09 = C.main(['--root', str(root), '--require', '09'])
            rep.check(require_w09 is False and '--require W09: NOT_PRODUCED' in output.getvalue(),
                      'fixture kosong: --require W09 menolak modul NOT_PRODUCED')

def mutate(root, m, rel, fn):
    p = root / f'mod-w{m}' / rel
    if rel.endswith('.yaml'):
        d = yaml.safe_load(open(p, encoding='utf-8')); fn(d); dump(p, d)
    else:
        p.write_text(fn(p.read_text(encoding='utf-8')), encoding='utf-8')

def main():
    rep = Report('uji W9–W16')
    from check_acceptance import Git
    G = Git()
    # ---- 1. konsistensi kontrak (STRUKTUR) ----
    doc = (ROOT / 'docs/CURRICULUM_INTERMODULE_CONTRACT.md').read_text(encoding='utf-8')
    for k in TOPIC['ka_ids']: rep.check(f'| {k} |' in doc and f'## ' in doc, f'kontrak: baris matriks {k}')
    rep.check(TOPIC['ka_ids'] == [f'KA-{i:02d}' for i in range(1, 11)], 'kontrak: tepat KA-01–KA-10')
    for idn, en in TOPIC['glossary'].items(): rep.check(f'| {idn} | {en} |' in doc, f'kontrak: glosarium {idn} = {en} di dokumen')
    rows = re.findall(r'^\| ([^|]+?) \| ([^|]+?) \|$', doc.split('## 10. KA-09')[1].split('## 11.')[0], re.M)
    rep.check({a: b for a, b in rows if a not in ('Indonesia', '---')} == TOPIC['glossary'], 'kontrak: tabel glosarium dokumen = YAML (tanpa tambahan)')
    for w in ('09', '10', '11', '12'):
        for b in TOPIC['python']['weeks'][w]['builtins'] + TOPIC['python']['weeks'][w]['methods']:
            rep.check(f'`{b}`' in doc.split('## 2. KA-01')[1].split('## 3.')[0], f'kontrak: W{w} {b} tertulis di tabel KA-01')
    for b in ('round', 'sum', 'max', 'min', 'sorted', 'get', 'items', 'join', 'lower'): rep.check(f'`{b}`' in doc, f'kontrak: larangan {b} tertulis')
    rep.check('**R-A**' in doc and 'paling banyak 3 angka di belakang titik' in doc and TOPIC['python']['float_max_decimals'] == 3, 'kontrak: R-A float ≤ 3 desimal (dokumen = YAML)')
    rep.check('D-32/D-33 tidak berubah' in doc, 'kontrak: R-A mempertahankan D-32/D-33')
    for k, ha in REG['ha_a_minutes'].items(): rep.check(sum(ha.values()) == 480, f'registri: HA-A {k} = 480 menit')
    rep.check(REG['ha_a_minutes']['phase-3'] == {'material_and_practice': 150, 'theory_exam_and_review': 45, 'laboratory': 150, 'mini_project': 90,
              'concept_explanation': 30, 'scheduled_review_and_remedial_preparation': 15}, 'registri: HA-A W9–W15 = 2,5/0,75/2,5/1,5/0,5/0,25 jam (D-32)')
    rep.check(REG['ha_a_minutes']['capstone']['mini_project'] == 300 and REG['ha_a_minutes']['capstone']['laboratory'] == 60, 'registri: HA-A W16 P 5 jam, L 1 jam (D-32)')
    titles = {'09': 'Dasar Python', '10': 'Variabel dan Tipe Data', '11': 'Kondisi', '12': 'Loop, Fungsi, dan Debugging', '13': 'Database dan SQL', '14': 'HTML dan CSS', '15': 'Git dan GitHub', '16': 'Capstone'}
    rep.check({m: x['title'] for m, x in REG['modules'].items()} == titles, 'registri: urutan dan judul terkunci W9–W16 (BL:15–24)')
    rep.check(all(REG['modules'][m]['agent'] == 'Claude' for m in ('09', '10', '11', '12')) and all(REG['modules'][m]['agent'] == 'Codex' for m in ('13', '14', '15', '16')), 'registri: CB-3 Claude, CB-4 Codex')
    rep.check(REG['modules']['16']['production_depends_on'] == ['mod-w09', 'mod-w10', 'mod-w11', 'mod-w12', 'mod-w13', 'mod-w15'], 'registri: CB-4b bergantung W9–W12, W13, W15 (I54:K-1)')
    for t in ('W9–W12', 'W13', 'W15'): rep.check(t in doc.split('## 12.')[1].split('## 13.')[0], f'kontrak §12: dependensi CB-4b memuat {t}')
    # isolasi lingkup: prefiks tanpa irisan, tidak menyentuh W1–W8 atau berkas bersama
    sc = [(t, p) for t, ps in REG['scopes'].items() for p in ps]
    rep.check(all(not (a != b and (pa.startswith(pb) or pb.startswith(pa))) for a, pa in sc for b, pb in sc), 'isolasi: lingkup subtugas CB tanpa irisan prefiks (MA-G06)')
    rep.check(all(not p.startswith(f'curriculum/mod-w0{i}/') for _, p in sc for i in range(1, 9)), 'isolasi: lingkup CB tidak menyentuh W1–W8')
    shared = ['docs/validation/', 'docs/HANDOFF_STATE.md', 'docs/DECISIONS_LOG.md', 'docs/CURRICULUM_INTERMODULE_CONTRACT.md', 'docs/BLUEPRINT_LOCKED.md']
    rep.check(all(not p.startswith(s) and not s.startswith(p) for _, p in sc for s in shared), 'isolasi: lingkup CB tidak memuat berkas bersama')
    rep.check(set(REG['shared_by_batch']['docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md']) == {'CB-3.1', 'CB-3.2', 'CB-3.3', 'CB-3.4'}
              and set(REG['shared_by_batch']['docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md']) == {'CB-4.1', 'CB-4.2', 'CB-4.3', 'CB-4.4'}, 'isolasi: matriks dipegang satu batch/agen (I54:K-5)')
    # ---- 2. unit pemeriksa ----
    rep.check(W.normalize_stdout('a  \r\nb\t\n\n') == 'a\nb' and W.normalize_stdout(' a') == ' a', 'KA-02.3: normalisasi stdout (akhir baris/akhir keluaran saja)', 'HITUNG')
    rep.check(not W.float_token_errors('150.0\n2.5\n0.125') and W.float_token_errors('98.60000000000001') and W.float_token_errors('1e3'), 'KA-02.6 R-A: float sederhana diterima; artefak/eksponen ditolak', 'HITUNG')
    rep.check(W.run_python_io('print(0.1 + 0.2)\n', [])[1].strip() == '0.30000000000000004' and W.float_token_errors('0.30000000000000004'), 'R-A: artefak float nyata CPython terdeteksi', 'HITUNG')
    rep.check(not W.python_topic_errors('a = float(input())\nprint(a / 4)\n', '09'), 'KA-01: W9 sah (float, /)')
    for code, w, why in [('if 1 < 2:\n    print(1)\n', '10', 'if sebelum W11'), ('x = f"{1}"\n', '09', 'f-string sebelum W10'), ('print(round(2.5))\n', '12', 'round dilarang'),
                         ('try:\n    x = 1\nexcept ValueError:\n    x = 2\n', '16', 'try/except'), ('import os\n', '12', 'import'), ('x = [i for i in range(3)]\n', '12', 'comprehension'),
                         ('def f():\n    def g():\n        return 1\n    return g()\n', '12', 'fungsi bersarang'), ('print(1, end="")\n', '12', 'argumen kata kunci'),
                         ('x = None\n', '12', 'None'), ('d = {}\nprint(d.get(1))\n', '12', '.get'), ('for i in range(3):\n    break\n', '12', 'break'), ('x = 1 if True else 2\n', '12', 'IfExp')]:
        rep.check(bool(W.python_topic_errors(code, w)), f'KA-01 negatif: {why} ditolak')
    rep.check(not W.python_topic_errors(CAP_REF, '16'), 'KA-10: solusi capstone acuan hanya memakai W9–W12')
    rep.check(bool(W.input_prompt_errors('x = input("Nama: ")\n')) and not W.input_prompt_errors('x = input()\n'), 'KA-02.2: input() dengan prompt ditolak')
    rep.check(W.run_python_call(CAP_REF, 'parse_line', ['2026-01-05;W09;30'])[1] == W.enc_expected({'tanggal': '2026-01-05', 'modul': 'W09', 'menit': '30'}), 'KA-03/KA-10.1: parse_line', 'HITUNG')
    rep.check(W.run_python_call(CAP_REF, 'parse_line', ['a;b'])[1] == W.enc_expected({}), 'KA-10.1: kolom kurang → {}', 'HITUNG')
    rep.check(W.run_python_call('def f():\n    return 1\n', 'f', [])[1] != W.enc_expected(True), 'KA-03.2: True ≠ 1 (tipe dibandingkan)', 'HITUNG')
    rep.check(W.run_python_call('def f():\n    return {"b": 1, "a": 2}\n', 'f', [])[1] != W.enc_expected({'a': 2, 'b': 1}), 'KA-03.2: urutan kunci dict dibandingkan', 'HITUNG')
    rep.check(W.run_python_io('while True:\n    x = 1\n', [], 2)[0] == 'FAIL_TIMEOUT', 'CU-6: loop tak berujung → FAIL_TIMEOUT', 'HITUNG')
    rep.check(W.run_python_io('print(1/0)\n', [])[0] == 'FAIL_ERROR', 'CU-6: error runtime → FAIL_ERROR', 'HITUNG')
    rep.check(bool(W.version_phrase_errors("NameError: name 'x' is not defined. Did you mean: 'y'?")), 'KA-08.2: frasa spesifik versi terdeteksi')
    rep.check(bool(W.sql_forbidden('SELECT * FROM a RIGHT JOIN b')) and bool(W.sql_forbidden('SELECT * FROM (SELECT 1)')) and not W.sql_forbidden('SELECT a FROM t WHERE b IS NULL'), 'KA-04.1: fitur SQL terlarang terdeteksi')
    tie = {'schema_sql': 'CREATE TABLE t (id INTEGER PRIMARY KEY, n TEXT, s INTEGER);', 'fixtures': {'visible': ["INSERT INTO t VALUES (1,'a',5)", "INSERT INTO t VALUES (2,'b',5)", "INSERT INTO t VALUES (3,'c',1)"]}}
    ck = {'kind': 'sql_query', 'reference_query': 'SELECT n FROM t ORDER BY s DESC', 'order_required': True, 'expected_rows': {'visible': [['a'], ['b'], ['c']]}}
    rep.check(any('tie-break' in e for e in W.sql_check_errors(tie, ck, 'visible')), 'KA-04.5/SQ-5: tie tanpa tie-break terdeteksi (SQLite desktop)', 'HITUNG')
    ck2 = dict(ck, reference_query='SELECT n FROM t ORDER BY s DESC, n ASC')
    rep.check(not W.sql_check_errors(tie, ck2, 'visible'), 'KA-04.5: urutan penuh dengan tie-break diterima', 'HITUNG')
    ck3 = {'kind': 'sql_query', 'reference_query': 'SELECT AVG(s) FROM t', 'order_required': False, 'expected_rows': {'visible': [[11 / 3]]}}
    rep.check(any('SQ-6' in e for e in W.sql_check_errors(tie, ck3, 'visible')), 'SQ-6: hasil real tanpa ROUND ditolak', 'HITUNG')
    ck4 = {'kind': 'sql_query', 'reference_query': 'SELECT ROUND(AVG(s), 2) FROM t', 'order_required': False, 'round_decimals': 2, 'expected_rows': {'visible': [[3.67]]}}
    rep.check(not W.sql_check_errors(tie, ck4, 'visible'), 'SQ-6: ROUND(…, 2) dibandingkan sebagai teks 2 desimal', 'HITUNG')
    st = {'kind': 'sql_state', 'reference_query': "UPDATE t SET s = 0 WHERE n = 'c';", 'check_table': 't', 'order_required': False,
          'expected_rows': {'visible': [[1, 'a', 5], [2, 'b', 5], [3, 'c', 0]]}}
    rep.check(not W.sql_check_errors(tie, st, 'visible') and not W.sql_result(tie, st, "UPDATE t SET s = 0;", 'visible'), 'SQ-8: DML dinilai dari keadaan tabel', 'HITUNG')
    bad_html = HTML_REF.replace('<!DOCTYPE html>', '').replace(' lang="id"', '')
    rep.check(not W.html_rule_ok(bad_html, {'type': 'doctype'}) and not W.html_rule_ok(bad_html, {'type': 'html_lang'}), 'HV-A: tanpa doctype/lang terdeteksi')
    rep.check(W.html_rule_ok(HTML_REF, {'type': 'css_declaration', 'selector': '.kartu', 'property': 'padding', 'value': '8px'}) and
              not W.html_rule_ok(HTML_REF, {'type': 'css_declaration', 'selector': '.kartu', 'property': 'margin'}), 'HT-3: deklarasi CSS per selector')
    g = W.git_play(GIT_REF)
    rep.check(all(W.git_rule_ok(g, r) for r in GIT_RULES) and W.git_rule_ok(g, {'type': 'branch_own_commits', 'branch': 'fitur', 'op': '>=', 'value': 1}), 'GS-A: fast-forward + aturan keadaan', 'HITUNG')
    conf = ['git init', {'edit': {'file': 'README.txt', 'content': 'a\n'}}, 'git add .', 'git commit -m "1"', 'git branch fitur', 'git switch fitur',
            {'edit': {'file': 'README.txt', 'content': 'b\n'}}, 'git add .', 'git commit -m "2"', 'git switch main', {'edit': {'file': 'README.txt', 'content': 'c\n'}},
            'git add .', 'git commit -m "3"', 'git merge fitur']
    gc = W.git_play(conf)
    rep.check(gc.merging is not None and gc.tree['README.txt'].startswith('<<<<<<< HEAD'), 'GS-A: konflik tiga arah menghasilkan penanda', 'HITUNG')
    try: W.git_play(conf + ['git commit -m "x"']); ok_ = False
    except W.GitError: ok_ = True
    rep.check(ok_, 'GS-A: commit sebelum konflik di-add ditolak')
    try: W.git_play(conf + ['git add .', 'git commit -m "x"']); ok2 = False
    except W.GitError: ok2 = True
    rep.check(ok2, 'GS-A: commit dengan penanda konflik ditolak')
    gr = W.git_play(conf + [{'edit': {'file': 'README.txt', 'content': 'bc\n'}}, 'git add .', 'git commit -m "selesai"'])
    rep.check(len(gr.commits[gr.tip('main')]['parents']) == 2 and W.git_rule_ok(gr, {'type': 'no_conflict_markers', 'branch': 'main'}), 'GS-A: penyelesaian konflik → commit merge berinduk dua', 'HITUNG')
    historical = {'type': 'historical_file_equals', 'branch': 'main', 'first_parent_index': 1,
                  'file': 'README.txt', 'content': 'a\r\n'}
    rep.check(W.git_rule_ok(gr, historical), 'GS-A sejarah: commit pertama pada graf bercabang dan normalisasi CRLF')
    for bad in [dict(historical, content='bc\n'), dict(historical, file='KATALOG.txt'),
                dict(historical, first_parent_index=4), dict(historical, first_parent_index=True)]:
        rep.check(not W.git_rule_ok(gr, bad), f'GS-A sejarah menolak bukti salah: {bad}')
    origin = {'type': 'branch_origin', 'branch': 'fitur', 'source': 'main', 'first_parent_index': 1}
    other_origin = W.git_play(conf[:4] + ['git branch sela', 'git switch sela', 'git branch fitur'])
    late_origin = W.git_play(conf[:4] + [{'edit': {'file': 'README.txt', 'content': 'baru'}},
                                        'git add .', 'git commit -m "kedua"', 'git branch fitur'])
    rep.check(W.git_rule_ok(gr, origin), 'GS-A asal: fitur dari main pada commit pertama')
    rep.check(not W.git_rule_ok(other_origin, origin), 'GS-A asal: basis sama dari nama branch lain ditolak')
    rep.check(not W.git_rule_ok(late_origin, origin), 'GS-A asal: main pada commit kedua ditolak ketika indeks pertama diminta')
    rep.check(W.git_rule_ok(late_origin, {k: v for k, v in origin.items() if k != 'first_parent_index'}),
              'GS-A asal: pemeriksaan tanpa indeks menerima pembuatan fitur dari commit kedua main')
    resolution = {'type': 'conflict_resolved', 'branch': 'main', 'source': 'fitur', 'file': 'README.txt'}
    rep.check(W.git_rule_ok(gr, resolution), 'GS-A resolusi: graf dua induk, basis konflik, dan isi bebas penanda')
    rep.check(not W.git_rule_ok(gc, resolution) and not W.git_rule_ok(g, resolution),
              'GS-A resolusi: konflik tertunda dan fast-forward ditolak')
    clean_merge = list(conf)
    main_edit = conf.index({'edit': {'file': 'README.txt', 'content': 'c\n'}})
    clean_merge[main_edit] = {'edit': {'file': 'MAIN.txt', 'content': 'c\n'}}
    clean_merge = W.git_play(clean_merge)
    rep.check(len(clean_merge.commits[clean_merge.tip('main')]['parents']) == 2
              and not W.git_rule_ok(clean_merge, resolution), 'GS-A resolusi: merge bersih dua induk tidak membuktikan konflik berkas')
    rep.check(not W.git_rule_ok(gr, dict(resolution, file='CATATAN.txt')),
              'GS-A resolusi: konflik pada berkas lain tidak memenuhi aturan')
    for rule in (dict(historical, first_parent_index=0), dict(origin, source=''), dict(resolution, file=None)):
        rep.check(bool(C.scored_check_errors({'kind': 'git_state', 'points': 1, 'rule': rule})),
                  f'GS-A skema menolak aturan tidak lengkap: {rule}')
    try: W.git_play(['git init', 'git push origin main']); ok3 = False
    except W.GitError: ok3 = True
    rep.check(ok3, 'GT-2: perintah di luar subset ditolak')
    # ---- 3. penemuan modul dan status (tanpa PASS palsu) ----
    found, unknown = C.discover(CUR)
    present = {m for m in REG['modules'] if (CUR / f'mod-w{m}').is_dir()}
    rep.check(found == sorted(present), f'checkout aktual: discovery {found} sesuai direktori {sorted(present)}')
    rep.check(not unknown, f'checkout aktual: tidak ada path modul tak dikenal {unknown}')
    real, _ = C.run(CUR, ROOT, quiet=True)
    reported_present = {m for m, result in real.items() if result.status != 'NOT_PRODUCED'}
    rep.check(set(real) == set(REG['modules']) and reported_present == present,
              f'checkout aktual: status NOT_PRODUCED hanya untuk modul absen; modul hadir {sorted(reported_present)}')
    # Jangkar checkout aktif hanya berlaku pada modul aktual, bukan fixture
    # yang sengaja belum diterima. Uji W16 di bawah memasok jangkarnya sendiri.
    with tempfile.TemporaryDirectory() as td, patch('check_acceptance.load_anchors', return_value={}):
        tmp = Path(td)
        check_production_layouts(rep, tmp / 'layouts')
        root = tmp / 'curriculum'; root.mkdir()
        for m in ('09', '10', '11', '13', '14', '15', '16'): make_module(root, m)
        (root / 'mod-w17').mkdir(); (root / 'mod-w9').mkdir()
        found, unknown = C.discover(root)
        rep.check(found == ['09', '10', '11', '13', '14', '15', '16'] and sorted(unknown) == ['mod-w17', 'mod-w9'], f'penemuan modul sintetis {found}; folder tak dikenal {unknown}')
        shutil.rmtree(root / 'mod-w17'); shutil.rmtree(root / 'mod-w9')
        dr_empty = make_docroot(tmp / 'd0', {})
        r = status(root, dr_empty, '09'); rep.check(r.status == 'PARTIAL' and any('cakupan' in x for x in r.missing), f'W9 lengkap tanpa data cakupan → PARTIAL ({r.status}) {r.errors[:3]}')
        filled = {m: coverage_rows(m) for m in ('09', '10', '11', '13', '14', '15', '16')}
        dr = make_docroot(tmp / 'd1', filled)
        for m in ('09', '10', '11', '13', '14', '15'):
            r = status(root, dr, m); rep.check(r.status == 'PASS', f'positif: modul sintetis W{m} ({REG["modules"][m]["lab_kinds"][0]}) → PASS ({r.status}) {r.errors[:3]} {r.missing[:2]}')
        anc_ok = {d[-2:]: {} for d in REG['modules']['16']['production_depends_on']}
        r = status(root, dr, '16', anchors=anc_ok); rep.check(r.status == 'PASS', f'positif: capstone sintetis W16 dengan dependensi diterima → PASS ({r.status}) {r.errors[:3]} {r.missing[:2]}')
        r = status(root, dr, '16', anchors={}); rep.check(r.status == 'FAIL' and any('I54:K-1' in e for e in r.errors), 'negatif: W16 sebelum dependensi diterima → FAIL (I54:K-1)')
        part = {k: v for k, v in anc_ok.items() if k != '15'}
        r = status(root, dr, '16', anchors=part); rep.check(r.status == 'FAIL' and any('mod-w15' in e for e in r.errors) and not any('mod-w13' in e for e in r.errors),
                                                          'F02: W16 dengan jangkar W15 belum ada → FAIL hanya untuk W15 (INT-03 belum lengkap)')
        rep.check('14' not in anc_ok and status(root, dr, '16', anchors=anc_ok).status == 'PASS', 'F02: jangkar W14 bukan prasyarat W16 (MA-P11)')
        rep.check(status(root, dr, '10', anchors={}).status == 'PASS' and status(root, dr, '14', anchors={}).status == 'PASS',
                  'F02: modul berikutnya dalam aliran (W10, W14) tidak butuh jangkar modul sebelumnya (MA-P11)')
        r = status(root, dr, '12'); rep.check(r.status == 'NOT_PRODUCED', 'W12 tanpa folder → NOT_PRODUCED meski modul lain ada')
        # mutasi negatif: (label, modul, berkas, fungsi, status yang diharapkan)
        def drop(k): return lambda d: d.pop(k)
        def lab0(f): return lambda d: f(d['variants'][0])
        muts = [
            ('berkas wajib hilang', '09', None, 'PARTIAL'),
            ('reference_solution hilang', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v.pop('reference_solution'))), 'PARTIAL'),
            ('negative_examples hilang', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v.pop('negative_examples'))), 'PARTIAL'),
            ('documentation belum PRODUCED', '09', ('module.yaml', lambda d: d['status'].update(documentation='IN_PROGRESS')), 'PARTIAL'),
            ('solusi acuan W9 memakai if (KA-01)', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v.update(reference_solution='a = float(input())\nif a > 0:\n    print(a * 100)\n'))), 'FAIL'),
            ('try/except (KA-08)', '11', ('lab/act-01/checks.yaml', lab0(lambda v: v.update(reference_solution='try:\n    a = float(input())\nexcept ValueError:\n    a = 0\nprint(a * 100)\n'))), 'FAIL'),
            ('input() dengan prompt (KA-02.2)', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v.update(reference_solution='a = float(input("x"))\nprint(a * 100)\n'))), 'FAIL'),
            ('float artefak (R-A)', '09', ('lab/act-01/checks.yaml', lab0(lambda v: (v.update(reference_solution='a = float(input())\nprint(a * 0.1 + 0.2)\n'), [c.update(expected_stdout=f'{float(c["stdin"][0]) * 0.1 + 0.2}\n') for c in v['checks']]))), 'FAIL'),
            ('test tersembunyi tanpa case_description (D-36)', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][1].pop('case_description'))), 'FAIL'),
            ('case_description bocor (D-36)', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][1].update(case_description='input 2 menghasilkan 200.0'))), 'FAIL'),
            ('Σ t_ms > 3.000', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][0].update(t_ms=2900))), 'FAIL'),
            ('expected_stdout salah', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][0].update(expected_stdout='151.0\n'))), 'FAIL'),
            ('contoh negatif lulus semua test', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v.update(negative_examples=[{'name': 'sama', 'code': v['reference_solution']}]))), 'FAIL'),
            ('test_index tidak berurutan', '09', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][1].update(test_index=3))), 'FAIL'),
            ('penerimaan tanpa jangkar (TPL-01a)', '09', ('module.yaml', lambda d: d['status'].update(owner_accepted='YES')), 'FAIL'),
            ('runtime diklaim terverifikasi', '09', ('module.yaml', lambda d: d['status'].update(runtime_verified='YES')), 'FAIL'),
            ('HA-A salah', '09', ('module.yaml', lambda d: d['schedule']['allocation_minutes'].update(laboratory=120)), 'FAIL'),
            ('prasyarat tidak linear', '10', ('module.yaml', lambda d: d.update(prerequisites=['mod-w08'])), 'FAIL'),
            ('durasi teori salah (A.4)', '09', ('theory/blueprint.yaml', lambda d: d['duration'].update(standard_minutes=30)), 'FAIL'),
            ('distribusi kesulitan salah', '09', ('theory/blueprint.yaml', lambda d: d.update(difficulty_counts={'D1': 9, 'D2': 7, 'D3': 4})), 'FAIL'),
            ('ID varian salah', '09', ('theory/items/s01.yaml', lambda d: d['variants'][1].update(variant_id='mod-w09.theory.s01.vC')), 'FAIL'),
            ('kunci bukan opsi', '09', ('theory/items/s01.yaml', lambda d: d['variants'][0].update(key='z')), 'FAIL'),
            ('struktur varian berbeda (VA-1)', '09', ('theory/items/s11.yaml', lambda d: d['variants'][1]['options'].pop()), 'FAIL'),
            ('code butir memakai topik W11 di W9', '09', ('theory/items/s19.yaml', lambda d: d['variants'][0].update(code='if 1 < 2:\n    print(1)\n')), 'FAIL'),
            ('concept max_points ≠ module', '09', ('concept/items/s01.yaml', lambda d: d.update(max_points=3)), 'FAIL'),
            ('poin lab vA ≠ vB (VA-1)', '09', ('lab/act-01/checks.yaml', lambda d: (d['variants'][1]['checks'][0].update(points=10), d['variants'][1]['checks'][1].update(points=20))), 'FAIL'),
            ('rubrik MR-A salah', '09', ('project/rubric.yaml', lambda d: d['criteria']['K2'].update(points=25)), 'FAIL'),
            ('glosarium tidak kanonik (KA-09)', '09', ('lessons/les-02.md', lambda t: t.replace('| variabel | variable |', '| peubah | variable |')), 'FAIL'),
            ('jembatan KA-06 hilang', '09', ('lessons/les-01.md', lambda t: t.replace('bridges:\n- KA-06\n', '')), 'FAIL'),
            ('blok python pelajaran memakai topik terlarang', '09', ('lessons/les-03.md', lambda t: t.replace('x = 1\nprint(x)', 'import os')), 'FAIL'),
            ('HTML mentah di pelajaran', '09', ('lessons/les-03.md', lambda t: t + '\n<div>x</div>\n'), 'FAIL'),
            ('review tanpa QC-13', '09', ('review.md', lambda t: t.replace('QC-13', '')), 'FAIL'),
            ('SQL tie-break kurang (SQ-5)', '13', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][0].update(reference_query='SELECT nama FROM pelanggan WHERE kota IS NULL ORDER BY kota ASC'))), 'FAIL'),
            ('SQL RIGHT JOIN (SQ-1)', '13', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][1].update(reference_query='SELECT COUNT(*) FROM pelanggan RIGHT JOIN pesanan ON 1 = 1'))), 'FAIL'),
            ('SQL fixture terlihat = tersembunyi (SQ-3)', '13', ('lab/act-01/checks.yaml', lab0(lambda v: v['fixtures'].update(hidden=v['fixtures']['visible']))), 'FAIL'),
            ('SQL query negatif lolos', '13', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][0].update(negative_examples=[v['checks'][0]['reference_query']]))), 'FAIL'),
            ('HTML acuan gagal aturan', '14', ('lab/act-01/checks.yaml', lab0(lambda v: v.update(reference_solution=HTML_REF.replace('<h1>SINTETIS</h1>', '')))), 'FAIL'),
            ('HTML aturan tak dikenal', '14', ('lab/act-01/checks.yaml', lab0(lambda v: v['checks'][0]['rules'].append({'type': 'render_screenshot'}))), 'FAIL'),
            ('Git perintah di luar GT-2', '15', ('lab/act-01/checks.yaml', lab0(lambda v: v.update(reference_steps=GIT_REF + ['git push origin main']))), 'FAIL'),
            ('Git acuan gagal aturan', '15', ('lab/act-01/checks.yaml', lab0(lambda v: v.update(reference_steps=GIT_REF[:4]))), 'FAIL'),
            ('glosarium kanonik tanpa keterangan kurung diterima (KA-09)', '09', ('lessons/les-02.md', lambda t: t.replace('| variabel | variable |', '| Variabel | Variable |\n| Teks | string |')), 'PASS'),
            ('code sengaja salah: sintaks rusak diizinkan', '09', ('theory/items/s19.yaml', lambda d: d['variants'][0].update(code='x = = 1\n', code_intentionally_invalid=True)), 'PASS'),
            ('code sengaja salah tetap tunduk subset minggu', '09', ('theory/items/s19.yaml', lambda d: d['variants'][0].update(code='for i in range(3):\n    print(i)\n', code_intentionally_invalid=True)), 'FAIL'),
            ('blok pratinjau pelajaran dikecualikan', '09', ('lessons/les-03.md', lambda t: t.replace('x = 1\nprint(x)', '# KA-PRATINJAU\nif x > 1:\n    print(x)')), 'PASS'),
            ('capstone poin CR salah', '16', ('project/rubric.yaml', lambda d: d['criteria']['CR-1'].update(points=30)), 'FAIL'),
            ('capstone fungsi CD-1 tidak lengkap', '16', ('project/rubric.yaml', lambda d: d.update(functions=['parse_line'])), 'FAIL'),
            ('capstone skema SQL ≠ B.1a', '16', ('project/rubric.yaml', lambda d: d['sql'].update(schema_sql=d['sql']['schema_sql'].replace('menit INTEGER', 'menit REAL'))), 'FAIL'),
            ('capstone solusi memakai sorted (KA-10.5)', '16', ('project/rubric.yaml', lambda d: d['python'].update(reference_solution=d['python']['reference_solution'].replace('for k in t.keys():', 'for k in sorted(t.keys()):'))), 'FAIL'),
            ('capstone test tipe salah (False vs 0)', '16', ('project/rubric.yaml', lambda d: d['python']['checks'][11].update(expected_return=0)), 'FAIL'),
        ]
        for label, m, change, want in muts:
            mt = tmp / 'mut'; shutil.rmtree(mt, ignore_errors=True); shutil.copytree(root, mt)
            if change is None: (mt / f'mod-w{m}/remedial/remedial.md').unlink()
            else: mutate(mt, m, change[0], change[1])
            rr = status(mt, dr, m, anchors=anc_ok if m == '16' else {})
            rep.check(rr.status == want, f'negatif: {label} → {want} (didapat {rr.status}; {(rr.errors or rr.missing)[:2]})')
        # INT02-F04: kelengkapan rubrik dan unit penilaian (status + potongan pesan wajib)
        def K(d, k): return d['criteria'][k]
        def lab0v(f): return lambda d: f(d['variants'][0])
        f04 = [
            ('K2 tanpa butir bernilai', '09', ('project/rubric.yaml', lambda d: K(d, 'K2').update(checks=[])), 'FAIL', 'kriteria tanpa butir bernilai'),
            ('K4 tanpa butir bernilai', '09', ('project/rubric.yaml', lambda d: K(d, 'K4').update(items=[])), 'FAIL', 'kriteria tanpa butir bernilai'),
            ('kriteria K3 hilang', '09', ('project/rubric.yaml', lambda d: d['criteria'].pop('K3')), 'FAIL', 'kriteria tidak ada'),
            ('poin nol di K2 (Σ tetap)', '09', ('project/rubric.yaml', lambda d: K(d, 'K2')['checks'].extend([dict(K(d, 'K2')['checks'][0], id='mod-w09.project.K2.c02', points=0)])), 'FAIL', 'points harus bilangan bulat'),
            ('butir K3 tanpa rule/kind', '09', ('project/rubric.yaml', lambda d: K(d, 'K3')['checks'][0].pop('rule')), 'FAIL', 'tanpa rule/kind'),
            ('K4 kunci bukan opsi', '09', ('project/rubric.yaml', lambda d: K(d, 'K4')['items'][0].update(key='z')), 'FAIL', 'kunci K4 bukan opsi'),
            ('project_kind tidak sesuai modul (W9 sql)', '09', ('project/rubric.yaml', lambda d: d.update(project_kind='sql')), 'FAIL', 'tidak sesuai modul'),
            ('project_kind tidak sesuai modul (W13 python)', '13', ('project/rubric.yaml', lambda d: d.update(project_kind='python')), 'FAIL', 'tidak sesuai modul'),
            ('project_kind belum ditetapkan', '09', ('project/rubric.yaml', lambda d: d.pop('project_kind')), 'PARTIAL', 'project_kind belum'),
            ('K1 tanpa pemeriksaan berjenis kode', '09', ('project/rubric.yaml', lambda d: [c.pop('kind') or c.update(rule='SINTETIS') for c in K(d, 'K1')['checks']]), 'FAIL', 'K1: tanpa pemeriksaan berjenis'),
            ('expected_stdout hilang (proyek)', '09', ('project/rubric.yaml', lambda d: K(d, 'K1')['checks'][0].pop('expected_stdout')), 'FAIL', 'expected_stdout hilang'),
            ('expected_stdout hilang (lab)', '09', ('lab/act-02/checks.yaml', lab0v(lambda v: v['checks'][0].pop('expected_stdout'))), 'FAIL', 'expected_stdout hilang'),
            ('stdin bukan daftar', '09', ('lab/act-02/checks.yaml', lab0v(lambda v: v['checks'][0].update(stdin='1.5'))), 'FAIL', 'stdin harus daftar'),
            ('expected_rows hidden hilang (SQL)', '13', ('lab/act-01/checks.yaml', lab0v(lambda v: v['checks'][0]['expected_rows'].pop('hidden'))), 'FAIL', 'expected_rows visible+hidden hilang'),
            ('Git tanpa rule', '15', ('lab/act-01/checks.yaml', lab0v(lambda v: v['checks'][0].pop('rule'))), 'FAIL', 'tanpa rule'),
            ('lab varian tanpa pemeriksaan', '09', ('lab/act-03/checks.yaml', lab0v(lambda v: v.update(checks=[]))), 'PARTIAL', 'belum ada pemeriksaan'),
            ('capstone unit python tanpa test', '16', ('project/rubric.yaml', lambda d: d['python'].update(checks=[])), 'FAIL', 'tanpa pemeriksaan bernilai'),
            ('capstone unit git tanpa test', '16', ('project/rubric.yaml', lambda d: d['git'].update(checks=[])), 'FAIL', 'tanpa pemeriksaan bernilai'),
            ('capstone unit sql hilang', '16', ('project/rubric.yaml', lambda d: d.pop('sql')), 'FAIL', 'CR-3 harus Python 10 + SQL 10'),
            ('capstone expected_return hilang', '16', ('project/rubric.yaml', lambda d: d['python']['checks'][7].pop('expected_return')), 'FAIL', 'expected_return hilang'),
            ('capstone expected_return null', '16', ('project/rubric.yaml', lambda d: d['python']['checks'][7].update(expected_return=None)), 'FAIL', 'expected_return hilang/null'),
            ('capstone test tanpa criterion', '16', ('project/rubric.yaml', lambda d: d['python']['checks'][15].pop('criterion')), 'FAIL', 'criterion'),
            ('capstone CR-6 tanpa butir bernilai', '16', ('project/rubric.yaml', lambda d: d['criteria']['CR-6'].pop('items')), 'FAIL', 'kriteria tanpa butir bernilai = 0'),
            ('capstone CR-2 tanpa test validasi', '16', ('project/rubric.yaml', lambda d: d['python']['checks'][8].update(function='parse_line', args=['2026-01-05;W09;30'], expected_return={'tanggal': '2026-01-05', 'modul': 'W09', 'menit': '30'})), 'FAIL', 'CR-2 per fungsi'),
            ('capstone CR-1 bukan buat_laporan', '16', ('project/rubric.yaml', lambda d: d['python']['checks'][0].update(function='parse_line', args=['a;b;c'], expected_return={'tanggal': 'a', 'modul': 'b', 'menit': 'c'})), 'FAIL', 'CR-1 hanya test buat_laporan'),
            ('capstone poin nol', '16', ('project/rubric.yaml', lambda d: d['criteria']['CR-4']['checks'][0].update(points=0)), 'FAIL', 'points harus bilangan bulat'),
            ('capstone MC kosong', '16', ('project/rubric.yaml', lambda d: d['mandatory_criteria'].update({'MC-2': ''})), 'FAIL', 'MC-1–MC-4'),
            ('capstone SQL 3/4/3 tertukar (Σ tetap)', '16', ('project/rubric.yaml', lambda d: (d['sql']['checks'][0].update(points=4), d['sql']['checks'][1].update(points=3))), 'FAIL', 'query 1/2/3 = 3/4/3'),
            ('capstone CR-5 komposisi 4/2/2/2 (Σ tetap)', '16', ('project/rubric.yaml', lambda d: (d['git']['checks'][0].update(points=4), d['git']['checks'][1].update(points=2))), 'FAIL', 'CR-5 = 3 + 3 + 2 + 2'),
            ('capstone CR-1 6 test (Σ tetap)', '16', ('project/rubric.yaml', lambda d: (d['python']['checks'][0].update(points=10), d['python']['checks'][6].update(criterion='CR-4', points=2), d['criteria']['CR-4']['checks'].pop())), 'FAIL', 'CR-1 = 7 test × 5 poin'),
            ('capstone kriteria tambahan', '16', ('project/rubric.yaml', lambda d: d['criteria'].update({'CR-7': {'points': 0}})), 'FAIL', 'di luar CR-1–CR-6'),
        ]
        for label, m, change, want, frag in f04:
            mt = tmp / 'mut'; shutil.rmtree(mt, ignore_errors=True); shutil.copytree(root, mt)
            mutate(mt, m, change[0], change[1])
            rr = status(mt, dr, m, anchors=anc_ok if m == '16' else {}); msgs = ' | '.join(rr.errors + rr.missing)
            rep.check(rr.status == want and frag in msgs, f'F04: {label} → {want} (didapat {rr.status}; {msgs[:160]})')
        # cakupan QC-13 (INT02-F03: fail closed). (label, mutasi baris W09, status, potongan pesan yang wajib muncul)
        def alt(**k): return dict({'component': 'theory', 'location': 's01', 'variants': 'AB', 'semantic': 'kuat'}, **k)
        def c0(c): return c['concepts'][0]
        cov_cases = [
            ('GAP (hanya varian A)', lambda c: c0(c).update(concept_variants='A'), 'FAIL', 'GAP'),
            ('OPEN (hanya lokasi semantik lemah)', lambda c: c0(c).update(concept_variants='', concept_semantic=None, alternatives=[alt(semantic='lemah')]), 'PARTIAL', 'OPEN'),
            ('bukti (b) berkorelasi beranotasi kuat', lambda c: c0(c).update(concept_variants='', concept_semantic=None, alternatives=[alt(variants='A'), alt(location='s02', variants='B')]), 'PASS', None),
            ('bukti lab AB kuat tanpa concept', lambda c: c0(c).update(concept_variants='', concept_semantic=None, alternatives=[alt(component='lab', location='act-01.c01–c02')]), 'PASS', None),
            ('bukti proyek * kuat', lambda c: c0(c).update(concept_variants='', concept_semantic=None, alternatives=[alt(component='project', location='K1.c01', variants='*')]), 'PASS', None),
            ('semantic alternatif hilang (tidak dianggap kuat)', lambda c: c0(c).update(concept_variants='', concept_semantic=None, alternatives=[{'component': 'theory', 'location': 's01', 'variants': 'AB'}]), 'FAIL', 'semantic wajib eksplisit'),
            ('semantic alternatif tidak sah', lambda c: c0(c).update(concept_variants='', concept_semantic=None, alternatives=[alt(semantic='sedang')]), 'FAIL', 'semantic wajib eksplisit'),
            ('concept_semantic hilang', lambda c: c0(c).pop('concept_semantic'), 'FAIL', 'concept_semantic wajib'),
            ('concept_semantic lemah saja', lambda c: c0(c).update(concept_semantic='lemah'), 'PARTIAL', 'OPEN'),
            ('elemen pada CE-S1 ditolak', lambda c: c0(c).update(concept_elements={'A': ['a'], 'B': ['a']}), 'FAIL', 'anotasi elemen ditolak'),
            ('concept_elements tanpa concept_variants', lambda c: c0(c).update(concept_variants='', concept_semantic=None, concept_elements={'A': ['a']}, alternatives=[alt()]), 'FAIL', 'concept_elements tanpa concept_variants'),
            ('rentang lab terbalik', lambda c: c0(c)['alternatives'].append(alt(component='lab', location='act-01.c02–c01')), 'FAIL', 'rentang terbalik'),
            ('rentang proyek terbalik', lambda c: c0(c)['alternatives'].append(alt(component='project', location='K1.c02–c01', variants='*')), 'FAIL', 'rentang terbalik'),
            ('lokasi lab tidak ada', lambda c: c0(c)['alternatives'].append(alt(component='lab', location='act-01.c09')), 'FAIL', 'tidak ada/tanpa poin'),
            ('lokasi proyek tidak ada', lambda c: c0(c)['alternatives'].append(alt(component='project', location='K1.c09', variants='*')), 'FAIL', 'kriteria tidak ada'),
            ('slot teori tidak dikenal (s21)', lambda c: c0(c)['alternatives'].append(alt(location='s21')), 'FAIL', 'slot tidak dikenal'),
            ('varian lokasi tidak sah', lambda c: c0(c)['alternatives'].append(alt(variants='C')), 'FAIL', 'tidak sah'),
            ('elemen pada TF-1 ditolak', lambda c: c0(c)['alternatives'].append(alt(elements={'A': ['b'], 'B': ['b']})), 'FAIL', 'anotasi elemen ditolak'),
            ('slot concept tidak dikenal (s07)', lambda c: c['concepts'].append(dict(c0(c), slot='s07')), 'FAIL', 'slot tidak dikenal'),
            ('baris konsep ganda', lambda c: c['concepts'].insert(1, dict(c0(c))), 'FAIL', 'baris ganda'),
            ('konsep ≠ required_concepts', lambda c: c0(c).update(concept='lain'), 'FAIL', 'required_concepts'),
            ('penulis mengisi independent_review', lambda c: c0(c).update(independent_review='PASS'), 'FAIL', 'independent_review'),
            ('register kesetaraan hilang', lambda c: c['equivalence'].pop(), 'PARTIAL', 'register kesetaraan'),
            ('register kesetaraan ganda', lambda c: c['equivalence'].append(dict(c['equivalence'][0])), 'FAIL', 'entri ganda'),
            ('register slot tidak dikenal', lambda c: c['equivalence'].append(dict(c['equivalence'][0], slot='s09')), 'FAIL', 'slot tidak dikenal'),
            ('register status bukan PASS/OPEN', lambda c: c['equivalence'][0].update(status='OK'), 'FAIL', 'bukan PASS/OPEN'),
            ('register self-certified independen', lambda c: c['equivalence'][0].update(independent_review='PASS'), 'FAIL', 'independent_review'),
        ]
        for label, fn, want, frag in cov_cases:
            cv = copy.deepcopy(filled); fn(cv['09']); d2 = make_docroot(tmp / 'dx', cv)
            rr = status(root, d2, '09'); msgs = ' | '.join(rr.errors + rr.missing)
            rep.check(rr.status == want and (frag is None or frag in msgs), f'QC-13: {label} → {want} (didapat {rr.status}; {msgs[:160]})')
        rep.check(C.coverage_verdict({'concept_variants': 'AB'})[0] == 'GAP' and C.coverage_verdict({'concept_variants': 'AB', 'concept_semantic': 'kuat'})[0] == 'PASS',
                  'QC-13 unit: concept_variants tanpa concept_semantic tidak dihitung (fail closed)')
        rep.check(C.coverage_verdict({'alternatives': [{'component': 'lab', 'variants': 'AB'}]})[0] == 'GAP', 'QC-13 unit: alternatif tanpa semantic tidak dihitung (fail closed)')
        # matriks: klaim data untuk modul belum diproduksi ditolak; ringkasan basi ditolak
        W1, W2 = 'docs/CURRICULUM_COVERAGE_MATRIX_W09_W12.md', 'docs/CURRICULUM_COVERAGE_MATRIX_W13_W16.md'
        q = lambda: contextlib.redirect_stdout(io.StringIO())
        cv = {'12': coverage_rows('12')}; d3 = make_docroot(tmp / 'd3', cv)
        for key, meta in REG['matrices'].items():
            with q():
                BM.main(['--write', '--matrix', key, '--agent', meta['owner']], root, d3)
        claim_output = io.StringIO()
        with contextlib.redirect_stdout(claim_output):
            ok_claim = BM.main([], root, d3)
        rep.check(ok_claim is False and 'W12 belum diproduksi tetapi data cakupan diisi' in claim_output.getvalue(),
                  'matriks: data cakupan untuk W12 yang belum diproduksi ditolak meski kedua ringkasan mutakhir')
        d4 = make_docroot(tmp / 'd4', filled)
        with q(): stale = BM.main([], root, d4)
        rep.check(stale is False, 'matriks: ringkasan yang belum ditulis ulang ditolak (basi)')
        # INT02-F01: --write hanya untuk satu matriks milik agen; matriks lain tidak berubah walau basi
        snap = lambda: ((d4 / W1).read_bytes(), (d4 / W2).read_bytes())
        before = snap()
        for argv, why in [(['--write'], 'tanpa --matrix'), (['--write', '--matrix', 'W09_W12'], 'tanpa --agent'),
                          (['--write', '--matrix', 'W09_W12', '--agent', 'Codex'], 'Codex menulis W09_W12'),
                          (['--write', '--matrix', 'W13_W16', '--agent', 'Claude'], 'Claude menulis W13_W16'),
                          (['--write', '--matrix', 'W99', '--agent', 'Claude'], 'matriks tak dikenal')]:
            with q(): okw = BM.main(argv, root, d4)
            rep.check(okw is False and snap() == before, f'F01: --write ditolak tanpa menulis apa pun ({why})')
        with q(): okc = BM.main(['--write', '--matrix', 'W09_W12', '--agent', 'Claude'], root, d4)
        after = snap()
        rep.check(okc is True and after[0] != before[0] and after[1] == before[1], 'F01: Claude menulis W09_W12; W13_W16 (basi) tetap byte-identik')
        with q(): mixed = BM.main([], root, d4)
        rep.check(mixed is False, 'F01: mode check membaca kedua matriks; W13_W16 yang basi tetap terdeteksi')
        with q(): okx = BM.main(['--write', '--matrix', 'W13_W16', '--agent', 'Codex'], root, d4)
        rep.check(okx is True and snap()[0] == after[0] and snap()[1] != after[1], 'F01: Codex menulis W13_W16; W09_W12 tetap byte-identik')
        with q(): fresh = BM.main([], root, d4)
        rep.check(fresh is True, 'matriks: ringkasan kedua pemilik setelah --write diterima')
    return rep.done()

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
