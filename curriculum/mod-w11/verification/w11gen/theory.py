"""Bank soal teori W11: 20 slot × 2 varian. Setiap kunci dan setiap pengecoh bernilai diturunkan dengan menjalankan kode
(CPython desktop) atau model miskonsepsi yang eksplisit (verify_theory)."""
import math, itertools
from collections import Counter
from common import *

T = []
def tv(stem, explanation, **k): return dict(stem=stem, explanation=explanation, **k)

# ============ LO1 perbandingan
T.append(('s01', 1, 'TF-1', 'D1', [
  tv('Apa output `print(7 >= 7)`?', '`7 >= 7` dibaca "7 lebih besar atau sama dengan 7". Pernyataan itu benar, jadi hasilnya `True` (tipe `bool`).',
     expr='7 >= 7', mc=('`True`', [('`False`', '`>=` berarti lebih besar **atau sama dengan**; 7 sama dengan 7'),
        ('`7`', 'Operator perbandingan menghasilkan nilai `bool`, bukan bilangan'), ('Program berhenti dengan SyntaxError', '`>=` adalah operator perbandingan yang sah')], 'a')),
  tv('Apa output `print(9 != 9)`?', '`9 != 9` dibaca "9 tidak sama dengan 9". Pernyataan itu salah, jadi hasilnya `False` (tipe `bool`).',
     expr='9 != 9', mc=('`False`', [('`True`', '`!=` berarti **tidak sama dengan**; 9 sama dengan 9, jadi pernyataannya salah'),
        ('`9`', 'Operator perbandingan menghasilkan nilai `bool`, bukan bilangan'), ('Program berhenti dengan SyntaxError', '`!=` adalah operator perbandingan yang sah')], 'c'))]))
T.append(('s02', 1, 'TF-3', 'D1', [
  tv('Tulis output program berikut persis seperti yang tampil.', '`int` dan `float` dibandingkan menurut **nilainya**: 10 dan 10.0 bernilai sama, jadi `a == b` bernilai `True` dan `a != b` bernilai `False`.',
     code='a = 10\nb = 10.0\nprint(a == b, a != b)\n', answer='True False', normalization=NORM_TXT),
  tv('Tulis output program berikut persis seperti yang tampil.', '`int` dan `float` dibandingkan menurut **nilainya**: 3 dan 3.0 bernilai sama, jadi `p < q` bernilai `False` dan `p <= q` bernilai `True`.',
     code='p = 3\nq = 3.0\nprint(p < q, p <= q)\n', answer='False True', normalization=NORM_TXT)]))
T.append(('s04', 1, 'TF-1', 'D3', [
  tv('Apa output `print("Zebra" < "apel")`?', 'Teks dibandingkan karakter demi karakter menurut **kode karakter**, bukan menurut abjad kamus. Kode `"Z"` adalah 90 dan kode `"a"` adalah 97, jadi `"Zebra" < "apel"` bernilai `True`. Untuk karakter ASCII, semua huruf besar berkode lebih kecil daripada huruf kecil.',
     expr='"Zebra" < "apel"', mc=('`True`', [('`False`, karena huruf Z ada setelah huruf a dalam abjad', 'Python membandingkan kode karakter: `"Z"` (90) lebih kecil daripada `"a"` (97)'),
        ('Program berhenti dengan TypeError', 'Dua teks boleh dibandingkan urutannya; TypeError terjadi bila teks dibandingkan urutannya dengan bilangan'),
        ('`"apel"`', 'Operator perbandingan menghasilkan `bool`, bukan salah satu teks')], 'c'), model_false='"zebra" < "apel"'),
  tv('Apa output `print("10" < "9")`?', 'Keduanya **teks**, jadi dibandingkan karakter demi karakter menurut kode karakter, bukan sebagai bilangan. Karakter pertama `"1"` (kode 49) lebih kecil daripada `"9"` (kode 57), jadi hasilnya `True`.',
     expr='"10" < "9"', mc=('`True`', [('`False`, karena 10 lebih besar daripada 9', 'Nilainya teks; yang dibandingkan karakter `"1"` dan `"9"`, bukan bilangan 10 dan 9'),
        ('Program berhenti dengan TypeError', 'Dua teks boleh dibandingkan urutannya'), ('Program berhenti dengan ValueError', 'Tidak ada konversi teks ke bilangan')], 'a'), model_false='10 < 9')]))
# ============ LO2 logika
T.append(('s05', 2, 'TF-2', 'D1', [
  tv('Di W6, `1 AND 0 = 0`, `1 OR 0 = 1`, dan `NOT 1 = 0`. Pilih **semua** pernyataan Python yang benar.',
     '`and` bernilai `True` hanya bila kedua operand `True`; `or` bernilai `True` bila sedikitnya satu operand `True`; `not` membalik nilai. Sama dengan tabel kebenaran W6 (1 = `True`, 0 = `False`).',
     multi=[('`True and False` bernilai `False`', None), ('`not True` bernilai `True`', '`not` membalik nilai: `not True` bernilai `False`'),
            ('`True or False` bernilai `True`', None), ('`False or False` bernilai `True`', '`or` bernilai `True` hanya bila sedikitnya satu operand `True`'),
            ('`not False` bernilai `True`', None)]),
  tv('Di W6, `0 AND 1 = 0`, `0 OR 1 = 1`, dan `NOT 0 = 1`. Pilih **semua** pernyataan Python yang benar.',
     '`and` bernilai `True` hanya bila kedua operand `True`; `or` bernilai `True` bila sedikitnya satu operand `True`; `not` membalik nilai. Sama dengan tabel kebenaran W6 (1 = `True`, 0 = `False`).',
     multi=[('`False and True` bernilai `True`', '`and` bernilai `True` hanya bila **kedua** operand `True`'), ('`True and True` bernilai `True`', None),
            ('`not True` bernilai `False`', None), ('`False or True` bernilai `True`', None),
            ('`True or True` bernilai `False`', '`or` bernilai `True` bila sedikitnya satu operand `True`, termasuk bila keduanya `True`')])]))
