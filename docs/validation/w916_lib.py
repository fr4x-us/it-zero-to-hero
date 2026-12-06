"""Pustaka pemeriksa DOKUMENTASI W9–W16 (INT-02, Issue #54; kontrak docs/CURRICULUM_INTERMODULE_CONTRACT.md).

Bukan evaluator aplikasi dan bukan verifikasi runtime Android (O-04, LB-2 tetap NOT VERIFIED). Owner I54:K-4 mengizinkan
CPython dan SQLite DESKTOP untuk memvalidasi kunci, fixture, dan solusi acuan kurikulum. Model HTML (HV-A) dan Git
(GS-A) di sini adalah model dokumentasi deterministik, sejenis interpreter flowchart W8 di check_keys.py.

Eksekusi kode Python dari berkas kurikulum dilakukan di subproses CPython terpisah (`-I`, direktori sementara, batas
waktu). Itu BUKAN sandbox keamanan; kode yang dijalankan adalah konten repositori yang direview manusia."""
import ast, html.parser, json, os, re, sqlite3, subprocess, sys, tempfile
from pathlib import Path
import yaml

HERE = Path(__file__).parent
TOPIC = yaml.safe_load(open(HERE / 'topic_contract.yaml', encoding='utf-8'))
REG = yaml.safe_load(open(HERE / 'modules_w09_w16.yaml', encoding='utf-8'))

# ---------------- KA-01: subset Python per minggu (AST) ----------------
def allowed_for(week):
    """Himpunan kumulatif (nodes, builtins, methods, tipe konstanta) untuk minggu `week` ('09'..'16')."""
    P = TOPIC['python']; nodes, bi, me = set(), set(), set()
    order = P['python_weeks']
    w = week if week in order else max([x for x in order if x <= week], default=None)
    if w is None: return set(), set(), set(), set()
    for x in order:
        if x <= w:
            nodes |= set(P['weeks'][x]['nodes']); bi |= set(P['weeks'][x]['builtins']); me |= set(P['weeks'][x]['methods'])
    const = {'int', 'float', 'str'} | ({'bool'} if 'bool' in bi else set())
    return nodes, bi, me, const

def python_topic_errors(code, week):
    """Kembalikan daftar pelanggaran KA-01/KA-08 untuk kode `code` di minggu `week`. Kosong = sah."""
    try:
        tree = ast.parse(code)
    except SyntaxError as ex:
        return [f'sintaks tidak sah: {ex.msg} (baris {ex.lineno})']
    nodes, bi, me, const = allowed_for(week)
    forb = set(TOPIC['python']['forbidden_nodes']); err = []
    defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
    for n in ast.walk(tree):
        k = type(n).__name__
        if k in forb: err.append(f'{k} dilarang di W9–W16 (KA-01/KA-08)'); continue
        if k not in nodes: err.append(f'{k} belum diajarkan sampai W{week} (KA-01)'); continue
        if isinstance(n, ast.Constant) and type(n.value).__name__ not in const:
            err.append(f'konstanta {type(n.value).__name__} ({n.value!r}) belum diajarkan sampai W{week}')
        if isinstance(n, ast.Call):
            if n.keywords: err.append('argumen kata kunci belum diajarkan (KA-01)')
            f = n.func
            if isinstance(f, ast.Name):
                if f.id not in bi and f.id not in defined: err.append(f'builtin {f.id}() belum diajarkan sampai W{week} (KA-01)')
            elif isinstance(f, ast.Attribute):
                if f.attr not in me: err.append(f'metode .{f.attr}() belum diajarkan sampai W{week} (KA-01)')
            else:
                err.append('pemanggilan bentuk lain belum diajarkan (KA-01)')
        if isinstance(n, ast.Attribute) and not any(isinstance(p, ast.Call) and p.func is n for p in ast.walk(tree)):
            err.append(f'akses atribut .{n.attr} tanpa pemanggilan tidak termasuk subset')
        if isinstance(n, ast.FunctionDef):
            a = n.args
            if a.defaults or a.kwonlyargs or a.vararg or a.kwarg or a.posonlyargs or n.decorator_list:
                err.append(f'fungsi {n.name}: hanya parameter posisi sederhana (KA-01)')
            if n not in tree.body: err.append(f'fungsi {n.name}: fungsi bersarang/tidak di tingkat modul dilarang (KA-01)')
    return sorted(set(err))

