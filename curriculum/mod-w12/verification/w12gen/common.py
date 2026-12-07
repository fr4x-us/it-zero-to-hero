"""Bantuan bersama generator W12 (CB-3.4, Issue #74). Menjalankan kode dengan CPython desktop (izin owner I54:K-4) untuk
menurunkan ulang kunci; bukan verifikasi runtime Android (O-04, LB-2 NOT VERIFIED)."""
import sys, yaml, re
from pathlib import Path
sys.dont_write_bytecode = True
M = Path(__file__).resolve().parents[2]            # curriculum/mod-w12 (dapat diganti ke salinan sementara oleh gen_w12 --check)
ROOT = M.parents[1]                                 # akar repository
sys.path.insert(0, str(ROOT / 'docs/validation'))
import w916_lib as W

def str_rep(dumper, data):
    if '\n' in data: return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|')
    return dumper.represent_scalar('tag:yaml.org,2002:str', data)
yaml.add_representer(str, str_rep)

def dump(rel, data, header):
    p = M / rel; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(header + '\n' + yaml.dump(data, sort_keys=False, allow_unicode=True, width=110), encoding='utf-8')

def load(rel):
    return yaml.safe_load(open(M / rel, encoding='utf-8'))

ASSERTS = []
def check(cond, msg):
    ASSERTS.append(msg)
    if not cond: raise SystemExit('ASSERT GAGAL: ' + msg)

def run(code, stdin=()):
    return W.run_python_io(code, list(stdin), 10)

def out(code, stdin=()):
    st, o, e = run(code, stdin)
    return st, W.normalize_stdout(o), e

def ev(expr, pre=''):
    """Keluaran print(expr) di CPython desktop (teks); gagal bila error."""
    st, o, e = out(pre + f'print({expr})\n'); check(st == 'OK', f'ekspresi berjalan: {expr} ({e[-80:]})'); return o

def err_of(code, stdin=()):
    """Nama jenis error (mis. 'ValueError') atau None bila program selesai tanpa error."""
    st, o, e = out(code, stdin)
    if st != 'FAIL_ERROR': return None
    return e.strip().splitlines()[-1].split(':')[0]

def err_line(code):
    """Nomor baris SyntaxError yang dilaporkan compile() (None bila sah)."""
    try: compile(code, '<prog>', 'exec')
    except SyntaxError as x: return x.lineno
    return None

def oneline(o):
    return o.replace('\n', ' / ')

def unq(s):
    """Teks opsi tanpa backtick pembuka/penutup."""
    return s.strip().strip('`')

def mc(correct, distractors, key):
    """Pilihan tunggal: jawaban benar di huruf `key`; pengecoh mengisi huruf lain berurutan."""
    opts, dr = [], {}; it = iter(distractors)
    for L in 'abcd':
        if L == key: opts.append({'id': L, 'text': correct})
        else:
            t, why = next(it); opts.append({'id': L, 'text': t}); dr[L] = why
    return opts, dr

FB = 'Kunci dan pembahasan hanya ditampilkan setelah attempt GRADED (FB-A, D-26)'
TPB = 'TP-B: semua-atau-tidak; poin penuh hanya bila jawaban tepat sama dengan kunci'
BASE = {'TF-1': 45, 'TF-2': 75, 'TF-3': 60, 'TF-4': 90, 'TF-5': 75}; EXTRA = {'D1': 0, 'D2': 30, 'D3': 60}; PTS = {'D1': 2, 'D2': 3, 'D3': 4}
COMP = {1: 'comp-w12-while-01', 2: 'comp-w12-for-01', 3: 'comp-w12-accum-01', 4: 'comp-w12-func-01', 5: 'comp-w12-collection-01', 6: 'comp-w12-debug-01'}
NORM_TXT = ('Buang spasi di awal dan akhir isian; selebihnya dibandingkan persis seperti keluaran Python (huruf besar/kecil, spasi di '
            'tengah, titik, tanda kutip di dalam keluaran, dan tanda baca dibedakan; tanda kutip pembuka/penutup isian tidak ditulis)')
ASCII_NOTE = ('domain karakter: semua masukan hanya memuat karakter ASCII yang dapat diketik di keyboard biasa (huruf Latin, digit 0–9, '
              'spasi, tanda baca), sehingga isdigit() bernilai True hanya untuk teks digit 0–9 (W10-F01). Itu belum menjamin int() berhasil: '
              'CPython menolak teks digit lebih dari 4300 digit (nol di depan ikut dihitung) dengan ValueError, sehingga setiap nilai yang '
              'domainnya tidak dijamin diperiksa isdigit() DAN panjangnya dengan len() sebelum int(); setiap nilai yang dijamin sah ditulis '
              'dengan jumlah digit terbatas (KA-08.4, W11-F05, FIX-01)')
def fmt(o):
    """Keluaran beberapa baris ditulis dalam satu baris dengan pemisah ' / ' (seperti opsi soal)."""
    return ' / '.join(o.split('\n'))