T.append(('s06', 2, 'TF-1', 'D2', [
  tv('Apa output `print(not True and False or True)`?', 'Pengelompokan mengikuti prioritas `not` → `and` → `or` (sama dengan W6): `((not True) and False) or True` = `(False and False) or True` = `False or True` = `True`.',
     expr='not True and False or True', model='(not True) and (False or True)', model2='not (True and False or True)',
     mc=('`True`', [('`False`', 'Itu hasil bila `or` dikelompokkan sebelum `and`, `(not True) and (False or True)`, atau bila `not` dianggap mengenai seluruh ekspresi. Padahal `not` → `and` → `or`'),
        ('Program berhenti dengan SyntaxError', 'Ekspresi sah tanpa kurung; prioritas operator menentukan pengelompokannya'),
        ('Program berhenti dengan TypeError', 'Operator logika boleh dipakai pada nilai `bool`')], 'd')),
  tv('Apa output `print(False and not True or True)`?', 'Pengelompokan mengikuti prioritas `not` → `and` → `or` (sama dengan W6): `(False and (not True)) or True` = `(False and False) or True` = `False or True` = `True`.',
     expr='False and not True or True', model='False and (not True or True)', model2='False and not (True or True)',
     mc=('`True`', [('`False`', 'Itu hasil bila `or` dikelompokkan sebelum `and`, `False and (not True or True)`, atau bila `not` dianggap mengenai `True or True`. Padahal `not` → `and` → `or`'),
        ('Program berhenti dengan SyntaxError', 'Ekspresi sah tanpa kurung; prioritas operator menentukan pengelompokannya'),
        ('Program berhenti dengan TypeError', 'Operator logika boleh dipakai pada nilai `bool`')], 'b'))]))
T.append(('s07', 2, 'TF-1', 'D2', [
  tv('Apa output program berikut?', 'Perbandingan dihitung sebelum operator logika: `not y == 3` berarti `not (y == 3)`. Karena `y == 3` bernilai `False`, `not` membuatnya `True`; `x > 5` juga `True`, jadi hasilnya `True`.',
     code='x = 8\ny = 0\nprint(x > 5 and not y == 3)\n', model='x = 8\ny = 0\nprint(x > 5 and (not y) == 3)\n',
     mc=('`True`', [('`False`', 'Itu hasil bila `not` dikerjakan lebih dulu pada `y`: `(not y) == 3`. Perbandingan `y == 3` dihitung sebelum `not`'),
        ('Program berhenti dengan TypeError karena `not` dipakai pada bilangan', '`not` dipakai pada hasil perbandingan `y == 3`, yaitu nilai `bool`'),
        ('`8 True`', '`print` menerima satu argumen, yaitu hasil seluruh ekspresi logika')], 'a')),
  tv('Apa output program berikut?', 'Perbandingan dihitung sebelum operator logika: `not b == 4` berarti `not (b == 4)`. Karena `b == 4` bernilai `False`, `not` membuatnya `True`. `a > 5` bernilai `False`, dan `False or True` bernilai `True`.',
     code='a = 4\nb = 10\nprint(a > 5 or not b == 4)\n', model='a = 4\nb = 10\nprint(a > 5 or (not b) == 4)\n',
     mc=('`True`', [('`False`', 'Itu hasil bila `not` dikerjakan lebih dulu pada `b`: `(not b) == 4`. Perbandingan `b == 4` dihitung sebelum `not`'),
        ('Program berhenti dengan TypeError karena `not` dipakai pada bilangan', '`not` dipakai pada hasil perbandingan `b == 4`, yaitu nilai `bool`'),
        ('`4 True`', '`print` menerima satu argumen, yaitu hasil seluruh ekspresi logika')], 'c'))]))
T.append(('s08', 2, 'TF-1', 'D3', [
  tv('Variabel `t` berisi teks `"12a"`. Baris mana yang **tidak** menghentikan program dengan error?',
     '`and` menghitung operand kiri lebih dulu. Bila operand kiri `False`, operand kanan **tidak dihitung** (evaluasi hubung-singkat). `t.isdigit()` bernilai `False`, sehingga `int(t)` tidak pernah dijalankan dan keluarannya `False`.',
     pre='t = "12a"\n', mc=('`print(t.isdigit() and int(t) > 5)`', [
        ('`print(int(t) > 5 and t.isdigit())`', '`int(t)` dihitung lebih dulu karena berada di kiri, dan `int("12a")` menghasilkan ValueError'),
        ('`print(t.isdigit() or int(t) > 5)`', '`or` tetap menghitung operand kanan bila operand kiri `False`, sehingga `int("12a")` dijalankan → ValueError'),
        ('`print(int(t) > 5)`', '`int("12a")` menghasilkan ValueError')], 'b')),
  tv('Variabel `b` berisi list `["W11"]` (hasil `split(";")` pada baris tanpa tanda `;`). Baris mana yang **tidak** menghentikan program dengan error?',
     '`and` menghitung operand kiri lebih dulu. Bila operand kiri `False`, operand kanan **tidak dihitung** (evaluasi hubung-singkat). `len(b) == 2` bernilai `False`, sehingga `b[1]` tidak pernah dibaca dan keluarannya `False`.',
     pre='b = ["W11"]\n', mc=('`print(len(b) == 2 and b[1] == "30")`', [
        ('`print(b[1] == "30" and len(b) == 2)`', '`b[1]` dibaca lebih dulu karena berada di kiri; list hanya punya indeks 0 → IndexError'),
        ('`print(b[1] == "30")`', 'List hanya punya indeks 0 → IndexError'),
        ('`print(len(b) == 2 or b[1] == "30")`', '`or` tetap menghitung operand kanan bila operand kiri `False`, sehingga `b[1]` dibaca → IndexError')], 'd'))]))
T.append(('s09', 2, 'TF-2', 'D2', [
  tv('Untuk **setiap** teks `kode`, pilih semua kondisi yang selalu bernilai sama dengan `not ("A" in kode or "B" in kode)`.',
     'Negasi `or` menjadi `and` dari negasi masing-masing (hukum De Morgan): `not (p or q)` sama dengan `not p and not q`. `"A" not in kode` sama dengan `not ("A" in kode)`, dan `not "A" in kode` dibaca `not ("A" in kode)` karena `in` dihitung sebelum `not`.',
     multi=[('`"A" not in kode and "B" not in kode`', None), ('`"A" not in kode or "B" not in kode`', 'Negasi `or` menjadi `and`; dengan `or`, kode `"A"` saja sudah memberi True'),
            ('`not "A" in kode and not "B" in kode`', None), ('`("A" in kode or "B" in kode) == False`', None),
            ('`not "A" in kode or "B" in kode`', '`not` hanya mengenai bagian pertama; kode `"B"` memberi True, padahal kondisi asal False')],
     domain=('kode', ['', 'A', 'B', 'AB', 'BA', 'C', 'xyz', 'a', 'CAB', 'b']), target='not ("A" in kode or "B" in kode)'),
  tv('Untuk **setiap** bilangan bulat `x`, pilih semua kondisi yang selalu bernilai sama dengan `not (x > 3 and x < 8)`.',
     'Negasi `and` menjadi `or` dari negasi masing-masing (hukum De Morgan): `not (p and q)` sama dengan `not p or not q`. Negasi `x > 3` adalah `x <= 3`, dan negasi `x < 8` adalah `x >= 8`. `not x > 3` dibaca `not (x > 3)` karena perbandingan dihitung sebelum `not`.',
     multi=[('`x <= 3 and x >= 8`', 'Negasi `and` menjadi `or`; tidak ada bilangan yang sekaligus ≤ 3 dan ≥ 8, jadi kondisi ini selalu False'),
            ('`x <= 3 or x >= 8`', None), ('`not x > 3 or not x < 8`', None),
            ('`not x > 3 and x < 8`', '`not` hanya mengenai `x > 3`, dan `and` tidak dinegasikan; x = 9 memberi False, padahal kondisi asal True'),
            ('`(x > 3 and x < 8) == False`', None)],
     domain=('x', list(range(-3, 15))), target='not (x > 3 and x < 8)')]))
