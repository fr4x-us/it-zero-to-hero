"""Bank soal penjelasan konsep W12 (D-23): 6 slot × 2 varian, 20 poin. Setiap varian menilai SEMUA konsep wajib slotnya
(D-39 (1), pelajaran W09-F02/F03); setiap fakta butir dijalankan di CPython desktop (verify_concept), bukan runtime Android."""
from common import *

CV = ['CE-V1 kosong → 0 poin', 'CE-V2 ID tidak dikenal → 0 poin, INVALID_ANSWER', 'CE-V3 ID ganda → 0 poin, INVALID_ANSWER',
      'CE-V4 bentuk salah → 0 poin, INVALID_ANSWER', 'CE-V5 jawaban sebagian dinilai sesuai format', 'CE-V7 kunci hilang/konten rusak → EVALUATION_ERROR, bukan 0 poin']
CFB = 'Kunci dan umpan balik ditampilkan setelah attempt dinilai'
CONCEPT = {}
S06_MODELS = {}

# ---- s01 CE-S4 (LO1) — perilaku while: 0 putaran, tidak berhenti (tanpa perubahan / arah salah), banyak putaran
# Setiap item kiri = (nilai awal, kondisi, badan); verifikasi menjalankan program dengan batas pengaman 100 putaran.
CONCEPT['s01'] = dict(lo=1, fmt='CE-S4', maxp=4, rc=['kondisi while diperiksa sebelum setiap putaran, sehingga badan dapat dijalankan 0 kali',
    'bila kondisi while masih True saat pertama diperiksa, perulangan tanpa return dan tanpa error hanya berhenti bila badan mengubah variabel kondisi sampai kondisi menjadi False; tanpa perubahan ke arah itu, perulangan tidak pernah berhenti',
    'banyak putaran ditentukan nilai awal, kondisi, dan besar perubahan (+= atau -=)'], variants=[
  dict(stem='Setiap baris kiri menjelaskan satu program `while`. Cocokkan dengan perilaku program itu.', var='n',
       loops=[('n = 5', 'n < 3', 'n += 1'), ('n = 0', 'n < 3', 'print(n)'), ('n = 0', 'n < 3', 'n += 1'), ('n = 0', 'n < 3', 'n -= 1')],
       right=['Tidak pernah berhenti: `n` tidak diubah di badan perulangan', 'Berhenti setelah 3 putaran dengan `n` = 3',
              'Badan tidak dijalankan sama sekali: kondisi sudah False sebelum putaran pertama', 'Tidak pernah berhenti: `n` bergerak menjauhi batas sehingga kondisi selalu True',
              'Badan dijalankan satu kali dulu, lalu berhenti'],
       mapping={'L1': 'R3', 'L2': 'R1', 'L3': 'R2', 'L4': 'R4'}, r5='do-while',
       feedback='Kondisi diperiksa **sebelum** setiap putaran: bila sudah False sejak awal, badan dijalankan 0 kali, ke mana pun arah perubahannya. Bila kondisi True di awal, program-program ini (di luar fungsi, tanpa `return`, tanpa error) hanya berhenti bila badan mengubah variabel kondisi sampai kondisi menjadi False; tanpa perubahan ke arah itu, perulangan tidak pernah berhenti. (Di dalam fungsi, `return` juga mengakhiri perulangan; error menghentikan seluruh program.) R5 adalah pengecoh: `while` tidak menjalankan badan dulu sebelum memeriksa kondisi.'),
  dict(stem='Setiap baris kiri menjelaskan satu program `while`. Cocokkan dengan perilaku program itu.', var='s',
       loops=[('s = 9', 's > 5', 's += 2'), ('s = 9', 's > 5', 's -= 2'), ('s = 2', 's > 5', 's -= 1'), ('s = 9', 's > 5', 'print(s)')],
       right=['Badan tidak dijalankan sama sekali: kondisi sudah False sebelum putaran pertama', 'Tidak pernah berhenti: `s` bergerak menjauhi batas sehingga kondisi selalu True',
              'Tidak pernah berhenti: `s` tidak diubah di badan perulangan', 'Berhenti setelah 2 putaran dengan `s` = 5',
              'Badan dijalankan satu kali dulu, lalu berhenti'],
       mapping={'L1': 'R2', 'L2': 'R4', 'L3': 'R1', 'L4': 'R3'}, r5='do-while',
       feedback='Kondisi diperiksa **sebelum** setiap putaran: bila sudah False sejak awal, badan dijalankan 0 kali, ke mana pun arah perubahannya. Bila kondisi True di awal, program-program ini (di luar fungsi, tanpa `return`, tanpa error) hanya berhenti bila badan mengubah variabel kondisi sampai kondisi menjadi False; tanpa perubahan ke arah itu, perulangan tidak pernah berhenti. (Di dalam fungsi, `return` juga mengakhiri perulangan; error menghentikan seluruh program.) R5 adalah pengecoh: `while` tidak menjalankan badan dulu sebelum memeriksa kondisi.')])
for v in CONCEPT['s01']['variants']:
    v['left'] = [f'`{a}`, lalu `while {c}:` dengan badan `{b}`' for a, c, b in v['loops']]

