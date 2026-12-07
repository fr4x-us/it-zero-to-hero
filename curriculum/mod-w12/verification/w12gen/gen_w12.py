"""Generator dan pemeriksa HITUNG butir W12 (CB-3.4, Issue #74).

Membangkitkan YAML teori, concept, lab, rubrik proyek, dan spec lab W12, lalu MENJALANKAN setiap kode, solusi acuan,
contoh negatif, dan model miskonsepsi dengan CPython desktop (izin owner I54:K-4) untuk menurunkan ulang kunci.
Bukan verifikasi runtime Android (O-04, LB-2 NOT VERIFIED).

Mode:
  python3 -B gen_w12.py            (= --check) bangkitkan ke salinan sementara di luar repository, jalankan semua asersi,
                                    lalu bandingkan per byte dengan berkas yang di-commit. Tidak menulis ke repository.
  python3 -B gen_w12.py --write    (penyusun) tulis berkas ke curriculum/mod-w12/.

Pelajaran W9–W11 dan FIX-01 diterapkan sejak awal: definisi teknis tepat; kedua varian menilai konsep inti yang setara;
bukti semantik tidak disimpulkan dari keluaran benar (W11-F02); batas domain ASCII dan batas panjang sebelum int() (W11-F05,
FIX-01); fixture bernilai membedakan solusi tanpa batas panjang; TPL-17."""
import sys, os, shutil, subprocess, tempfile, filecmp
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
from common import *

GENERATED = ['theory/blueprint.yaml'] + [f'theory/items/s{i:02d}.yaml' for i in range(1, 21)] + [f'concept/items/s{i:02d}.yaml' for i in range(1, 7)] + \
            [f'lab/act-0{a}/{f}' for a in (1, 2, 3) for f in ('checks.yaml', 'spec.md')] + ['project/rubric.yaml']

def key_positions():
    from collections import Counter
    c = Counter()
    for rel in GENERATED:
        if not rel.endswith('.yaml'): continue
        d = yaml.safe_load(open(common.M / rel, encoding='utf-8'))
        for v in (d.get('variants') or []) if isinstance(d, dict) else []:
            if isinstance(v.get('key'), str) and v['key'] in 'abcd': c[v['key']] += 1
            if isinstance(v.get('correction_key'), str): c[v['correction_key']] += 1
    return dict(sorted(c.items()))

def build_all():
    import theory, concept, lab, project
    theory.build_theory(); theory.verify_theory()
    concept.build_concept(); concept.verify_concept()
    lab.build_lab()
    rb, coded = project.build_project()
    rb['reviewer_examples'] = project.reviewer_examples(rb)
    dump('project/rubric.yaml', rb, '# W12 — rubrik mini-project (MR-A, D-33). Kunci, solusi acuan, versi rusak, contoh evaluasi hanya untuk reviewer/penilai;\n# tidak ditampilkan kepada pelajar sebelum dinilai.')
    r = subprocess.run([sys.executable, '-B', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'labspec_w12.py'), str(common.M)], capture_output=True, text=True)
    check(r.returncode == 0, f'spec lab dibangkitkan dari checks.yaml ({r.stderr[-200:]})')
    kp = key_positions(); vals = [kp.get(k, 0) for k in 'abcd']
    check(max(vals) - min(vals) <= 1, f'posisi kunci seimbang {kp} (validator: selisih ≤ 3)')
    return kp, project

if __name__ == '__main__':
    write = '--write' in sys.argv
    repo_mod = common.M
    if not write:
        tmp = tempfile.mkdtemp(prefix='w12gen-')
        common.M = Path(tmp) / 'mod-w12'
        shutil.copytree(repo_mod, common.M, ignore=shutil.ignore_patterns('verification', '__pycache__'))
    kp, project = build_all()
    print(f'MODE: {"--write (menulis ke repository)" if write else "--check (salinan sementara; repository tidak ditulis)"}')
    print(f'POSISI KUNCI: {kp}')
    print(f'WAKTU JALAN ACUAN PROYEK (CPython desktop, informasi; bukan asersi): ~{project.TIMING["ms"]} ms/test')
    print(f'ASERSI LULUS: {len(ASSERTS)}')
    if '-v' in sys.argv:
        for a in ASSERTS: print('  OK', a)
    if not write:
        diff = [rel for rel in GENERATED if not filecmp.cmp(repo_mod / rel, common.M / rel, shallow=False)]
        shutil.rmtree(Path(tmp))
        print(f'PERBANDINGAN DENGAN BERKAS DI REPOSITORY: {len(GENERATED) - len(diff)}/{len(GENERATED)} identik')
        for rel in diff: print('  BERBEDA', rel)
        sys.exit(1 if diff else 0)