# ============ LO3 if, if–else, blok
C03A = 'x = int(input())\nif x = 5:\n    print("lima")\nprint("selesai")\n'
C03B = 'stok = int(input())\nprint("cek stok")\nif stok = 0:\n    print("habis")\n'
T.append(('s03', 3, 'TF-1', 'D1', [
  tv('Baris berapa yang membuat program berikut berhenti dengan **SyntaxError** (sebelum ada baris yang dijalankan)?',
     'Di dalam kondisi `if`, perbandingan "sama dengan" ditulis `==`. Tanda `=` adalah pemberian nilai dan tidak boleh dipakai sebagai kondisi, sehingga baris 2 SyntaxError dan program tidak dijalankan sama sekali.',
     code=C03A, invalid=True, err_line=2,
     mc=('Baris 2', [('Baris 1', 'Baris 1 sah. SyntaxError diperiksa sebelum program dijalankan, jadi `input()` belum dipanggil'),
        ('Baris 3', 'Baris 3 sah; kesalahannya ada di kondisi `if`'), ('Tidak ada; program mencetak `lima` lalu `selesai` untuk masukan 5', '`x = 5` adalah pemberian nilai, bukan perbandingan; di dalam `if` harus `==`')], 'b')),
  tv('Baris berapa yang membuat program berikut berhenti dengan **SyntaxError** (sebelum ada baris yang dijalankan)?',
     'Di dalam kondisi `if`, perbandingan "sama dengan" ditulis `==`. Tanda `=` adalah pemberian nilai dan tidak boleh dipakai sebagai kondisi, sehingga baris 3 SyntaxError dan program tidak dijalankan sama sekali (baris 2 pun tidak mencetak).',
     code=C03B, invalid=True, err_line=3,
     mc=('Baris 3', [('Tidak ada; program mencetak `cek stok` lalu `habis` untuk masukan 0', '`stok = 0` adalah pemberian nilai, bukan perbandingan; di dalam `if` harus `==`'),
        ('Baris 1', 'Baris 1 sah. SyntaxError diperiksa sebelum program dijalankan, jadi `input()` belum dipanggil'),
        ('Baris 2', 'Baris 2 sah; kesalahannya ada di kondisi `if`')], 'd'))]))
T.append(('s10', 3, 'TF-1', 'D1', [
  tv('Program berikut dijalankan dengan masukan `30`. Apa outputnya (baris dipisah ` / `)?', '`30 > 30` bernilai `False` (lebih besar, tidak termasuk sama dengan), jadi cabang `else` dijalankan. `print("selesai")` tidak menjorok, jadi berada di luar if–else dan selalu dijalankan.',
     code='suhu = int(input())\nif suhu > 30:\n    print("panas")\nelse:\n    print("sejuk")\nprint("selesai")\n', stdin=['30'],
     mc=('`sejuk / selesai`', [('`panas / selesai`', '`>` tidak mencakup sama dengan; `30 > 30` bernilai False'),
        ('`sejuk`', '`print("selesai")` tidak menjorok, jadi di luar if–else dan selalu dijalankan'),
        ('`panas / sejuk / selesai`', 'if–else menjalankan **tepat satu** cabang')], 'c')),
  tv('Program berikut dijalankan dengan masukan `17`. Apa outputnya (baris dipisah ` / `)?', '`17 >= 17` bernilai `True` (`>=` mencakup sama dengan), jadi cabang `if` dijalankan dan cabang `else` dilewati. `print("cek selesai")` tidak menjorok, jadi berada di luar if–else dan selalu dijalankan.',
     code='umur = int(input())\nif umur >= 17:\n    print("boleh")\nelse:\n    print("belum")\nprint("cek selesai")\n', stdin=['17'],
     mc=('`boleh / cek selesai`', [('`belum / cek selesai`', '`>=` mencakup sama dengan; `17 >= 17` bernilai True'),
        ('`boleh`', '`print("cek selesai")` tidak menjorok, jadi di luar if–else dan selalu dijalankan'),
        ('`boleh / belum / cek selesai`', 'if–else menjalankan **tepat satu** cabang')], 'a'))]))
T.append(('s12', 3, 'TF-4', 'D1', [
  tv('Telusuri program berikut dengan masukan `7`. Apa outputnya (baris dipisah ` / `)?', 'Kedua baris yang menjorok di bawah `if` membentuk **satu blok**. Karena `7 < 5` bernilai `False`, seluruh blok dilewati. `print("cek selesai")` tidak menjorok, jadi selalu dijalankan.',
     code='stok = int(input())\nif stok < 5:\n    print("pesan ulang")\n    print("stok menipis")\nprint("cek selesai")\n', stdin=['7'],
     mc=('`cek selesai`', [('`pesan ulang / stok menipis / cek selesai`', '`7 < 5` bernilai False, jadi blok if dilewati'),
        ('`stok menipis / cek selesai`', 'Semua baris yang menjorok sama di bawah `if` adalah satu blok; dilewati bersama'),
        ('Tidak ada output', '`print("cek selesai")` tidak menjorok, jadi di luar blok if dan selalu dijalankan')], 'd')),
  tv('Telusuri program berikut dengan masukan `90`. Apa outputnya (baris dipisah ` / `)?', 'Kedua baris yang menjorok di bawah `if` membentuk **satu blok**. Karena `90 >= 100` bernilai `False`, seluruh blok dilewati. `print("terima kasih")` tidak menjorok, jadi selalu dijalankan.',
     code='poin = int(input())\nif poin >= 100:\n    print("hadiah")\n    print("poin dikurangi 100")\nprint("terima kasih")\n', stdin=['90'],
     mc=('`terima kasih`', [('`hadiah / poin dikurangi 100 / terima kasih`', '`90 >= 100` bernilai False, jadi blok if dilewati'),
        ('`poin dikurangi 100 / terima kasih`', 'Semua baris yang menjorok sama di bawah `if` adalah satu blok; dilewati bersama'),
        ('Tidak ada output', '`print("terima kasih")` tidak menjorok, jadi di luar blok if dan selalu dijalankan')], 'b'))]))