# ---- s02 CE-S2 (LO2) — for atas range(len(...)): urutan, batas akhir eksklusif, berhenti sendiri
P02A = 'nilai = [7, 4, 9]\nfor i in range(len(nilai)):\n    print(i, nilai[i])\n'
P02B = 'kata = "pena"\nfor i in range(len(kata)):\n    print(i, kata[i])\n'
CONCEPT['s02'] = dict(lo=2, fmt='CE-S2', maxp=3, rc=['for mengambil elemen satu per satu dari kiri ke kanan, sekali per putaran',
    'range(a, b) menghasilkan a sampai b − 1 (batas akhir tidak ikut); range(len(x)) menghasilkan tepat semua indeks sah x',
    'perulangan for berhenti sendiri setelah nilai terakhir bila tidak diakhiri lebih awal oleh return atau error; variabel perulangan tidak perlu diubah di badan'], variants=[
  dict(prog=P02A, stem='Perhatikan program berikut. Pilih **semua** pernyataan yang benar.',
       multi=[('Baris pertama yang dicetak adalah `0 7`', None, 'urutan'),
              ('`range(len(nilai))` menghasilkan 0 sampai 3, sehingga program berhenti dengan IndexError', 'Batas akhir 3 tidak ikut; `range(3)` menghasilkan 0, 1, 2, tepat semua indeks sah', None),
              ('`i` berisi 0, 1, lalu 2, sehingga setiap indeks `nilai` dipakai tepat sekali', None, 'range'),
              ('Agar perulangan berhenti, `i += 1` harus ditulis di badan perulangan', '`for` mengambil nilai berikutnya sendiri dan berhenti setelah nilai terakhir', None),
              ('Perulangan berhenti sendiri setelah `i` = 2, tanpa perintah tambahan', None, 'berhenti')],
       facts=dict(first='0 7', idx='0 1 2', n=3),
       feedback='`for` mengambil nilai berikutnya sendiri dari kiri ke kanan dan berhenti setelah nilai terakhir. `range(len(x))` menghasilkan 0 sampai len(x) − 1, yaitu semua indeks sah.'),
  dict(prog=P02B, stem='Perhatikan program berikut. Pilih **semua** pernyataan yang benar.',
       multi=[('Agar perulangan berhenti, `i += 1` harus ditulis di badan perulangan', '`for` mengambil nilai berikutnya sendiri dan berhenti setelah nilai terakhir', None),
              ('Perulangan berhenti sendiri setelah `i` = 3, tanpa perintah tambahan', None, 'berhenti'),
              ('`i` berisi 0, 1, 2, lalu 3, sehingga setiap indeks `kata` dipakai tepat sekali', None, 'range'),
              ('Baris pertama yang dicetak adalah `0 p`', None, 'urutan'),
              ('`range(len(kata))` menghasilkan 0 sampai 4, sehingga program berhenti dengan IndexError', 'Batas akhir 4 tidak ikut; `range(4)` menghasilkan 0, 1, 2, 3, tepat semua indeks sah', None)],
       facts=dict(first='0 p', idx='0 1 2 3', n=4),
       feedback='`for` mengambil nilai berikutnya sendiri dari kiri ke kanan dan berhenti setelah nilai terakhir. `range(len(x))` menghasilkan 0 sampai len(x) − 1, yaitu semua indeks sah.')])

# ---- s03 CE-S5 (LO3) — akumulator: nilai awal sebelum perulangan, += / -=, nilai antara
P03A = 'data = [3, 8, 5]\ntotal = 0\nfor x in data:\n    total += x\nprint(total)\n'
P03B = 'stok = [10, 4, 6]\nsisa = 50\nfor s in stok:\n    sisa -= s\nprint(sisa)\n'
CONCEPT['s03'] = dict(lo=3, fmt='CE-S5', maxp=4, rc=['akumulator diberi nilai awal sekali sebelum perulangan; nilai awal di dalam perulangan menghapus hasil di setiap putaran',
    '+= dan -= menghitung nilai baru dari nilai lama (x += a sama dengan x = x + a)', 'nilai akumulator diperbarui di setiap putaran, sehingga nilai antaranya dapat ditelusuri'], variants=[
  dict(prog=P03A, stem='Seorang siswa menjelaskan program berikut. Temukan baris penjelasan yang salah, lalu pilih koreksinya.',
       lines=['`total = 0` memberi nilai awal satu kali sebelum perulangan dimulai', '`total += x` sama dengan `total = total + x`',
              'Setelah putaran pertama `total` bernilai 3, dan setelah putaran kedua bernilai 11', 'Bila `total = 0` dipindah ke dalam perulangan (sebelum `total += x`), hasilnya tetap 16',
              'Program mencetak `16`'],
       error_line='4', init='total = 0', acc='total', moved_out='5', trace=['3', '11', '16'],
       corr=('Di dalam perulangan, `total` dikosongkan di setiap putaran, sehingga yang tercetak hanya elemen terakhir (5)', [
           ('Hasilnya menjadi 0, karena `total` dikosongkan setelah perulangan selesai', '`total = 0` dijalankan di awal setiap putaran, lalu `total += x` tetap dijalankan, sehingga sisa elemen terakhir'),
           ('Program berhenti dengan NameError karena `total` dibuat di dalam perulangan', '`total` sudah diberi nilai di dalam perulangan, jadi tetap ada setelah perulangan'),
           ('Hasilnya tetap 16, karena `+=` selalu menambah ke total sebelumnya', '`total = 0` di setiap putaran membuang total sebelumnya')], 'b'),
       feedback='Akumulator diberi nilai awal **sekali**, sebelum perulangan. Bila nilai awal ditulis di dalam perulangan, total dihapus setiap putaran.'),
  dict(prog=P03B, stem='Seorang siswa menjelaskan program berikut. Temukan baris penjelasan yang salah, lalu pilih koreksinya.',
       lines=['`sisa = 50` memberi nilai awal satu kali sebelum perulangan dimulai', '`sisa -= s` sama dengan `sisa = sisa - s`',
              'Setelah putaran pertama `sisa` bernilai 40, dan setelah putaran kedua bernilai 36', 'Bila `sisa = 50` dipindah ke dalam perulangan (sebelum `sisa -= s`), hasilnya tetap 30',
              'Program mencetak `30`'],
       error_line='4', init='sisa = 50', acc='sisa', moved_out='44', trace=['40', '36', '30'],
       corr=('Di dalam perulangan, `sisa` dikembalikan ke 50 di setiap putaran, sehingga yang tercetak 50 − 6 = 44', [
           ('Hasilnya menjadi 50, karena `sisa` dikembalikan ke 50 setelah perulangan selesai', '`sisa = 50` dijalankan di awal setiap putaran, lalu `sisa -= s` tetap dijalankan untuk elemen terakhir'),
           ('Program berhenti dengan NameError karena `sisa` dibuat di dalam perulangan', '`sisa` sudah diberi nilai di dalam perulangan, jadi tetap ada setelah perulangan'),
           ('Hasilnya tetap 30, karena `-=` selalu mengurangi dari sisa sebelumnya', '`sisa = 50` di setiap putaran membuang hasil pengurangan sebelumnya')], 'd'),
       feedback='Akumulator diberi nilai awal **sekali**, sebelum perulangan. Bila nilai awal ditulis di dalam perulangan, hasil putaran sebelumnya hilang.')])