def input_prompt_errors(code):
    """KA-02.2: input() di lab bernilai tanpa argumen."""
    try: tree = ast.parse(code)
    except SyntaxError: return []
    return ['input() dengan prompt di lab bernilai (KA-02.2)' for n in ast.walk(tree)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'input' and n.args]

def module_level_io_errors(code):
    """KA-03.1: kode berbasis fungsi tanpa input()/print di tingkat modul."""
    try: tree = ast.parse(code)
    except SyntaxError: return []
    err = []
    for st in tree.body:
        if isinstance(st, ast.FunctionDef): continue
        for n in ast.walk(st):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ('input', 'print'):
                err.append(f'{n.func.id}() di tingkat modul pada lab fungsi (KA-03.1)')
    return err

# ---------------- KA-02: normalisasi stdout dan float ----------------
def normalize_stdout(s):
    s = s.replace('\r\n', '\n').replace('\r', '\n')
    lines = [l.rstrip(' \t') for l in s.split('\n')]
    while lines and lines[-1] == '': lines.pop()
    return '\n'.join(lines)

FLOAT_TOK = re.compile(r'(?<![\w.])[-+]?\d+\.\d+(?:[eE][-+]?\d+)?(?![\w.])|(?<![\w.])[-+]?\d+(?:\.\d*)?[eE][-+]?\d+(?![\w.])')

def float_token_errors(text, maxdec=None):
    """KA-02.6 (R-A): setiap bilangan desimal di output yang diharapkan tanpa eksponen dan ≤ maxdec angka desimal."""
    maxdec = TOPIC['python']['float_max_decimals'] if maxdec is None else maxdec
    err = []
    for t in FLOAT_TOK.findall(text):
        if re.search(r'[eE]', t): err.append(f'notasi eksponen {t!r} (KA-02.6)')
        elif len(t.split('.')[1]) > maxdec: err.append(f'desimal {t!r} > {maxdec} angka (KA-02.6, R-A)')
    return err

def version_phrase_errors(text):
    return [f'frasa pesan error spesifik versi dinilai: {p!r} (KA-08.2)' for p in TOPIC['python']['version_specific_error_phrases'] if p in text]

# ---------------- eksekusi CPython desktop (I54:K-4) ----------------
_CALL = r'''
import json, sys
def enc(v):
    if isinstance(v, bool): return ["bool", v]
    if isinstance(v, int): return ["int", v]
    if isinstance(v, float): return ["float", repr(v)]
    if isinstance(v, str): return ["str", v]
    if isinstance(v, list): return ["list", [enc(x) for x in v]]
    if isinstance(v, dict): return ["dict", [[enc(k), enc(x)] for k, x in v.items()]]
    if v is None: return ["none", None]
    return ["other", type(v).__name__]
src = open(sys.argv[1], encoding="utf-8").read(); spec = json.load(open(sys.argv[2], encoding="utf-8"))
ns = {"__name__": "kurikulum"}
exec(compile(src, "solusi.py", "exec"), ns)
r = ns[spec["function"]](*spec["args"])
sys.stdout = sys.__stdout__
print("\n@@HASIL@@" + json.dumps(enc(r)))
'''