# ============ LO4 if–elif–else
C11A = 'n = int(input())\nif n >= 85:\n    print("A")\nelif n >= 70:\n    print("B")\nelif n >= 50:\n    print("C")\nprint("selesai")\n'
C11B = 's = int(input())\nif s < 20:\n    print("dingin")\nelif s < 30:\n    print("sejuk")\nelif s < 40:\n    print("hangat")\nprint("cek")\n'
T.append(('s11', 4, 'TF-5', 'D2', [
  tv('Program berikut dijalankan dengan masukan `72`. Urutkan langkah yang dikerjakan Python dari pertama sampai terakhir.',
     'Python memeriksa kondisi dari atas. `72 >= 85` False, lalu `72 >= 70` True, sehingga `B` dicetak. Kondisi `elif` sesudahnya tidak dihitung lagi, lalu program lanjut ke baris setelah seluruh struktur.',
     code=C11A, stdin=['72'], order=('B\nselesai', 3),
     items=['Menghitung `n >= 85` → `False`', 'Menghitung `n >= 70` → `True`', 'Mencetak `B`', 'Mencetak `selesai` (kondisi `n >= 50` tidak dihitung)'], display=['C', 'A', 'D', 'B']),
  tv('Program berikut dijalankan dengan masukan `25`. Urutkan langkah yang dikerjakan Python dari pertama sampai terakhir.',
     'Python memeriksa kondisi dari atas. `25 < 20` False, lalu `25 < 30` True, sehingga `sejuk` dicetak. Kondisi `elif` sesudahnya tidak dihitung lagi, lalu program lanjut ke baris setelah seluruh struktur.',
     code=C11B, stdin=['25'], order=('sejuk\ncek', 3),
     items=['Menghitung `s < 20` → `False`', 'Menghitung `s < 30` → `True`', 'Mencetak `sejuk`', 'Mencetak `cek` (kondisi `s < 40` tidak dihitung)'], display=['B', 'D', 'A', 'C'])]))
T.append(('s13', 4, 'TF-1', 'D2', [
  tv('Program berikut dijalankan dengan masukan `75`. Apa outputnya?', '`75 >= 85` False; `75 >= 75` True (`>=` mencakup sama dengan), jadi `B` dicetak dan cabang lain dilewati.',
     code='n = int(input())\nif n >= 85:\n    print("A")\nelif n >= 75:\n    print("B")\nelif n >= 60:\n    print("C")\nelse:\n    print("D")\n', stdin=['75'],
     mc=('`B`', [('`C`', '`75 >= 75` bernilai True: `>=` mencakup sama dengan'), ('`A`', '`75 >= 85` bernilai False'),
        ('`B` lalu `C`', 'Hanya cabang pertama yang kondisinya True yang dijalankan')], 'a')),
  tv('Program berikut dijalankan dengan masukan `70`. Apa outputnya?', '`70 > 90` False; `70 > 70` juga False (`>` tidak mencakup sama dengan), jadi cabang `else` dijalankan dan `cukup` dicetak.',
     code='n = int(input())\nif n > 90:\n    print("sangat baik")\nelif n > 70:\n    print("baik")\nelse:\n    print("cukup")\n', stdin=['70'],
     mc=('`cukup`', [('`baik`', '`70 > 70` bernilai False: `>` tidak mencakup sama dengan'), ('`sangat baik`', '`70 > 90` bernilai False'),
        ('`baik` lalu `cukup`', 'Hanya satu cabang yang dijalankan; `else` hanya bila semua kondisi False')], 'd'))]))
C14A = 'n = int(input())\nif n >= 60:\n    print("C")\nelif n >= 75:\n    print("B")\nelif n >= 85:\n    print("A")\nelse:\n    print("D")\nprint("selesai")\n'
C14B = 's = int(input())\nif s < 40:\n    print("dingin")\nelif s < 25:\n    print("sangat dingin")\nelse:\n    print("hangat")\nprint("cek")\n'
T.append(('s14', 4, 'TF-4', 'D3', [
  tv('Telusuri program berikut dengan masukan `90`. Apa outputnya (baris dipisah ` / `)?', 'Python tidak mencari kondisi yang "paling cocok". Kondisi diperiksa dari atas, dan `90 >= 60` sudah True, jadi `C` dicetak dan kedua `elif` dilewati. Urutan kondisi yang salah membuat cabang `B` dan `A` tidak pernah tercapai.',
     code=C14A, stdin=['90'],
     mc=('`C / selesai`', [('`A / selesai`', 'Python tidak memilih kondisi yang paling cocok; cabang pertama yang True (`90 >= 60`) yang dijalankan'),
        ('`C / B / A / selesai`', 'Setelah satu cabang dijalankan, `elif` berikutnya dilewati'), ('`A`', 'Yang dijalankan cabang pertama yang True, dan `print("selesai")` selalu dijalankan')], 'b')),
  tv('Telusuri program berikut dengan masukan `20`. Apa outputnya (baris dipisah ` / `)?', 'Kondisi diperiksa dari atas, dan `20 < 40` sudah True, jadi `dingin` dicetak dan `elif` dilewati. Urutan kondisi yang salah membuat cabang `sangat dingin` tidak pernah tercapai.',
     code=C14B, stdin=['20'],
     mc=('`dingin / cek`', [('`sangat dingin / cek`', 'Python tidak memilih kondisi yang paling cocok; cabang pertama yang True (`20 < 40`) yang dijalankan'),
        ('`dingin / sangat dingin / cek`', 'Setelah satu cabang dijalankan, `elif` berikutnya dilewati'), ('`hangat / cek`', '`else` hanya dijalankan bila semua kondisi False')], 'c'))]))
T.append(('s15', 4, 'TF-3', 'D1', [
  tv('Program berikut dijalankan dengan masukan ` b ` (huruf b dengan spasi di kiri dan kanan). Tulis outputnya persis seperti yang tampil.',
     'Masukan diubah menjadi `"B"` oleh `strip()` dan `upper()`. `"B" == "A"` False, `"B" == "B"` True, jadi cabang `elif` dijalankan.',
     code='kode = input().strip().upper()\nif kode == "A":\n    print("Aula")\nelif kode == "B":\n    print("Bengkel")\nelse:\n    print("ruang tidak dikenal")\n', stdin=[' b '], answer='Bengkel', normalization=NORM_TXT),
  tv('Program berikut dijalankan dengan masukan ` r` (huruf r dengan spasi di kiri). Tulis outputnya persis seperti yang tampil.',
     'Masukan diubah menjadi `"R"` oleh `strip()` dan `upper()`. `"R" == "S"` False, `"R" == "R"` True, jadi cabang `elif` dijalankan.',
     code='hari = input().strip().upper()\nif hari == "S":\n    print("Senin")\nelif hari == "R":\n    print("Rabu")\nelse:\n    print("libur")\n', stdin=[' r'], answer='Rabu', normalization=NORM_TXT)]))