# ---- s04 CE-S3 (LO4) — alur pemanggilan fungsi
P04A = 'def luas(p, l):\n    return p * l\n\nhasil = luas(2 + 1, 4) + 5\nprint(hasil)\n'
P04B = 'def kurangi(a, b):\n    return a - b\n\nsisa = kurangi(10, 3 * 2) * 2\nprint(sisa)\n'
CONCEPT['s04'] = dict(lo=4, fmt='CE-S3', maxp=3, rc=['argumen dihitung lebih dulu, lalu dipasangkan ke parameter menurut urutan (posisi)',
    'badan fungsi dijalankan sampai return, yang menghentikan fungsi dan mengirim nilai kembali',
    'nilai kembali menggantikan pemanggilan di ekspresi pemanggil'], variants=[
  dict(prog=P04A, stem='Urutkan langkah yang dikerjakan Python saat baris `hasil = luas(2 + 1, 4) + 5` dijalankan, dari pertama sampai terakhir.',
       items=['Argumen dihitung: `2 + 1` menjadi 3', 'Parameter diberi nilai: `p` = 3 dan `l` = 4', 'Badan fungsi dijalankan sampai `return p * l`, yang mengembalikan 12',
              'Nilai kembali 12 menggantikan pemanggilan, lalu 12 + 5 = 17 disimpan di `hasil`'], display=['C', 'A', 'D', 'B'],
       facts=dict(arg=3, params=(3, 4), ret=12, final=17, fn='luas'),
       feedback='Saat fungsi dipanggil: argumen dihitung, dipasangkan ke parameter menurut urutan, badan dijalankan sampai `return`, lalu nilai kembali menggantikan pemanggilan di ekspresi.'),
  dict(prog=P04B, stem='Urutkan langkah yang dikerjakan Python saat baris `sisa = kurangi(10, 3 * 2) * 2` dijalankan, dari pertama sampai terakhir.',
       items=['Argumen dihitung: `3 * 2` menjadi 6', 'Parameter diberi nilai: `a` = 10 dan `b` = 6', 'Badan fungsi dijalankan sampai `return a - b`, yang mengembalikan 4',
              'Nilai kembali 4 menggantikan pemanggilan, lalu 4 × 2 = 8 disimpan di `sisa`'], display=['B', 'D', 'A', 'C'],
       facts=dict(arg=6, params=(10, 6), ret=4, final=8, fn='kurangi'),
       feedback='Saat fungsi dipanggil: argumen dihitung, dipasangkan ke parameter menurut urutan, badan dijalankan sampai `return`, lalu nilai kembali menggantikan pemanggilan di ekspresi.')])