def _run(argv, stdin_text, timeout_s):
    env = {'PYTHONIOENCODING': 'utf-8', 'PYTHONHASHSEED': '0', 'PATH': os.environ.get('PATH', '')}
    with tempfile.TemporaryDirectory() as d:
        try:
            p = subprocess.run([sys.executable, '-I', *argv(d)], input=stdin_text, capture_output=True, text=True,
                               timeout=timeout_s, cwd=d, env=env)
        except subprocess.TimeoutExpired:
            return 'FAIL_TIMEOUT', '', ''
    if len(p.stdout.encode('utf-8')) > TOPIC['python']['output_limit_bytes']: return 'FAIL_OUTPUT_LIMIT', p.stdout, p.stderr
    return ('FAIL_ERROR' if p.returncode else 'OK'), p.stdout, p.stderr

def run_python_io(code, stdin_lines, timeout_s=10):
    def argv(d):
        f = Path(d) / 'program.py'; f.write_text(code, encoding='utf-8'); return [str(f)]
    stdin_text = ''.join(f'{l}\n' for l in (stdin_lines or []))
    return _run(argv, stdin_text, timeout_s)

def enc_expected(v):
    if isinstance(v, bool): return ['bool', v]
    if isinstance(v, int): return ['int', v]
    if isinstance(v, float): return ['float', repr(v)]
    if isinstance(v, str): return ['str', v]
    if isinstance(v, list): return ['list', [enc_expected(x) for x in v]]
    if isinstance(v, dict): return ['dict', [[enc_expected(k), enc_expected(x)] for k, x in v.items()]]
    if v is None: return ['none', None]
    return ['other', type(v).__name__]

def run_python_call(code, function, args, timeout_s=10):
    """Kembalikan (status, nilai_terenkode|None). Nilai dibandingkan dengan tipe dan urutan kunci dict (KA-03.2)."""
    def argv(d):
        (Path(d) / 's.py').write_text(code, encoding='utf-8'); (Path(d) / 'h.py').write_text(_CALL, encoding='utf-8')
        (Path(d) / 'a.json').write_text(json.dumps({'function': function, 'args': args}), encoding='utf-8')
        return [str(Path(d) / 'h.py'), str(Path(d) / 's.py'), str(Path(d) / 'a.json')]
    st, out, errt = _run(argv, '', timeout_s)
    if st != 'OK' or '@@HASIL@@' not in out: return (st if st != 'OK' else 'FAIL_ERROR'), None
    return 'OK', json.loads(out.rsplit('@@HASIL@@', 1)[1])

def python_check_result(code, chk):
    """Jalankan satu test lab kode terhadap `code`. Kembalikan kode hasil CU-6 §5 (PASS/FAIL_*)."""
    t = max(1, int(chk.get('t_ms', 1000))) / 1000 * 10 + 5   # validator memberi kelonggaran waktu desktop; t_ms kontrak dicek terpisah
    if chk.get('kind') == 'python_io':
        st, out, _ = run_python_io(code, chk.get('stdin'), t)
        if st != 'OK': return st
        return 'PASS' if normalize_stdout(out) == normalize_stdout(str(chk.get('expected_stdout', ''))) else 'FAIL_OUTPUT'
    if chk.get('kind') == 'python_call':
        st, val = run_python_call(code, chk.get('function'), chk.get('args') or [], t)
        if st != 'OK': return st
        return 'PASS' if val == enc_expected(chk.get('expected_return')) else 'FAIL_OUTPUT'
    return 'UNKNOWN_KIND'

# ---------------- KA-04: SQL (SQLite desktop) ----------------
def sql_forbidden(q):
    err = [f'fitur SQL di luar SQ-1/SQ-9: /{p}/' for p in TOPIC['sql']['forbidden_patterns'] if re.search(p, q, re.I | re.M)]
    if len(re.findall(r'\bSELECT\b', q, re.I)) > 1: err.append('subquery/UNION tidak termasuk SQL dasar (KA-04.1)')
    return err