T.append(('s16', 4, 'TF-2', 'D2', [
  tv('`n` adalah bilangan bulat 0–100. Pilih **semua** kondisi yang bernilai `True` **tepat** untuk n = 75 sampai 84 (dan `False` untuk nilai lain).',
     '75 sampai 84 berarti n ≥ 75 **dan** n ≤ 84 (sama dengan n < 85). Perbandingan berantai `75 <= n <= 84` berarti `75 <= n and n <= 84`. Negasi "di luar rentang" juga tepat.',
     multi=[('`n >= 75 and n < 85`', None), ('`75 <= n <= 84`', None), ('`n > 75 and n < 84`', '`>` dan `<` tidak mencakup 75 dan 84'),
            ('`n >= 75 or n <= 84`', 'Dengan `or`, setiap n bernilai True (setiap bilangan ≥ 75 atau ≤ 84)'), ('`not (n < 75 or n > 84)`', None)],
     domain=('n', list(range(0, 101))), target='n >= 75 and n <= 84'),
  tv('`n` adalah bilangan bulat 0–100. Pilih **semua** kondisi yang bernilai `True` **tepat** untuk n = 60 sampai 74 (dan `False` untuk nilai lain).',
     '60 sampai 74 berarti n ≥ 60 **dan** n ≤ 74 (sama dengan n < 75). Perbandingan berantai `60 <= n < 75` berarti `60 <= n and n < 75`. Negasi "di luar rentang" juga tepat.',
     multi=[('`n >= 60 or n < 75`', 'Dengan `or`, setiap n bernilai True (setiap bilangan ≥ 60 atau < 75)'), ('`60 <= n < 75`', None),
            ('`n >= 60 and n <= 74`', None), ('`n > 60 and n < 74`', '`>` dan `<` tidak mencakup 60 dan 74'), ('`not (n < 60 or n >= 75)`', None)],
     domain=('n', list(range(0, 101))), target='n >= 60 and n <= 74')]))
# ============ LO5 bersarang
C17A = ('umur = int(input())\nkartu = input().strip()\nif umur >= 17:\n    if kartu == "ada":\n        print("boleh masuk")\n    else:\n        print("bawa kartu pelajar")\n'
        'else:\n    print("belum cukup umur")\nprint("selesai")\n')
C17B = ('sandi = input().strip()\naktif = input().strip()\nif sandi == "rahasia":\n    if aktif == "ya":\n        print("masuk")\n    else:\n        print("akun nonaktif")\n'
        'else:\n    print("sandi salah")\nprint("selesai")\n')
T.append(('s17', 5, 'TF-4', 'D2', [
  tv('Telusuri program berikut dengan masukan `18` lalu `lupa`. Apa outputnya (baris dipisah ` / `)?', '`18 >= 17` True, jadi `if` dalam diperiksa. `"lupa" == "ada"` False, jadi `else` **dalam** (yang sejajar dengan `if kartu == "ada"`) dijalankan. `else` terakhir sejajar dengan `if umur >= 17` dan dilewati.',
     code=C17A, stdin=['18', 'lupa'],
     mc=('`bawa kartu pelajar / selesai`', [('`belum cukup umur / selesai`', '`else` terakhir sejajar dengan `if umur >= 17`, jadi hanya untuk umur di bawah 17'),
        ('`boleh masuk / selesai`', '`"lupa" == "ada"` bernilai False'), ('`bawa kartu pelajar / belum cukup umur / selesai`', 'Kondisi luar True, jadi `else` luar dilewati')], 'c')),
  tv('Telusuri program berikut dengan masukan `rahasia` lalu `tidak`. Apa outputnya (baris dipisah ` / `)?', '`"rahasia" == "rahasia"` True, jadi `if` dalam diperiksa. `"tidak" == "ya"` False, jadi `else` **dalam** (yang sejajar dengan `if aktif == "ya"`) dijalankan. `else` terakhir sejajar dengan `if sandi == "rahasia"` dan dilewati.',
     code=C17B, stdin=['rahasia', 'tidak'],
     mc=('`akun nonaktif / selesai`', [('`sandi salah / selesai`', '`else` terakhir sejajar dengan `if sandi == "rahasia"`, jadi hanya untuk sandi yang berbeda'),
        ('`masuk / selesai`', '`"tidak" == "ya"` bernilai False'), ('`akun nonaktif / sandi salah / selesai`', 'Kondisi luar True, jadi `else` luar dilewati')], 'a'))]))
C18A = 'if member == "ya":\n    if total >= 100000:\n        print("diskon")\n'
C18B = 'if hadir >= 80:\n    if tugas == "lengkap":\n        print("boleh ujian")\n'
T.append(('s18', 5, 'TF-1', 'D1', [
  tv('Kondisi tunggal mana yang, bila dipakai sebagai `if kondisi: print("diskon")`, mencetak pada keadaan yang **sama persis** dengan kode bersarang berikut?',
     '`if` dalam hanya diperiksa bila kondisi luar True, jadi `diskon` dicetak hanya bila **kedua** kondisi True: sama dengan `and`.',
     code=C18A, nested=(('member', ['ya', 'tidak', '']), ('total', [0, 99999, 100000, 250000]), 'diskon'),
     mc=('`member == "ya" and total >= 100000`', [('`member == "ya" or total >= 100000`', 'Dengan `or`, total besar tanpa member juga mencetak; kode bersarang tidak'),
        ('`member == "ya" and total > 100000`', 'Kode bersarang memakai `>=`; total tepat 100000 juga mencetak'),
        ('`not member == "ya" and total >= 100000`', '`not` membalik syarat member')], 'd')),
  tv('Kondisi tunggal mana yang, bila dipakai sebagai `if kondisi: print("boleh ujian")`, mencetak pada keadaan yang **sama persis** dengan kode bersarang berikut?',
     '`if` dalam hanya diperiksa bila kondisi luar True, jadi `boleh ujian` dicetak hanya bila **kedua** kondisi True: sama dengan `and`.',
     code=C18B, nested=(('hadir', [0, 79, 80, 100]), ('tugas', ['lengkap', 'belum', '']), 'boleh ujian'),
     mc=('`hadir >= 80 and tugas == "lengkap"`', [('`hadir >= 80 or tugas == "lengkap"`', 'Dengan `or`, tugas lengkap tanpa kehadiran cukup juga mencetak; kode bersarang tidak'),
        ('`hadir > 80 and tugas == "lengkap"`', 'Kode bersarang memakai `>=`; kehadiran tepat 80 juga mencetak'),
        ('`hadir >= 80 and not tugas == "lengkap"`', '`not` membalik syarat tugas')], 'b'))]))
