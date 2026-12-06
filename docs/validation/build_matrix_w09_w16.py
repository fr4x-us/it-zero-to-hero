"""Bagian ringkasan otomatis matriks cakupan W9–W16 (I54:K-5; INT-02, Issue #54).

Data cakupan ditulis tangan oleh agen pemilik di blok DATA-CAKUPAN dokumen matriksnya. Skrip ini menghitung status
per modul dan menulis/memeriksa bagian RINGKASAN-OTOMATIS. Tidak ada klaim cakupan untuk modul yang belum diproduksi.

  python3 docs/validation/build_matrix_w09_w16.py           # --check (default): baca KEDUA matriks; ringkasan = hasil hitung
  python3 docs/validation/build_matrix_w09_w16.py --write --matrix W09_W12 --agent Claude   # hanya pemilik (I54:K-5)
  python3 docs/validation/build_matrix_w09_w16.py --write --matrix W13_W16 --agent Codex

INT02-F01: --write wajib menyebut tepat satu matriks dan agen pemiliknya (registri modules_w09_w16.yaml → matrices).
Matriks lain TIDAK PERNAH ditulis, termasuk bila ringkasannya basi; kebasian itu hanya dilaporkan dan diselesaikan
oleh pemiliknya atau tugas INT."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import ROOT, CUR, Report
import check_w09_w16 as C

BEGIN, END = '<!-- RINGKASAN-OTOMATIS:MULAI -->', '<!-- RINGKASAN-OTOMATIS:SELESAI -->'

def render(key, res, data):
    mods = C.REG['matrices'][key]['modules']
    lines = ['| Modul | Tugas | Status validator | Konsep wajib (data) | PASS | OPEN | GAP | Kesetaraan PASS/OPEN | Klaim cakupan |',
             '|---|---|---|---|---|---|---|---|---|']
    for m in mods:
        r = res[m]; md = (data or {}).get(f'W{m}') or {}; cov = r.counts.get('coverage') if r.status != 'NOT_PRODUCED' else None
        n = len(md.get('concepts') or [])
        if r.status == 'NOT_PRODUCED':
            claim = 'Tidak ada (modul belum diproduksi)'
        elif r.status == 'PASS':
            claim = 'Lolos pemeriksaan dokumentasi penulis; belum review independen/penerimaan owner'
        else:
            claim = 'Belum ada (bukan PASS)'
        vals = (f'{cov["PASS"]} | {cov["OPEN"]} | {cov["GAP"]} | {cov["eq_PASS"]}/{cov["eq_OPEN"]}' if cov else '— | — | — | —')
        lines.append(f'| W{int(m)} | {C.REG["modules"][m]["task"]} | {r.status} | {n if r.status != "NOT_PRODUCED" else "—"} | {vals} | {claim} |')
    return '\n'.join(lines) + '\n'

def section(text):
    mm = re.search(re.escape(BEGIN) + r'\n(.*?)' + re.escape(END), text, re.S)
    return mm.group(1) if mm else None

def _arg(argv, k):
    return argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) else None

def main(argv=None, root=CUR, docroot=ROOT):
    argv = sys.argv[1:] if argv is None else argv
    rep = Report('matriks W9–W16')
    write = '--write' in argv; target = _arg(argv, '--matrix'); agent = _arg(argv, '--agent')
    if write:
        meta = C.REG['matrices'].get(target)
        if meta is None:
            print(f'  DITOLAK --write: --matrix wajib salah satu {sorted(C.REG["matrices"])} (didapat {target!r}); tidak ada berkas ditulis')
            return False
        if agent != meta['owner']:
            print(f'  DITOLAK --write: matriks {target} milik {meta["owner"]} (I54:K-5); agen {agent!r} tidak boleh menulisnya; tidak ada berkas ditulis')
            return False
    res, _ = C.run(root, docroot, quiet=True)
    for key, meta in C.REG['matrices'].items():
        f = docroot / meta['file']
        if not rep.check(f.exists(), f'{meta["file"]} ada'): continue
        txt = f.read_text(encoding='utf-8')
        data, why = C.coverage_data(key, docroot)
        rep.check(data is not None, f'{meta["file"]}: blok DATA-CAKUPAN terbaca ({why})')
        rep.check(f'Pemilik eksklusif: **{meta["owner"]}**' in txt, f'{meta["file"]}: pernyataan pemilik eksklusif {meta["owner"]} (I54:K-5)')
        new = render(key, res, data)
        old = section(txt)
        if not rep.check(old is not None, f'{meta["file"]}: penanda RINGKASAN-OTOMATIS ada'): continue
        if write and key == target:
            f.write_text(txt.replace(BEGIN + '\n' + old + END, BEGIN + '\n' + new + END), encoding='utf-8')
            print(f'  ditulis: {meta["file"]} (pemilik {meta["owner"]})')
        elif write:
            print(f'  tidak ditulis: {meta["file"]} (milik {meta["owner"]}){" — ringkasan BASI, diselesaikan pemiliknya/INT" if old != new else ""}')
        else:
            rep.check(old == new, f'{meta["file"]}: ringkasan tidak sesuai hasil hitung (pemilik {meta["owner"]} menjalankan --write --matrix {key} --agent {meta["owner"]})')
        # tidak ada klaim cakupan untuk modul yang belum diproduksi
        for m in meta['modules']:
            if res[m].status == 'NOT_PRODUCED':
                rep.check(not ((data or {}).get(f'W{m}') or {}).get('concepts'), f'{meta["file"]}: W{m} belum diproduksi tetapi data cakupan diisi (klaim palsu)')
    st = {m: r.status for m, r in res.items()}
    print('  status matriks: ' + ', '.join(f'W{int(m)} {s}' for m, s in st.items()))
    return rep.done()

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