# ---- s05 CE-S2 (LO5) — fungsi akumulasi per kunci (KA-10.5): return, if k in d, urutan sisipan
P05A = 'def hitung(daftar):\n    hasil = {}\n    for k in daftar:\n        if k in hasil:\n            hasil[k] += 1\n        else:\n            hasil[k] = 1\n    return hasil\n\nr = hitung(["teh", "kopi", "teh"])\n'
P05B = 'def hitung(daftar):\n    hasil = {}\n    for k in daftar:\n        if k in hasil:\n            hasil[k] += 1\n        else:\n            hasil[k] = 1\n    return hasil\n\nr = hitung(["pena", "buku", "buku", "pena", "buku"])\n'
CONCEPT['s05'] = dict(lo=5, fmt='CE-S2', maxp=3, rc=['fungsi mengirim hasilnya lewat return; nilai kembali dapat disimpan dan dipakai pemanggil',
    'if k in d memilih antara menambah nilai lama dan memberi nilai awal untuk kunci baru (KA-10.5)', 'urutan kunci dict mengikuti urutan kemunculan pertama (urutan sisipan)'], variants=[
  dict(prog=P05A, stem='Perhatikan program berikut. Pilih **semua** pernyataan yang benar.',
       multi=[('Tanpa `if k in hasil`, menulis `hasil[k] += 1` saja menimbulkan KeyError untuk kunci baru', None, 'in-d'),
              ('Bila baris `return hasil` dihapus, `r` tetap berisi dict hasil hitungan', 'Tanpa `return`, fungsi mengembalikan `None`, sehingga `r` bernilai `None`', None),
              ('`r` bernilai `{\'teh\': 2, \'kopi\': 1}`', None, 'urutan'),
              ('Kunci di `r` diurutkan menurut abjad, jadi `r` bernilai `{\'kopi\': 1, \'teh\': 2}`', 'Urutan kunci mengikuti kemunculan pertama, bukan abjad: "teh" muncul lebih dulu', None),
              ('Nilai kembali disimpan di `r`, sehingga `r["teh"]` dapat dipakai di luar fungsi dan bernilai 2', None, 'return')],
       facts=dict(r="{'teh': 2, 'kopi': 1}", key='teh', val='2', abjad="{'kopi': 1, 'teh': 2}"),
       feedback='Fungsi mengirim hasil lewat `return`; tanpa `return` nilainya `None`. `if k in d` mencegah KeyError untuk kunci baru. Urutan kunci mengikuti kemunculan pertama.'),
  dict(prog=P05B, stem='Perhatikan program berikut. Pilih **semua** pernyataan yang benar.',
       multi=[('Nilai kembali disimpan di `r`, sehingga `r["buku"]` dapat dipakai di luar fungsi dan bernilai 3', None, 'return'),
              ('Kunci di `r` diurutkan menurut abjad, jadi `r` bernilai `{\'buku\': 3, \'pena\': 2}`', 'Urutan kunci mengikuti kemunculan pertama, bukan abjad: "pena" muncul lebih dulu', None),
              ('Bila baris `return hasil` dihapus, `r` tetap berisi dict hasil hitungan', 'Tanpa `return`, fungsi mengembalikan `None`, sehingga `r` bernilai `None`', None),
              ('Tanpa `if k in hasil`, menulis `hasil[k] += 1` saja menimbulkan KeyError untuk kunci baru', None, 'in-d'),
              ('`r` bernilai `{\'pena\': 2, \'buku\': 3}`', None, 'urutan')],
       facts=dict(r="{'pena': 2, 'buku': 3}", key='buku', val='3', abjad="{'buku': 3, 'pena': 2}"),
       feedback='Fungsi mengirim hasil lewat `return`; tanpa `return` nilainya `None`. `if k in d` mencegah KeyError untuk kunci baru. Urutan kunci mengikuti kemunculan pertama.')])

# ---- s06 CE-S1 (LO6) — debugging: penelusuran balik, penelusuran dengan print, kasus uji
# W12-N11 (putaran 4): SEMUA opsi menyebut penelusuran balik yang sama dan benar (`IndexError` di baris 4) dan perbaikan yang
# sama, sehingga membaca penelusuran balik saja tidak menentukan kunci. Opsi berbeda pada dua dimensi seimbang (2 × 2):
#   P = hasil `print(i)` sebelum baris error: benar (dijalankan) atau model "range ikut batas akhir dan print berlanjut
#       melewati error" (dijalankan);
#   R = sesudah perbaikan: kasus uji dijalankan ulang, atau "error hilang berarti fungsi pasti benar".
# Kunci = P benar dan R benar. Setiap nilai P dan R muncul tepat di dua opsi, jadi kunci bukan "opsi tengah" pola.
P06A = 'def total_akhir(data, n):\n    total = 0\n    for i in range(len(data) - n, len(data) + 1):\n        total += data[i]\n    return total\n'
F06A = 'def total_akhir(data, n):\n    total = 0\n    for i in range(len(data) - n, len(data)):\n        total += data[i]\n    return total\n'
P06B = 'def ambil_awal(kata, n):\n    hasil = ""\n    for i in range(n + 1):\n        hasil += kata[i]\n    return hasil\n'
F06B = 'def ambil_awal(kata, n):\n    hasil = ""\n    for i in range(n):\n        hasil += kata[i]\n    return hasil\n'
S06_TB = 'Penelusuran balik: `IndexError` di baris 4.'
def s06_opt(trace, fix, retest):
    return f'{S06_TB} Dengan `print(i)` sebelum baris 4 tercetak {trace}; indeks terbesar 3. {fix}, {retest}'
def s06_variant(prog, fixed, call, want, tr_ok, tr_bad, fix, rt_ok, rt_bad, layout, wrong_fix, model_bad, stem):
    """layout: huruf → (P benar?, R benar?). Kunci = (True, True). Rasional dihitung dari dimensi yang salah."""
    want_t = want if want.isdigit() else f'`"{want}"`'
    why_p = (f'`print(i)` hanya mencetak nilai sampai error terjadi: tercetak {tr_ok} dan program berhenti di baris 4. '
             f'Nilai sesudahnya tidak pernah dicetak (`range` juga tidak mengikutkan batas akhir)')
    a_, b_, got = wrong_fix
    why_r = (f'Hilangnya error tidak membuktikan fungsi benar: mengganti `{a_}` menjadi `{b_}` juga menghilangkan error, tetapi '
             f'kasus uji memberi {got}, bukan {want_t}. Kasus uji yang hasilnya diketahui harus dijalankan ulang')
    opts, dr, tags = [], {}, {}
    for L in 'abcd':
        p_ok, r_ok = layout[L]; tags[L] = (p_ok, r_ok)
        opts.append({'id': L, 'text': s06_opt(tr_ok if p_ok else tr_bad, fix, rt_ok if r_ok else rt_bad)})
        if not (p_ok and r_ok): dr[L] = ' '.join(w + '.' for ok, w in ((p_ok, why_p), (r_ok, why_r)) if not ok)
    key = [L for L in 'abcd' if layout[L] == (True, True)][0]
    return dict(prog=prog, fixed=fixed, call=call, want=want, err=('IndexError', 4), opts=opts, dr=dr, key=key, tags=tags,
                tr_ok=tr_ok, tr_bad=tr_bad, wrong_fix=wrong_fix, model_bad=model_bad, stem=stem,
                feedback='Penelusuran balik hanya menunjukkan **di mana** error terjadi. `print` di dalam perulangan menunjukkan nilai '
                         'yang benar-benar dicapai sampai error terjadi, sehingga terlihat kapan nilainya mulai salah. Hilangnya '
                         'error belum membuktikan fungsi benar: setelah perbaikan, **jalankan ulang** kasus uji yang hasilnya diketahui.')