def _db(schema, inserts, reverse=False):
    """reverse=True: urutan fisik baris dibalik (PRIMARY KEY dilepas agar rowid mengikuti urutan sisip terbalik; nilai
    kolom sama). Dipakai untuk mendeteksi urutan yang bergantung pada urutan penyimpanan (SQ-5)."""
    c = sqlite3.connect(':memory:')
    c.executescript(re.sub(r'\s+PRIMARY\s+KEY', '', schema, flags=re.I) if reverse else schema)
    for s in (reversed(inserts) if reverse else inserts): c.execute(s)
    return c

def _cell(v, nd):
    if isinstance(v, float):
        return ('float', f'{v:.{nd}f}') if nd is not None else ('float_unrounded', repr(v))
    if v is None: return ('null', None)
    return (type(v).__name__, v)

def sql_rows(schema, inserts, query, check_table=None, reverse_unordered=False, nd=None):
    c = _db(schema, inserts, reverse=reverse_unordered)
    if reverse_unordered: c.execute('PRAGMA reverse_unordered_selects = ON')
    if check_table:
        c.executescript(query)
        cur = c.execute(f'SELECT * FROM {check_table}')
    else:
        cur = c.execute(query)
    cols = [d[0] for d in cur.description]; rows = [tuple(_cell(v, nd) for v in r) for r in cur.fetchall()]
    c.close(); return cols, rows

def _exp_rows(rows, nd):
    return [tuple(_cell(v, nd) for v in r) for r in (rows or [])]

def sql_check_errors(var, chk, fixture_key):
    """Kembalikan kesalahan pemeriksaan SQL untuk satu fixture (visible/hidden)."""
    err = []; schema = var.get('schema_sql', ''); ins = (var.get('fixtures') or {}).get(fixture_key) or []
    q = chk.get('reference_query', ''); nd = chk.get('round_decimals'); table = chk.get('check_table') if chk.get('kind') == 'sql_state' else None
    err += sql_forbidden(q)
    try:
        cols, rows = sql_rows(schema, ins, q, table, nd=nd)
    except sqlite3.Error as ex:
        return err + [f'query acuan gagal di SQLite desktop: {ex}']
    if any(c[0] == 'float_unrounded' for r in rows for c in r): err.append('hasil real tanpa round_decimals/ROUND (SQ-6)')
    if nd is not None and not re.search(r'\bROUND\s*\(', q, re.I): err.append('round_decimals tanpa ROUND() di query acuan (SQ-6)')
    exp = _exp_rows(((chk.get('expected_rows') or {}).get(fixture_key)), nd)
    ordered = bool(chk.get('order_required'))
    if ordered:
        if not re.search(r'\bORDER\s+BY\b', q, re.I): err.append('order_required tanpa ORDER BY (SQ-5)')
        if rows != exp: err.append(f'hasil acuan ({fixture_key}) ≠ expected_rows (berurutan)')
        if not table:
            _, rr = sql_rows(schema, ins, q, None, reverse_unordered=True, nd=nd)
            if rr != rows: err.append(f'urutan tidak penuh: hasil berubah saat urutan penyimpanan dibalik (SQ-5, tie-break kurang) [{fixture_key}]')
    elif sorted(map(repr, rows)) != sorted(map(repr, exp)):
        err.append(f'hasil acuan ({fixture_key}) ≠ expected_rows (multiset)')
    names = chk.get('column_names')
    if names is not None and list(cols) != list(names): err.append(f'nama kolom {cols} ≠ {names} (SQ-4)')
    if exp and rows and len(exp[0]) != len(rows[0]): err.append('jumlah kolom berbeda (SQ-4)')
    return err

def sql_result(var, chk, query, fixture_key):
    """True bila `query` memberi hasil yang sama dengan expected untuk fixture itu (untuk contoh negatif)."""
    schema = var.get('schema_sql', ''); ins = (var.get('fixtures') or {}).get(fixture_key) or []; nd = chk.get('round_decimals')
    table = chk.get('check_table') if chk.get('kind') == 'sql_state' else None
    try:
        cols, rows = sql_rows(schema, ins, query, table, nd=nd)
    except sqlite3.Error:
        return False
    exp = _exp_rows(((chk.get('expected_rows') or {}).get(fixture_key)), nd)
    return rows == exp if chk.get('order_required') else sorted(map(repr, rows)) == sorted(map(repr, exp))