# ============ LO6 validasi
# W11-F05 (TPL-17 2.0): panjang diperiksa sebelum int(); `or` berhenti bila operand kiri True, jadi int() tidak dijalankan untuk teks digit yang terlalu panjang
C19A = ('teks = input().strip()\nif not teks.isdigit():\n    print("isi dengan angka")\nelif len(teks) > 3 or int(teks) > 120:\n    print("umur tidak wajar")\n'
        'else:\n    print("umur dicatat", int(teks))\n')
C19B = ('teks = input().strip()\nif not teks.isdigit():\n    print("isi dengan angka")\nelif len(teks) > 3 or int(teks) == 0:\n    print("jumlah tidak wajar")\n'
        'else:\n    print("dipesan", int(teks))\n')
T.append(('s19', 6, 'TF-1', 'D3', [
  tv('Untuk masukan mana (karakter ASCII) program berikut mencetak `isi dengan angka`?',
     '`isdigit()` bernilai True hanya bila teks (setelah `strip()`) tidak kosong dan semua karakternya digit 0–9 (untuk ASCII). Tanda `-` bukan digit, jadi `"-5"` ditolak **sebelum** `int()` dijalankan. `"150"` lolos `isdigit()` dan panjangnya 3 karakter, lalu ditolak karena `int(teks) > 120`. Teks digit yang lebih dari 3 karakter ditolak oleh `len(teks) > 3` tanpa menjalankan `int()`, karena `or` berhenti bila operand kirinya True.',
     code=C19A, target='isi dengan angka',
     mc=('`"-5"`', [('`"150"`', 'Semua karakternya digit, jadi lolos `isdigit()`; `int("150") > 120`, sehingga program mencetak `umur tidak wajar`'),
        ('`" 7 "` (dengan spasi)', '`strip()` membuang spasi tepi; `"7"` lolos semua pemeriksaan dan dicetak `umur dicatat 7`'),
        ('`"0"`', '`"0"` adalah digit; program mencetak `umur dicatat 0`')], 'a')),
  tv('Untuk masukan mana (karakter ASCII) program berikut mencetak `isi dengan angka`?',
     '`isdigit()` bernilai True hanya bila teks (setelah `strip()`) tidak kosong dan semua karakternya digit 0–9 (untuk ASCII). Titik bukan digit, jadi `"12.0"` ditolak **sebelum** `int()` dijalankan. `"0"` lolos `isdigit()` dan panjangnya 1 karakter, lalu ditolak karena `int(teks) == 0`. Teks digit yang lebih dari 3 karakter ditolak oleh `len(teks) > 3` tanpa menjalankan `int()`, karena `or` berhenti bila operand kirinya True.',
     code=C19B, target='isi dengan angka',
     mc=('`"12.0"`', [('`"0"`', 'Semua karakternya digit, jadi lolos `isdigit()`; program mencetak `jumlah tidak wajar`'),
        ('`" 12 "` (dengan spasi)', '`strip()` membuang spasi tepi; `"12"` lolos semua pemeriksaan dan dicetak `dipesan 12`'),
        ('`"012"`', 'Semua karakternya digit dan panjangnya 3; `int("012")` bernilai 12 dan dicetak `dipesan 12`')], 'c'))]))
T.append(('s20', 6, 'TF-3', 'D2', [
  tv('Program berikut dijalankan dengan masukan `W09` lalu `15`. Tulis outputnya persis seperti yang tampil.',
     '`"W09" in rekap` bernilai True, jadi nilai lama ditambah: 30 + 15 = 45. Kunci yang sudah ada tetap di posisinya (urutan sisipan).',
     code='rekap = {"W09": 30, "W10": 20}\nmodul = input().strip()\nmenit = int(input())\nif modul in rekap:\n    rekap[modul] = rekap[modul] + menit\nelse:\n    rekap[modul] = menit\nprint(rekap)\n',
     stdin=['W09', '15'], answer="{'W09': 45, 'W10': 20}", normalization=NORM_TXT),
  tv('Program berikut dijalankan dengan masukan `pena` lalu `3`. Tulis outputnya persis seperti yang tampil.',
     '`"pena" in stok` bernilai True, jadi nilai lama ditambah: 5 + 3 = 8. Kunci yang sudah ada tetap di posisinya (urutan sisipan).',
     code='stok = {"buku": 2, "pena": 5}\nbarang = input().strip()\njumlah = int(input())\nif barang in stok:\n    stok[barang] = stok[barang] + jumlah\nelse:\n    stok[barang] = jumlah\nprint(stok)\n',
     stdin=['pena', '3'], answer="{'buku': 2, 'pena': 8}", normalization=NORM_TXT)]))
T.sort(key=lambda t: t[0])

VERSION = {'s19': '2.0'}   # TPL-17 mayor: kode stem s19 berubah (W11-F05); item_id tetap (XI-6)