CONCEPT['s06'] = dict(lo=6, fmt='CE-S1', maxp=3, rc=['penelusuran balik (traceback) menunjukkan jenis error dan baris tempat error terjadi',
    'penelusuran dengan print menampilkan nilai variabel di setiap putaran, sehingga terlihat kapan nilainya mulai salah',
    'kasus uji dengan hasil yang diketahui membuktikan bug dan dijalankan ulang untuk memastikan perbaikan'], variants=[
  s06_variant(P06A, F06A, 'total_akhir([2, 5, 1, 4], 2)', '5', '2, 3, lalu 4', '2, 3, 4, lalu 5', 'Batas akhir diubah menjadi `len(data)`',
              'lalu kasus uji itu dijalankan ulang untuk memastikan hasilnya 5', 'dan hilangnya error sudah membuktikan bahwa fungsi benar',
              {'a': (False, True), 'b': (True, False), 'c': (True, True), 'd': (False, False)},
              ('range(len(data) - n, len(data) + 1)', 'range(len(data) - n - 1, len(data))', '10'),
              ('range(len(data) - n, len(data) + 1)', 'range(len(data) - n, len(data) + 2)'),
              'Fungsi berikut seharusnya menjumlahkan `n` elemen terakhir `data`. Kasus uji `total_akhir([2, 5, 1, 4], 2)` seharusnya '
              'menghasilkan 5, tetapi program berhenti dengan error. Pilih langkah debugging dan kesimpulan yang **semuanya** benar.'),
  s06_variant(P06B, F06B, 'ambil_awal("kode", 4)', 'kode', '0, 1, 2, 3, lalu 4', '0, 1, 2, 3, 4, lalu 5', '`range(n + 1)` diubah menjadi `range(n)`',
              'lalu kasus uji itu dijalankan ulang untuk memastikan hasilnya `"kode"`', 'dan hilangnya error sudah membuktikan bahwa fungsi benar',
              {'a': (True, True), 'b': (False, False), 'c': (False, True), 'd': (True, False)},
              ('range(n + 1)', 'range(n - 1)', '`"kod"`'),
              ('range(n + 1)', 'range(n + 2)'),
              'Fungsi berikut seharusnya mengambil `n` karakter pertama `kata`. Kasus uji `ambil_awal("kode", 4)` seharusnya '
              'menghasilkan `"kode"`, tetapi program berhenti dengan error. Pilih langkah debugging dan kesimpulan yang **semuanya** benar.')])

VERSION = {'s01': '1.2', 's02': '1.1', 's03': '1.1', 's04': '1.1', 's05': '2.1', 's06': '2.0'}   # TPL-17: 1.0 produksi awal CB-3.4; s01 1.1/1.2 minor (rumusan konsep wajib/umpan balik, W12-F01/N03); s05 2.0 mayor (data dan pengecoh urutan, W12-F03); semua +minor: reachable_values (§3a, N04); s06 2.0 mayor (opsi dan kunci, W12-N11)

def build_concept():
    tot = 0
    for sid, c in CONCEPT.items():
        variants = []
        for x, v in zip('AB', c['variants']):
            d = {'item_id': f'item-w12-c-{sid}-{x.lower()}', 'variant_id': f'mod-w12.concept.{sid}.v{x}', 'item_version': VERSION.get(sid, '1.0'), 'stem': v['stem']}
            if 'prog' in v:
                d['code'] = v['prog']
                check(not W.python_topic_errors(v['prog'], '12'), f'concept {sid} v{x}: kode subset W12 {W.python_topic_errors(v["prog"], "12")}')
            if c['fmt'] == 'CE-S3':
                d['items'] = [{'id': L, 'text': t} for L, t in zip('ABCD', v['items'])]; d['display_order'] = v['display']; d['accepted_sequences'] = [['A', 'B', 'C', 'D']]
                d['credit_rule'] = 'Skor = jumlah pasangan berurutan (x_i, x_{i+1}) yang juga berurutan di SATU urutan diterima; maksimum atas urutan diterima; pasangan dari urutan berbeda tidak digabung (CE-S3a–S3c)'
            elif c['fmt'] == 'CE-S4':
                d['left'] = [{'id': f'L{i}', 'text': t} for i, t in enumerate(v['left'], 1)]; d['right'] = [{'id': f'R{i}', 'text': t} for i, t in enumerate(v['right'], 1)]
                d['key_mapping'] = v['mapping']; d['credit_rule'] = '1 poin per item kiri yang dipetakan ke pasangan benarnya; satu-ke-satu; opsi kanan dipakai dua kali → INVALID_ANSWER (CE-V3)'
            elif c['fmt'] == 'CE-S5':
                d['lines'] = [{'id': str(i), 'text': t} for i, t in enumerate(v['lines'], 1)]; d['error_line'] = v['error_line']
                corr, ds, key = v['corr']; opts, dr = mc(corr, ds, key); d['correction_options'] = opts; d['correction_key'] = key; d['distractor_rationale'] = dr
                d['credit_rule'] = f'P = {c["maxp"]}: baris salah dan perbaikan benar = {c["maxp"]}; hanya baris salah benar = {c["maxp"] // 2}; selain itu 0 (CE-S5)'
            elif c['fmt'] == 'CE-S1':
                d['options'] = v['opts']; d['key'] = v['key']; d['distractor_rationale'] = v['dr']
                d['credit_rule'] = f'{c["maxp"]} bila pilihan = kunci; selain itu 0'
            elif c['fmt'] == 'CE-S2':
                d['options'] = [{'id': L, 'text': t} for L, (t, _, _) in zip('abcde', v['multi'])]; d['key'] = [L for L, (t, w, _) in zip('abcde', v['multi']) if w is None]
                d['distractor_rationale'] = {L: w for L, (t, w, _) in zip('abcde', v['multi']) if w}
                d['credit_rule'] = 'max(0, benar_dipilih − salah_dipilih); penuh hanya bila himpunan tepat sama dengan kunci; pengurangan hanya di soal ini, tidak pernah negatif'
                check(len(d['key']) == c['maxp'], f'concept {sid}: CE-S2 maks = jumlah kunci')
            d['reachable_values'] = reachable(c['fmt'], d, c['maxp'])
            check(d['reachable_values'][0] == 0 and d['reachable_values'][-1] == c['maxp'], f'concept {sid} v{x}: reachable_values {d["reachable_values"]} memuat 0 dan maksimum {c["maxp"]} (QC-01)')
            d['feedback'] = v['feedback']; variants.append(d)
        doc = {'slot_id': f'mod-w12.concept.{sid}', 'competency': COMP[c['lo']], 'required_concepts': c['rc'], 'format': c['fmt'], 'max_points': c['maxp'],
               'content_version': VERSION.get(sid, '1.0'), 'validation': CV, 'feedback_stage': CFB, 'variants': variants}
        dump(f'concept/items/{sid}.yaml', doc, '# W12 — bank soal penjelasan konsep (D-23; kunci tidak ditampilkan sebelum dinilai)')
        tot += c['maxp']
    check(tot == 20, 'concept total 20')
    for sid in ('s02', 's05'):
        ks = [load(f'concept/items/{sid}.yaml')['variants'][i]['key'] for i in (0, 1)]
        check(ks[0] != ks[1], f'concept {sid}: posisi kunci CE-S2 berbeda antarvarian ({ks})')