# ---------------- HV-A: HTML/CSS (W14) ----------------
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}

class _Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children, self.text = tag, dict(attrs), parent, [], ''

class _P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.root = _Node('#root', [], None); self.cur = self.root; self.doctype = None; self.styles = []
        self._in_style = False
    def handle_decl(self, decl): self.doctype = decl
    def handle_starttag(self, tag, attrs):
        n = _Node(tag, attrs, self.cur); self.cur.children.append(n)
        if tag not in VOID: self.cur = n
        if tag == 'style': self._in_style = True
    def handle_startendtag(self, tag, attrs): self.cur.children.append(_Node(tag, attrs, self.cur))
    def handle_endtag(self, tag):
        if tag == 'style': self._in_style = False
        n = self.cur
        while n is not None and n.tag != tag: n = n.parent
        if n is not None and n.parent is not None: self.cur = n.parent
    def handle_data(self, data):
        if self._in_style: self.styles.append(data)
        self.cur.text += data

def _walk(n):
    for c in n.children:
        yield c; yield from _walk(c)

def parse_css(text):
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.S); out = {}
    for sel, body in re.findall(r'([^{}@]+)\{([^{}]*)\}', text):
        decls = {}
        for d in body.split(';'):
            if ':' in d:
                k, v = d.split(':', 1); decls[k.strip().lower()] = ' '.join(v.strip().lower().split())
        for s in sel.split(','):
            s = ' '.join(s.strip().split())
            if s: out.setdefault(s, {}).update(decls)
    return out

def _cmp(a, op, b):
    return {'==': a == b, '>=': a >= b, '<=': a <= b, '>': a > b, '<': a < b}[op]

def html_rule_ok(doc, rule):
    p = _P(); p.feed(doc); p.close(); nodes = list(_walk(p.root)); t = rule.get('type')
    if t == 'doctype': return bool(p.doctype) and p.doctype.strip().lower() == 'doctype html'
    if t == 'html_lang': return any(n.tag == 'html' and (n.attrs.get('lang') or '').strip() for n in nodes)
    if t == 'element_count': return _cmp(sum(n.tag == rule['tag'] for n in nodes), rule['op'], rule['value'])
    if t == 'attribute_nonempty':
        els = [n for n in nodes if n.tag == rule['tag']]
        return bool(els) and all((n.attrs.get(rule['attribute']) or '').strip() for n in els)
    if t == 'descendant_count':
        return any(_cmp(sum(d.tag == rule['tag'] for d in _walk(n)), rule['op'], rule['value']) for n in nodes if n.tag == rule['parent'])
    if t == 'css_declaration':
        css = parse_css('\n'.join(p.styles)); d = css.get(' '.join(rule['selector'].split()), {})
        if rule['property'].lower() not in d: return False
        return 'value' not in rule or d[rule['property'].lower()] == ' '.join(str(rule['value']).lower().split())
    raise ValueError(f'jenis aturan HTML tidak dikenal: {t}')

# ---------------- GS-A: model Git (W15, W16) ----------------
class GitError(Exception):
    pass

MARK = ('<<<<<<< ', '=======', '>>>>>>> ')