def build_theory():
    slots, S = [], 0
    for sid, lo, fmt, dif, vs in T:
        variants = []
        for x, v in zip('AB', vs):
            d = {'item_id': f'item-w11-t-{sid}-{x.lower()}', 'variant_id': f'mod-w11.theory.{sid}.v{x}', 'item_version': VERSION.get(sid, '1.0'), 'stem': v['stem']}
            if 'code' in v:
                d['code'] = v['code']
                if v.get('invalid'):
                    d['code_intentionally_invalid'] = True
                else:
                    check(not W.python_topic_errors(v['code'], '11'), f'{sid} v{x}: kode subset W11 (KA-01) {W.python_topic_errors(v["code"], "11")}')
            if 'stdin' in v: d['input_lines'] = v['stdin']
            if 'mc' in v:
                c, ds, key = v['mc']; opts, dr = mc(c, ds, key)
                d['options'] = opts; d['key'] = key; d['scoring_note'] = TPB; d['distractor_rationale'] = dr
            elif 'multi' in v:
                d['options'] = [{'id': L, 'text': t} for L, (t, _) in zip('abcde', v['multi'])]
                d['key'] = [L for L, (t, why) in zip('abcde', v['multi']) if why is None]
                d['scoring_note'] = TPB; d['distractor_rationale'] = {L: why for L, (t, why) in zip('abcde', v['multi']) if why}
            elif 'answer' in v:
                d['accepted_answers'] = [v['answer']]; d['normalization'] = v['normalization']; d['scoring_note'] = TPB
            elif 'items' in v:
                d['items'] = [{'id': L, 'text': t} for L, t in zip('ABCD', v['items'])]
                d['display_order'] = v['display']; d['accepted_sequences'] = [['A', 'B', 'C', 'D']]; d['scoring_note'] = TPB
            d['explanation'] = v['explanation']
            variants.append(d)
        doc = {'slot_id': f'mod-w11.theory.{sid}', 'competency': COMP[lo], 'format': fmt, 'difficulty': dif, 'max_points': PTS[dif],
               'estimated_seconds': BASE[fmt] + EXTRA[dif], 'content_version': VERSION.get(sid, '1.0'), 'feedback_stage': FB, 'variants': variants}
        dump(f'theory/items/{sid}.yaml', doc, '# W11 — bank soal teori (kunci jawaban; tidak ditampilkan sebelum dinilai)')
        slots.append({'slot': sid, 'competency': COMP[lo], 'format': fmt, 'difficulty': dif, 'points': PTS[dif], 'estimated_seconds': BASE[fmt] + EXTRA[dif]})
        S += BASE[fmt] + EXTRA[dif]
    buf = math.ceil(S * 11 / 10); std = max(10, math.ceil(buf / 60) + 2)
    bp = {'module_id': 'mod-w11', 'component': 'mod-w11.theory', 'content_version': '1.0', 'slot_count': 20,
          'difficulty_counts': dict(sorted(Counter(s['difficulty'] for s in slots).items())),
          'format_counts': dict(sorted(Counter(s['format'] for s in slots).items())),
          'competency_counts': {COMP[i]: sum(1 for s in slots if s['competency'] == COMP[i]) for i in range(1, 7)},
          'max_points': sum(s['points'] for s in slots),
          'duration': {'S_seconds': S, 'S_buffer_seconds': buf, 'standard_minutes': std, 'accessibility_TA_B_minutes': math.ceil(std * 3 / 2),
                       'scheduled_feedback_review_minutes': 45 - std, 'U_allocation_minutes': 45},
          'option_order_policy': 'Urutan opsi ditulis tetap oleh penyusun (tanpa pengacakan); posisi kunci diseimbangkan di seluruh bank (generator menempatkan kunci pada huruf sasaran)',
          'code_policy': 'Kode di field `code` hanya memakai subset W9–W11 (KA-01); input contoh di `input_lines`, satu nilai per baris (KA-02.1). Kode yang sengaja salah ditandai `code_intentionally_invalid: true` (s03)',
          'slots': slots}
    check(bp['difficulty_counts'] == {'D1': 8, 'D2': 8, 'D3': 4} and bp['max_points'] == 56 and std == 33, f'blueprint 8/8/4, 56, 33 menit ({bp["difficulty_counts"]}, S={S}, {std})')
    check(all(v >= 2 for v in bp['competency_counts'].values()), 'setiap kompetensi ≥ 2 slot (TQ-B)')
    dump('theory/blueprint.yaml', bp, '# W11 — blueprint ujian teori (OP-5, D-26)')
    return bp

def spec_of(sid):
    return [t for t in T if t[0] == sid][0][4]