def score(fmt, d, maxp, ans):
    """Skor satu jawaban berbentuk sah menurut credit_rule butir (dipakai enumerasi reachable_values dan contoh QC-01/QC-02)."""
    if fmt == 'CE-S1': return maxp if ans == d['key'] else 0
    if fmt == 'CE-S2': return max(0, len(set(ans) & set(d['key'])) - len(set(ans) - set(d['key'])))
    if fmt == 'CE-S3':
        return max(sum(1 for a, b in zip(ans, ans[1:]) if b in seq and a in seq and seq.index(b) == seq.index(a) + 1) for seq in d['accepted_sequences'])
    if fmt == 'CE-S4': return sum(1 for l, r in ans.items() if d['key_mapping'].get(l) == r)
    if fmt == 'CE-S5':
        line, corr = ans
        return maxp if line == d['error_line'] and corr == d['correction_key'] else (maxp // 2 if line == d['error_line'] else 0)
def answers(fmt, d):
    import itertools
    if fmt == 'CE-S1': return [o['id'] for o in d['options']]
    if fmt == 'CE-S2': ids = [o['id'] for o in d['options']]; return [list(c) for n in range(1, 6) for c in itertools.combinations(ids, n)]
    if fmt == 'CE-S3': return [list(p) for p in itertools.permutations([i['id'] for i in d['items']])]
    if fmt == 'CE-S4':
        L = [x['id'] for x in d['left']]; Rr = [x['id'] for x in d['right']]
        return [dict(zip(L, p)) for p in itertools.permutations(Rr, len(L))]
    if fmt == 'CE-S5': return [(l['id'], c['id']) for l in d['lines'] for c in d['correction_options']]
def reachable(fmt, d, maxp):
    return sorted({score(fmt, d, maxp, a) for a in answers(fmt, d)})

def _loop(init, cond, body, var):
    """Jalankan satu while dengan batas pengaman 100 putaran; kembalikan (putaran, nilai akhir, berhenti?)."""
    b = '' if body.startswith('print') else body
    code = f'{init}\nputaran = 0\nwhile {cond} and putaran < 100:\n    {b or "putaran = putaran"}\n    putaran += 1\nprint(putaran, {var})\n'
    o = out(code)[1].split(); return int(o[0]), int(o[1]), int(o[0]) < 100

def verify_concept():
    # s01: perilaku setiap while dijalankan (batas pengaman 100 putaran = "tidak pernah berhenti")
    for v in CONCEPT['s01']['variants']:
        var = v['var']
        for i, (a, cnd, b) in enumerate(v['loops'], 1):
            check(not W.python_topic_errors(f'{a}\nwhile {cnd}:\n    {b}\n', '12'), f'concept s01: loop L{i} subset W12')
            n, val, stops = _loop(a, cnd, b, var); R = v['right'][int(v['mapping'][f'L{i}'][1:]) - 1]
            if not stops: want = 'tidak diubah' in R if b.startswith('print') else 'menjauhi' in R
            elif n == 0: want = 'tidak dijalankan sama sekali' in R
            else: want = f'Berhenti setelah {n} putaran dengan `{var}` = {val}' == R
            check(want, f'concept s01 {var}: L{i} ({a}; while {cnd}: {b}) → {n} putaran, {var}={val}, berhenti={stops} sesuai R')
        check(sorted(v['mapping'].values()) == ['R1', 'R2', 'R3', 'R4'] and v['right'][4].startswith('Badan dijalankan satu kali'), f'concept s01 {var}: satu-ke-satu; R5 = model do-while (tidak dipetakan)')
        a, cnd, b = [l for l in v['loops'] if _loop(*l, var)[0] == 0][0]
        dw = out(f'{a}\n{b}\nputaran = 1\nwhile {cnd} and putaran < 100:\n    {b}\n    putaran += 1\nprint(putaran)\n')[1]
        check(dw == '1', f'concept s01 {var}: model do-while (badan dulu) → 1 putaran = R5, berbeda dari kunci 0 putaran')
        # H03/N03: kondisi False sejak awal → 0 putaran WALAUPUN badan menjauhkan variabel dari batas (bila badan dijalankan,
        # kondisi tetap False); jadi syarat "badan harus mengubah variabel kondisi" hanya berlaku bila kondisi True di awal
        cond_after_body = out(f'{a}\n{b}\nprint({cnd})\n')[1]
        check(out(f'{a}\nprint({cnd})\n')[1] == 'False' and cond_after_body == 'False' and _loop(a, cnd, b, var)[2],
              f'concept s01 {var}: {a}; while {cnd}: {b} — kondisi False sejak awal, badan menjauhi batas, tetap berhenti (0 putaran)')
        check(CONCEPT['s01']['rc'][1].startswith('bila kondisi while masih True saat pertama diperiksa'), 'concept s01: konsep wajib kedua dibatasi pada kondisi True di awal (N03/H03)')
    # s02: setiap pernyataan dibuktikan
    for v in CONCEPT['s02']['variants']:
        f = v['facts']; p = v['prog']; st, o, e = out(p)
        check(st == 'OK' and o.split('\n')[0] == f['first'], f'concept s02: baris pertama {f["first"]} (urutan kiri ke kanan), tanpa IndexError')
        check(' '.join(l.split()[0] for l in o.split('\n')) == f['idx'] and len(o.split('\n')) == f['n'], f'concept s02: i = {f["idx"]}, {f["n"]} putaran (range eksklusif)')
        withinc = p + '    i += 1\n'   # i += 1 di akhir badan for
        check(out(withinc)[1] == o, 'concept s02: menambah i += 1 tidak mengubah jalannya for (for mengambil nilai berikutnya sendiri)')
        tags = sorted(t for _, w, t in v['multi'] if w is None); check(tags == ['berhenti', 'range', 'urutan'], f'concept s02: tiga pernyataan benar, satu per konsep {tags}')
    # s03: hasil, nilai antara, dan model nilai awal di dalam perulangan dijalankan
    for v in CONCEPT['s03']['variants']:
        p = v['prog']; acc = v['acc']; st, o, _ = out(p); check(o == v['lines'][4].split('`')[1], f'concept s03: program mencetak {o}')
        aug = 'total += x' if acc == 'total' else 'sisa -= s'; long = 'total = total + x' if acc == 'total' else 'sisa = sisa - s'
        tr = out(p.replace(f'    {aug}\n', f'    {aug}\n    print({acc})\n').replace(f'print({acc})\n', '', 0))[1].split('\n')
        check(tr[:3] == v['trace'], f'concept s03: nilai antara {v["trace"]} (baris 3 benar)')
        moved = p.replace(f'{v["init"]}\n', '', 1).replace(f'    {aug}', f'    {v["init"]}\n    {aug}')
        check(not W.python_topic_errors(moved, '12') and out(moved)[1] == v['moved_out'], f'concept s03: model nilai awal di dalam perulangan → {v["moved_out"]} (baris 4 salah; koreksi kunci)')
        check(v['error_line'] == '4', 'concept s03: baris salah = 4')
        check(out(p.replace(aug, long))[1] == o, f'concept s03: {aug} setara {long} (baris 2 benar)')
    # s04: alur pemanggilan diinstrumentasi
    for v in CONCEPT['s04']['variants']:
        f = v['facts']; p = v['prog']; st, o, _ = out(p); check(o == str(f['final']), f'concept s04: hasil akhir {f["final"]}')
        fn = f['fn']; params = p.split('(')[1].split(')')[0]
        inst = p.replace(f'def {fn}({params}):\n', f'def {fn}({params}):\n    print("PARAM", {params.replace(", ", ", ")})\n')
        lines = out(inst)[1].split('\n'); check(lines[0] == 'PARAM ' + ' '.join(str(x) for x in f['params']), f'concept s04: parameter = {f["params"]} (argumen dihitung lalu dipasangkan menurut posisi)')
        check(out(p.split('\n\n')[0] + f'\n\nprint({fn}({f["params"][0]}, {f["params"][1]}))\n')[1] == str(f['ret']), f'concept s04: nilai kembali {f["ret"]}')
    # s05: setiap pernyataan dibuktikan
    for v in CONCEPT['s05']['variants']:
        f = v['facts']; p = v['prog']
        check(out(p + 'print(r)\n')[1] == f['r'], f'concept s05: r = {f["r"]} (urutan sisipan)')
        # W12-F03: pengecoh urutan = model abjad yang DIJALANKAN (kunci diurutkan), dan berbeda dari urutan sisipan
        ab = out(p + 'urut = {}\nfor k in sorted(r.keys()):\n    urut[k] = r[k]\nprint(urut)\n')[1]
        check(ab == f['abjad'] and ab != f['r'], f'concept s05: model abjad → {ab} = pengecoh, ≠ urutan sisipan {f["r"]}')
        dtext = [t for t, w, _ in v['multi'] if 'abjad' in t]
        check(len(dtext) == 1 and f'`{ab}`' in dtext[0].replace("\\'", "'"), f'concept s05: teks pengecoh memuat keluaran model abjad {ab}')
        check(out(p + f'print(r["{f["key"]}"])\n')[1] == f['val'], f'concept s05: r["{f["key"]}"] = {f["val"]} dipakai di luar fungsi')
        check(err_of(p.replace('        if k in hasil:\n            hasil[k] += 1\n        else:\n            hasil[k] = 1\n', '        hasil[k] += 1\n')) == 'KeyError', 'concept s05: tanpa if k in d → KeyError')
        check(out(p.replace('    return hasil\n', '') + 'print(r)\n')[1] == 'None', 'concept s05: tanpa return → r = None')
        tags = sorted(t for _, w, t in v['multi'] if w is None); check(tags == ['in-d', 'return', 'urutan'], f'concept s05: tiga pernyataan benar, satu per konsep {tags}')
    # s06 (W12-N11): semua fakta opsi dijalankan; strategi pengetahuan parsial A–C tidak menghasilkan kunci, D menghasilkan kunci
    for x, v in zip('AB', CONCEPT['s06']['variants']):
        p, fx = v['prog'], v['fixed']
        st, o, e = out(p + f'print({v["call"]})\n'); typ = e.strip().splitlines()[-1].split(':')[0]; ln = [int(q) for q in re.findall(r'line (\d+)', e)]
        check(typ == v['err'][0] and v['err'][1] in ln, f'concept s06 v{x}: {v["call"]} → {typ}, baris fungsi {ln} memuat {v["err"][1]} (penelusuran balik di semua opsi benar)')
        body = '        hasil += kata[i]' if 'kata[i]' in p else '        total += data[i]'
        seq = lambda code: [q for q in out(code + v['call'] + '\n')[1].split('\n') if q.isdigit()]   # pemanggilan saja: hanya keluaran print(i)
        words = lambda t: [q.strip(',') for q in t.split() if q.strip(',').isdigit()]
        tr = seq(p.replace(body, '        print(i)\n' + body))
        check(tr == words(v['tr_ok']), f'concept s06 v{x}: print(i) sebelum baris 4 dijalankan → {tr} = teks opsi "{v["tr_ok"]}"')
        a_, b_ = v['model_bad']; mb = seq(p.replace(a_, b_).replace(body, '        print(i)'))
        check(mb == words(v['tr_bad']) and mb != tr, f'concept s06 v{x}: model "range ikut batas akhir, print melewati error" dijalankan → {mb} = "{v["tr_bad"]}" ≠ nyata')
        check(max(int(q) for q in tr) == 3 + 1 and len(eval(v['call'].split('(', 1)[1].rsplit(',', 1)[0])) - 1 == 3, f'concept s06 v{x}: indeks terbesar 3; nilai terakhir yang tercetak 4')
        check(out(fx + f'print({v["call"]})\n')[1] == v['want'].strip('`"'), f'concept s06 v{x}: perbaikan → {v["want"]} (kasus uji dijalankan ulang lulus)')
        wa, wb, got = v['wrong_fix']; r_ = out(p.replace(wa, wb) + f'print({v["call"]})\n')
        check(r_[0] == 'OK' and r_[1] == got.strip('`"') and r_[1] != v['want'].strip('`"'), f'concept s06 v{x}: perbaikan lain tanpa error memberi {got} ≠ {v["want"]} (hilangnya error bukan bukti)')
        check(not W.python_topic_errors(fx, '12') and not W.python_topic_errors(p.replace(wa, wb), '12'), f'concept s06 v{x}: versi benar dan perbaikan salah subset W12')
        tx = {o['id']: o['text'] for o in v['opts']}
        check(all(t.startswith(S06_TB) and t.count('IndexError') == 1 and t.count('baris 4') == 2 for t in tx.values()), f'concept s06 v{x}: semua opsi menyebut jenis error dan baris yang sama (penelusuran balik tidak menentukan kunci)')
        check(sorted(v['tags'].values()) == [(False, False), (False, True), (True, False), (True, True)], f'concept s06 v{x}: 2 × 2 seimbang (setiap nilai P dan R tepat di dua opsi)')
        ln_ = sorted(len(t) for t in tx.values()); k_ = len(tx[v['key']])
        check(ln_[0] < k_ < ln_[-1], f'concept s06 v{x}: panjang kunci {k_} bukan terpendek maupun terpanjang {ln_}')
        # strategi: pilih opsi yang SEMUA pernyataannya sesuai keyakinan; kredit penuh hanya bila satu-satunya pilihan = kunci
        def pick(p_belief, r_belief):
            return [L for L, (p_ok, r_ok) in v['tags'].items() if (p_belief is None or p_ok == p_belief) and (r_belief is None or r_ok == r_belief)]
        A, B, C, D = pick(None, None), pick(False, True), pick(True, False), pick(True, True)
        check(len(A) == 4, f'concept s06 v{x}: model A (hanya penelusuran balik) tidak dapat menyingkirkan satu opsi pun {A}')
        check(len(B) == 1 and B[0] != v['key'], f'concept s06 v{x}: model B (penelusuran balik + perbaikan, print salah) memilih {B} ≠ kunci → 0')
        check(len(C) == 1 and C[0] != v['key'], f'concept s06 v{x}: model C (penelusuran balik + print, tanpa uji ulang) memilih {C} ≠ kunci → 0')
        check(D == [v['key']], f'concept s06 v{x}: model D (ketiga konsep) memilih kunci {D} → 3')
        S06_MODELS[x] = {'A': A, 'B': B, 'C': C, 'D': D, 'key': v['key']}
    check(CONCEPT['s06']['variants'][0]['key'] == 'c' and CONCEPT['s06']['variants'][1]['key'] == 'a', 'concept s06: posisi kunci tetap (c, a)')