class GitModel:
    """Model keadaan GS-A (D-31 GT-1–GT-4; KA-05). Deterministik; bukan Git asli."""
    def __init__(self):
        self.inited = False; self.tree = {}; self.stage = {}; self.commits = {}; self.branches = {}; self.head = None
        self.created_at = {}; self.created_from = {}; self.merging = None; self.unmerged = set(); self.n = 0
    def tip(self, b=None): return self.branches.get(b or self.head)
    def snap(self, c): return dict(self.commits[c]['files']) if c else {}
    def first_parent_commit(self, branch, index):
        """Select a commit from the root end of a branch's first-parent chain."""
        if type(index) is not int or index < 1:
            return None
        chain = []
        commit = self.branches.get(branch)
        while commit is not None:
            chain.append(commit)
            parents = self.commits[commit]['parents']
            commit = parents[0] if parents else None
        return chain[-index] if index <= len(chain) else None
    def ancestors(self, c):
        seen, st = set(), [c] if c else []
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); st += self.commits[x]['parents']
        return seen
    def _base(self, a, b):
        A = self.ancestors(a); best = None
        for x in sorted(self.ancestors(b), key=lambda k: -self.commits[k]['n']):
            if x in A: best = x; break
        return best
    def run(self, step):
        if isinstance(step, dict) and 'edit' in step:
            if not self.inited: raise GitError('edit sebelum init')
            self.tree[step['edit']['file']] = str(step['edit']['content']); return
        parts = re.findall(r'"[^"]*"|\S+', str(step))
        if len(parts) < 2 or parts[0] != 'git' or parts[1] not in TOPIC['git']['commands']:
            raise GitError(f'perintah di luar subset GT-2: {step}')
        cmd, args = parts[1], parts[2:]
        if cmd == 'init':
            self.inited = True; self.head = TOPIC['git']['main_branch']; return
        if not self.inited: raise GitError('repositori belum diinisialisasi')
        if cmd in ('status', 'log'): return
        if cmd == 'add':
            if args == ['.']:
                self.stage = dict(self.tree)
            else:
                for f in args:
                    if f not in self.tree: raise GitError(f'berkas {f} tidak ada')
                    self.stage[f] = self.tree[f]
            self.unmerged -= set(self.stage) if args == ['.'] else set(args)
            return
        if cmd == 'commit':
            if len(args) != 2 or args[0] != '-m' or not args[1].strip('"').strip(): raise GitError('commit wajib -m "<pesan>"')
            parent = self.tip()
            if self.merging is None and self.stage == self.snap(parent): raise GitError('tidak ada perubahan untuk di-commit')
            if self.unmerged: raise GitError(f'berkas konflik belum di-add: {sorted(self.unmerged)}')
            if self.merging and any(_has_conflict_markers(v) for v in self.stage.values()):
                raise GitError('penanda konflik masih ada')
            self.n += 1; cid = f'c{self.n}'
            parents = [parent] if parent else []
            if self.merging: parents.append(self.merging)
            self.commits[cid] = {'parents': parents, 'files': dict(self.stage), 'msg': args[1].strip('"'), 'n': self.n}
            self.branches[self.head] = cid; self.merging = None; return
        if cmd == 'branch':
            if len(args) != 1 or args[0] in self.branches or not self.tip(): raise GitError('branch tidak sah')
            branch = args[0]
            self.branches[branch] = self.tip()
            self.created_at[branch] = self.tip()
            self.created_from[branch] = self.head
            return
        if cmd == 'switch':
            if len(args) != 1 or args[0] not in self.branches: raise GitError('branch tidak ada')
            if self.tree != self.snap(self.tip()) or self.stage != self.snap(self.tip()): raise GitError('perubahan belum di-commit; switch ditolak')
            self.head = args[0]; self.tree = self.snap(self.tip()); self.stage = dict(self.tree); return
        if cmd == 'merge':
            if len(args) != 1 or args[0] not in self.branches or self.merging: raise GitError('merge tidak sah')
            ours, theirs = self.tip(), self.tip(args[0])
            if theirs in self.ancestors(ours): return
            if ours in self.ancestors(theirs):
                self.branches[self.head] = theirs; self.tree = self.snap(theirs); self.stage = dict(self.tree); return
            if self.tree != self.snap(ours) or self.stage != self.snap(ours): raise GitError('perubahan belum di-commit; merge ditolak')
            base = self._base(ours, theirs); B, O, T = self.snap(base), self.snap(ours), self.snap(theirs)
            res, stage, conflict = {}, {}, False
            def nl(s): return '' if not s else (s if s.endswith('\n') else s + '\n')
            for f in sorted(set(B) | set(O) | set(T)):
                b, o, t = B.get(f), O.get(f), T.get(f)
                if o == t: v = o
                elif o == b: v = t
                elif t == b: v = o
                else:
                    conflict = True
                    res[f] = f'{MARK[0]}HEAD\n{nl(o)}{MARK[1]}\n{nl(t)}{MARK[2]}{args[0]}\n'
                    if o is not None: stage[f] = o
                    continue
                if v is not None: res[f] = v; stage[f] = v
            self.tree, self.stage = dict(res), stage
            if conflict:
                self.merging = theirs; self.unmerged = {f for f, v in res.items() if v.startswith(MARK[0] + 'HEAD')}; return
            self.n += 1; cid = f'c{self.n}'
            self.commits[cid] = {'parents': [ours, theirs], 'files': dict(res), 'msg': f'Merge {args[0]}', 'n': self.n}
            self.branches[self.head] = cid; self.merging = None; return