def verify_theory():
    """HITUNG: setiap kunci dan setiap pengecoh bernilai diturunkan dengan menjalankan kode di CPython desktop."""
    def V(sid): return load(f'theory/items/{sid}.yaml')['variants']
    def opt(v, k): return next(o['text'] for o in v['options'] if o['id'] == k)
    def others(v): return [o for o in v['options'] if o['id'] != v['key']]
    # s01, s04, s06: ekspresi tunggal → kunci = keluaran CPython; pengecoh bernilai ≠ keluaran
    for sid in ('s01', 's04', 's06'):
        for sp, v in zip(spec_of(sid), V(sid)):
            got = ev(sp['expr']); check(unq(opt(v, v['key'])) == got, f'{sid} {v["variant_id"][-2:]}: kunci {opt(v, v["key"])} = CPython {got}')
            for o in others(v): check(unq(o['text']).split(',')[0].strip('`') != got, f'{sid} {v["variant_id"][-2:]}: pengecoh {o["id"]} ≠ keluaran')
            check(err_of(f'print({sp["expr"]})\n') is None, f'{sid} {v["variant_id"][-2:]}: tidak ada error (pengecoh SyntaxError/TypeError/ValueError salah)')
            if 'model' in sp: check(ev(sp['model']) != got and f'`{ev(sp["model"])}`' in [o['text'] for o in others(v)], f'{sid} {v["variant_id"][-2:]}: model miskonsepsi {sp["model"]} = pengecoh')
            if 'model2' in sp: check(ev(sp['model2']) != got and f'`{ev(sp["model2"])}`' in [o['text'] for o in others(v)], f'{sid} {v["variant_id"][-2:]}: model miskonsepsi kedua {sp["model2"]} = pengecoh')
    check(err_of('print(5 < "5")\n') == 'TypeError' and ev('5 == "5"') == 'False', 's04 rasional: urutan bilangan vs teks TypeError; == bilangan vs teks False')
    check(ev('ord("Z"), ord("a"), ord("1"), ord("9")') == '90 97 49 57', 's04 penjelasan: kode karakter Z=90, a=97, 1=49, 9=57')
    for sp, v in zip(spec_of('s04'), V('s04')): check(ev(sp['model_false']) == 'False', f's04: model "abjad/bilangan" {sp["model_false"]} memberi False (pengecoh)')
    # s02, s15, s20: TF-3 keluaran = jawaban
    for sid in ('s02', 's15', 's20'):
        for v in V(sid):
            st, o, e = out(v['code'], v.get('input_lines', []))
            check(st == 'OK' and o == v['accepted_answers'][0], f'{sid} {v["variant_id"][-2:]}: keluaran CPython {o!r} = kunci {v["accepted_answers"][0]!r}')
    # s05: setiap pernyataan "`expr` bernilai `val`" dievaluasi
    for v in V('s05'):
        truth = []
        for o in v['options']:
            e, val = re.fullmatch(r'`(.+?)` bernilai `(.+?)`', o['text']).groups(); truth.append(ev(e) == val)
        check(sorted(L for L, t in zip('abcde', truth) if t) == sorted(v['key']), f's05 {v["variant_id"][-2:]}: pernyataan benar (CPython) = kunci {v["key"]}')
    # s07: kunci = keluaran; pengecoh False = model `not` dikerjakan lebih dulu
    for sp, v in zip(spec_of('s07'), V('s07')):
        got = out(v['code'])[1]; check(unq(opt(v, v['key'])) == got, f's07 {v["variant_id"][-2:]}: kunci = {got}')
        mo = out(sp['model'])[1]; check(mo != got and f'`{mo}`' in [o['text'] for o in others(v)], f's07 {v["variant_id"][-2:]}: model (not y) == 3 → {mo} = pengecoh')
    # s08: hanya opsi kunci yang tidak error; jenis error pengecoh sesuai rasional
    for sp, v in zip(spec_of('s08'), V('s08')):
        res = {o['id']: err_of(sp['pre'] + unq(o['text']) + '\n') for o in v['options']}
        check([k for k, r in res.items() if r is None] == [v['key']], f's08 {v["variant_id"][-2:]}: hanya kunci tanpa error {res}')
        want = 'ValueError' if 'int(' in sp['pre'] + v['stem'] or '12a' in sp['pre'] else 'IndexError'
        check(all(r == want for k, r in res.items() if k != v['key']), f's08 {v["variant_id"][-2:]}: pengecoh → {want}')
        check(out(sp['pre'] + unq(opt(v, v['key'])) + '\n')[1] == 'False', f's08 {v["variant_id"][-2:]}: kunci mencetak False')
    # s09, s16: kesetaraan logika diperiksa menyeluruh pada domain
    for sid in ('s09', 's16'):
        for sp, v in zip(spec_of(sid), V(sid)):
            var, dom = sp['domain']; tgt = sp['target']; ok = []
            for o in v['options']:
                e = unq(o['text'])
                same = all(ev(f'({e}) == ({tgt})', pre=f'{var} = {val!r}\n') == 'True' for val in dom)
                ok.append(same)
            check(sorted(L for L, t in zip('abcde', ok) if t) == sorted(v['key']), f'{sid} {v["variant_id"][-2:]}: opsi setara (menyeluruh, {len(dom)} nilai) = kunci {v["key"]}')
    # s03: SyntaxError di baris kunci; tidak ada keluaran (program tidak dijalankan)
    for sp, v in zip(spec_of('s03'), V('s03')):
        ln = err_line(v['code']); check(ln == sp['err_line'] and unq(opt(v, v['key'])) == f'Baris {ln}', f's03 {v["variant_id"][-2:]}: SyntaxError baris {ln}')
        st, o, e = out(v['code'], ['5']); check(st == 'FAIL_ERROR' and o == '' and 'SyntaxError' in e, f's03 {v["variant_id"][-2:]}: tidak ada keluaran sebelum SyntaxError')
        fixed = v['code'].replace(' = 5:', ' == 5:').replace(' = 0:', ' == 0:'); check(err_line(fixed) is None, f's03 {v["variant_id"][-2:]}: dengan == program sah')
    # s10, s12, s13, s14, s17: TF-1/TF-4 penelusuran → kunci = keluaran (baris dipisah ' / '); pengecoh ≠ keluaran
    for sid in ('s10', 's12', 's13', 's14', 's17'):
        for v in V(sid):
            o = out(v['code'], v['input_lines'])[1]
            shown = oneline(o) if sid != 's13' else o
            check(unq(opt(v, v['key'])) == shown, f'{sid} {v["variant_id"][-2:]}: kunci = keluaran {shown!r}')
            for x in others(v): check(unq(x['text']) != shown, f'{sid} {v["variant_id"][-2:]}: pengecoh {x["id"]} ≠ keluaran')
    # s10/s13 model batas: dengan operator lawan (>= ↔ >) keluaran = pengecoh pertama
    for sid, a, b in (('s10', '> 30', '>= 30'), ('s13', '>= 75', '> 75')):
        v = V(sid)[0]; o2 = out(v['code'].replace(a, b), v['input_lines'])[1]
        check(any(unq(x['text']) == (oneline(o2) if sid == 's10' else o2) for x in others(v)), f'{sid} vA: model operator batas tertukar = pengecoh')
    # s11: TF-5 urutan; kondisi elif ketiga tidak dihitung (diganti pembagian dengan nol tetap tanpa error)
    for sp, v in zip(spec_of('s11'), V('s11')):
        o = out(v['code'], v['input_lines'])[1]; check(o == sp['order'][0], f's11 {v["variant_id"][-2:]}: keluaran {o!r}')
        third = 'n >= 50' if 'n >= 50' in v['code'] else 's < 40'
        poisoned = v['code'].replace(third, '1 // 0 > 0')
        check(out(poisoned, v['input_lines'])[0] == 'OK', f's11 {v["variant_id"][-2:]}: kondisi {third} tidak dihitung (1 // 0 tidak dijalankan)')
        ctl = '10' if 'n >= 50' in v['code'] else '35'
        check(err_of(poisoned, [ctl]) == 'ZeroDivisionError', f's11 {v["variant_id"][-2:]}: kontrol — dengan masukan {ctl} kondisi ketiga dihitung (bukti bahwa penggantian itu efektif)')
    # s18: kode bersarang dan setiap opsi dibandingkan menyeluruh pada domain
    for sp, v in zip(spec_of('s18'), V('s18')):
        (n1, d1), (n2, d2), word = sp['nested']; good = []
        for o in v['options']:
            cond = unq(o['text']); same = True
            for a, b in itertools.product(d1, d2):
                pre = f'{n1} = {a!r}\n{n2} = {b!r}\n'
                same &= out(pre + v['code'])[1] == out(pre + f'if {cond}:\n    print("{word}")\n')[1]
            good.append(same)
        check([L for L, g in zip('abcd', good) if g] == [v['key']], f's18 {v["variant_id"][-2:]}: hanya kunci setara dengan kode bersarang ({len(d1) * len(d2)} kombinasi)')
    # s19: setiap opsi masukan dijalankan
    for sp, v in zip(spec_of('s19'), V('s19')):
        hits = []
        for o in v['options']:
            raw = re.match(r'`"(.*?)"`', o['text']).group(1)
            hits.append(out(v['code'], [raw])[1] == sp['target'])
            check(err_of(v['code'], [raw]) is None, f's19 {v["variant_id"][-2:]}: masukan {raw!r} tanpa error (validasi sebelum int)')
        check([L for L, h in zip('abcd', hits) if h] == [v['key']], f's19 {v["variant_id"][-2:]}: hanya masukan kunci mencetak {sp["target"]!r}')
        # W11-F05: batas panjang; program tanpa len gagal ValueError pada digit panjang
        vx = v['variant_id'][-2:]; word = 'umur tidak wajar' if vx == 'vA' else 'jumlah tidak wajar'
        for raw in ('9' * 5000, '0' * 5000 + '7', '1000', '0012', ''):
            st, o, e = out(v['code'], [raw]); want = 'isi dengan angka' if raw == '' else word
            check(st == 'OK' and o == want, f's19 {vx}: masukan {raw[:6]!r}… (panjang {len(raw)}) → {want!r} tanpa error')
        check(out(v['code'], ['999'])[1] == ('umur tidak wajar' if vx == 'vA' else 'dipesan 999'), f's19 {vx}: 3 digit (batas panjang) diperiksa nilainya')
        nolen = v['code'].replace('len(teks) > 3 or ', '')
        check(nolen != v['code'] and err_of(nolen, ['9' * 5000]) == 'ValueError', f's19 {vx}: tanpa len, 5000 digit → ValueError')