def _has_conflict_markers(content):
    return any(line.startswith(MARK[0]) or line == MARK[1] or line.startswith(MARK[2])
               for line in content.split('\n'))


def git_rule_ok(g, rule):
    t = rule.get('type')
    if t == 'commit_count':
        return rule['branch'] in g.branches and _cmp(len(g.ancestors(g.tip(rule['branch']))), rule['op'], rule['value'])
    if t == 'branch_exists': return rule['branch'] in g.branches
    if t == 'branch_own_commits':
        b = rule['branch']
        if b not in g.branches: return False
        own = g.ancestors(g.tip(b)) - g.ancestors(g.created_at.get(b))
        return _cmp(len(own), rule['op'], rule['value'])
    if t == 'merged':
        s, i = rule['source'], rule['into']
        return s in g.branches and i in g.branches and g.tip(s) in g.ancestors(g.tip(i)) and g.tip(s) != g.created_at.get(s)
    if t == 'no_conflict_markers':
        fs = g.snap(g.tip(rule['branch'])) if rule['branch'] in g.branches else {}
        return bool(fs) and not any(_has_conflict_markers(v) for v in fs.values())
    if t in ('file_equals', 'historical_file_equals'):
        branch = rule['branch']
        if t == 'historical_file_equals':
            commit = g.first_parent_commit(branch, rule.get('first_parent_index'))
        else:
            commit = g.branches.get(branch)
        fs = g.snap(commit)
        norm = lambda s: str(s).replace('\r\n', '\n')
        return rule['file'] in fs and norm(fs[rule['file']]) == norm(rule['content'])
    if t == 'branch_origin':
        branch, source = rule['branch'], rule['source']
        if source not in g.branches or branch not in g.branches or g.created_from.get(branch) != source:
            return False
        base = g.created_at.get(branch)
        if base is None:
            return False
        if 'first_parent_index' in rule:
            return base == g.first_parent_commit(source, rule['first_parent_index'])
        return True
    if t == 'conflict_resolved':
        target, source, file = rule['branch'], rule['source'], rule['file']
        tip, source_tip = g.branches.get(target), g.branches.get(source)
        if tip is None or source_tip is None:
            return False
        parents = g.commits[tip]['parents']
        if len(parents) != 2 or parents[1] != source_tip:
            return False
        ours, theirs = parents
        base = g._base(ours, theirs)
        original, left, right = (g.snap(commit).get(file) for commit in (base, ours, theirs))
        resolved = g.snap(tip).get(file)
        return left != right and left != original and right != original and resolved is not None and not _has_conflict_markers(resolved)
    raise ValueError(f'jenis aturan Git tidak dikenal: {t}')

def git_play(steps):
    g = GitModel()
    for s in steps: g.run(s)
    return g
