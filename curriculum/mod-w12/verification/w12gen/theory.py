"""Bank soal teori W12: 20 slot × 2 varian (CB-3.4, Issue #74). Setiap kunci dan setiap pengecoh bernilai diturunkan dengan
menjalankan kode di CPython desktop atau model miskonsepsi eksplisit yang dijalankan (verify_theory). Bukan verifikasi runtime
Android (O-04, LB-2 NOT VERIFIED)."""
import math
from collections import Counter
from common import *

T = []
def tv(stem, explanation, **k): return dict(stem=stem, explanation=explanation, **k)
OUT = 'Apa output program berikut (baris dipisah ` / `)?'

# ================= LO1 while =================
T.append(('s01', 1, 'TF-1', 'D1', [
  tv('Apa output program berikut?', '`while` memeriksa kondisi **sebelum** setiap putaran. Nilai `n` menjadi 4, 7, lalu 10. Saat `n` = 10, `10 < 10` bernilai False sehingga perulangan berhenti, dan `print(n)` mencetak 10. Nilai terakhir boleh melewati batas, karena kondisi baru diperiksa setelah badan perulangan selesai.',
     code='n = 1\nwhile n < 10:\n    n += 3\nprint(n)\n', kind='out',
     mc=('`10`', [('`7`', 'Perulangan tidak berhenti "sebelum melewati batas": saat `n` = 7, `7 < 10` masih True sehingga badan dijalankan sekali lagi'),
                  ('`13`', 'Saat `n` = 10, kondisi `10 < 10` sudah False, jadi `n += 3` tidak dijalankan lagi'),
                  ('`9`', '`n` bertambah 3 setiap putaran (1, 4, 7, 10), sehingga tidak pernah bernilai 9')], 'a'),
     models=['n = 1\nwhile n + 3 < 10:\n    n += 3\nprint(n)\n', 'n = 1\nwhile n <= 10:\n    n += 3\nprint(n)\n']),
  tv('Apa output program berikut?', '`while` memeriksa kondisi **sebelum** setiap putaran. Nilai `n` menjadi 16, 12, 8, lalu 4. Saat `n` = 4, `4 > 5` bernilai False sehingga perulangan berhenti, dan `print(n)` mencetak 4. Nilai terakhir boleh melewati batas, karena kondisi baru diperiksa setelah badan perulangan selesai.',
     code='n = 20\nwhile n > 5:\n    n -= 4\nprint(n)\n', kind='out',
     mc=('`4`', [('`8`', 'Perulangan tidak berhenti "sebelum melewati batas": saat `n` = 8, `8 > 5` masih True sehingga badan dijalankan sekali lagi'),
                 ('`0`', 'Saat `n` = 4, kondisi `4 > 5` sudah False, jadi `n -= 4` tidak dijalankan lagi'),
                 ('`5`', '`n` berkurang 4 setiap putaran (20, 16, 12, 8, 4), sehingga tidak pernah bernilai 5')], 'c'),
     models=['n = 20\nwhile n - 4 > 5:\n    n -= 4\nprint(n)\n', 'n = 20\nwhile n >= 4:\n    n -= 4\nprint(n)\n'])]))
T.append(('s02', 1, 'TF-3', 'D1', [
  tv('Tulis output program berikut persis seperti yang tampil.', 'Putaran berjalan untuk `i` = 1, 2, 3, 4: `total` menjadi 1, 3, 6, 10. Setelah putaran keempat, `i` menjadi 5 dan `5 <= 4` bernilai False. Jadi tercetak `10 5`. Variabel kondisi tetap ada setelah perulangan dengan nilai terakhirnya.',
     code='total = 0\ni = 1\nwhile i <= 4:\n    total += i\n    i += 1\nprint(total, i)\n', answer='10 5', normalization=NORM_TXT),
  tv('Tulis output program berikut persis seperti yang tampil.', 'Putaran berjalan selama `sisa >= 5`: `sisa` menjadi 12, 7, lalu 2, dan `hitung` menjadi 1, 2, lalu 3. Saat `sisa` = 2, `2 >= 5` bernilai False. Jadi tercetak `3 2`. Variabel kondisi tetap ada setelah perulangan dengan nilai terakhirnya.',
     code='sisa = 17\nhitung = 0\nwhile sisa >= 5:\n    sisa -= 5\n    hitung += 1\nprint(hitung, sisa)\n', answer='3 2', normalization=NORM_TXT)]))
T.append(('s03', 1, 'TF-1', 'D2', [
  tv('Berapa kali baris `print("ulang")` dijalankan?', 'Kondisi `while` diperiksa **sebelum** putaran pertama. `10 < 5` sudah False sejak awal, jadi badan perulangan tidak dijalankan sama sekali (0 kali). Program hanya mencetak `selesai`.',
     code='n = 10\nwhile n < 5:\n    print("ulang")\n    n += 1\nprint("selesai")\n', kind='count', word='ulang',
     mc=('0 kali', [('1 kali', 'Badan `while` tidak dijalankan dulu baru diperiksa; kondisi diperiksa sebelum putaran pertama'),
                   ('5 kali', '`n` tidak pernah lebih kecil dari 5, jadi tidak ada putaran'),
                   ('Tidak pernah berhenti', 'Kondisi sudah False sejak awal, sehingga program langsung ke `print("selesai")`')], 'b'),
     models=[('do-while', 'n = 10\nprint("ulang")\nn += 1\nwhile n < 5:\n    print("ulang")\n    n += 1\nprint("selesai")\n', 1)]),
  tv('Berapa kali baris `print("jual")` dijalankan?', 'Kondisi `while` diperiksa **sebelum** putaran pertama. `0 > 0` sudah False sejak awal, jadi badan perulangan tidak dijalankan sama sekali (0 kali). Program hanya mencetak `habis`.',
     code='stok = 0\nwhile stok > 0:\n    print("jual")\n    stok -= 1\nprint("habis")\n', kind='count', word='jual',
     mc=('0 kali', [('1 kali', 'Badan `while` tidak dijalankan dulu baru diperiksa; kondisi diperiksa sebelum putaran pertama'),
                   ('Tidak pernah berhenti', 'Kondisi sudah False sejak awal, sehingga program langsung ke `print("habis")`'),
                   ('Program berhenti dengan error karena `stok` bernilai 0', 'Membandingkan 0 dengan 0 sah dan menghasilkan False; tidak ada error')], 'd'),
     models=[('do-while', 'stok = 0\nprint("jual")\nstok -= 1\nwhile stok > 0:\n    print("jual")\n    stok -= 1\nprint("habis")\n', 1)])]))
T.append(('s04', 1, 'TF-5', 'D2', [
  tv('Urutkan langkah yang dikerjakan Python untuk program berikut, dari pertama sampai terakhir.', 'Kondisi diperiksa di awal setiap putaran: dengan `x` = 2 (True), lalu `x` = 5 (True), lalu `x` = 8 (False). Setelah kondisi False, Python melanjutkan ke baris sesudah perulangan dan mencetak 8.',
     code='x = 2\nwhile x < 6:\n    x += 3\nprint(x)\n', trace=('x', 'x < 6'),
     items=['Memeriksa `x < 6` dengan `x` = 2 → True', 'Memeriksa `x < 6` dengan `x` = 5 → True', 'Memeriksa `x < 6` dengan `x` = 8 → False', 'Mencetak `8`'], display=['D', 'B', 'A', 'C']),
  tv('Urutkan langkah yang dikerjakan Python untuk program berikut, dari pertama sampai terakhir.', 'Kondisi diperiksa di awal setiap putaran: dengan `y` = 9 (True), lalu `y` = 5 (True), lalu `y` = 1 (False). Setelah kondisi False, Python melanjutkan ke baris sesudah perulangan dan mencetak 1.',
     code='y = 9\nwhile y > 2:\n    y -= 4\nprint(y)\n', trace=('y', 'y > 2'),
     items=['Memeriksa `y > 2` dengan `y` = 9 → True', 'Memeriksa `y > 2` dengan `y` = 5 → True', 'Memeriksa `y > 2` dengan `y` = 1 → False', 'Mencetak `1`'], display=['C', 'A', 'D', 'B'])]))

# ================= LO2 for dan range =================
T.append(('s05', 2, 'TF-1', 'D1', [
  tv('Angka **terakhir** yang dicetak program berikut adalah …', '`range(3, 8)` menghasilkan 3, 4, 5, 6, 7: batas akhir (8) **tidak** ikut. Jadi angka terakhir adalah 7.',
     code='for i in range(3, 8):\n    print(i)\n', kind='last',
     mc=('`7`', [('`8`', 'Batas akhir `range` tidak ikut dihasilkan'), ('`3`', '`3` adalah angka pertama, bukan terakhir'),
                 ('`5`', '`range(3, 8)` menghasilkan 5 angka, tetapi angka terakhirnya 7')], 'c'),
     models=['for i in range(3, 9):\n    print(i)\n']),
  tv('Angka **terakhir** yang dicetak program berikut adalah …', '`range(10, 15)` menghasilkan 10, 11, 12, 13, 14: batas akhir (15) **tidak** ikut. Jadi angka terakhir adalah 14.',
     code='for k in range(10, 15):\n    print(k)\n', kind='last',
     mc=('`14`', [('`15`', 'Batas akhir `range` tidak ikut dihasilkan'), ('`10`', '`10` adalah angka pertama, bukan terakhir'),
                  ('`5`', '`range(10, 15)` menghasilkan 5 angka, tetapi angka terakhirnya 14')], 'a'),
     models=['for k in range(10, 16):\n    print(k)\n'])]))
T.append(('s06', 2, 'TF-2', 'D2', [
  tv('Pilih **semua** pernyataan yang benar.', '`range(stop)` mulai dari 0; batas akhir tidak ikut; langkah (argumen ketiga) menambah nilai setiap kali; bila awal sudah ≥ akhir dengan langkah positif, `range` kosong dan badan `for` tidak dijalankan.',
     ranges=[('range(4)', '0, 1, 2, 3'), ('range(2, 10, 3)', '2, 5, 8'), ('range(1, 5)', '1, 2, 3, 4, 5'), ('range(6, 2)', None), ('range(0, 7, 2)', '0, 2, 4, 6, 8')],
     why={2: 'Batas akhir 5 tidak ikut; hasilnya 1, 2, 3, 4', 4: '8 sudah melewati batas akhir 7; hasilnya 0, 2, 4, 6'}),
  tv('Pilih **semua** pernyataan yang benar.', '`range(stop)` mulai dari 0; batas akhir tidak ikut; langkah (argumen ketiga) menambah nilai setiap kali; bila awal sudah ≥ akhir dengan langkah positif, `range` kosong dan badan `for` tidak dijalankan.',
     ranges=[('range(2, 6)', '2, 3, 4, 5, 6'), ('range(3)', '0, 1, 2'), ('range(1, 12, 4)', '1, 5, 9'), ('range(5, 15, 5)', '5, 10, 15'), ('range(9, 4)', None)],
     why={0: 'Batas akhir 6 tidak ikut; hasilnya 2, 3, 4, 5', 3: '15 adalah batas akhir dan tidak ikut; hasilnya 5, 10'})]))
T.append(('s07', 2, 'TF-1', 'D1', [
  tv('Apa output program berikut?', '`for` atas teks mengambil **satu karakter** setiap putaran, dari kiri ke kanan. `jumlah` hanya bertambah bila karakternya `"a"`; "banana" memuat tiga huruf a.',
     code='kata = "banana"\njumlah = 0\nfor huruf in kata:\n    if huruf == "a":\n        jumlah += 1\nprint(jumlah)\n', kind='out',
     mc=('`3`', [('`6`', 'Itu banyak semua karakter; `jumlah` hanya bertambah bila `huruf == "a"`'),
                 ('`1`', '`for` mengulang untuk **setiap** karakter, bukan berhenti di "a" pertama'),
                 ('`2`', 'Hitung lagi: b-a-n-a-n-a memuat tiga "a"')], 'd'),
     models=['kata = "banana"\njumlah = 0\nfor huruf in kata:\n    jumlah += 1\nprint(jumlah)\n']),
  tv('Apa output program berikut?', '`for` atas teks mengambil **satu karakter** setiap putaran, dari kiri ke kanan. `jumlah` hanya bertambah bila karakternya `"s"`; "mississippi" memuat empat huruf s.',
     code='kata = "mississippi"\njumlah = 0\nfor huruf in kata:\n    if huruf == "s":\n        jumlah += 1\nprint(jumlah)\n', kind='out',
     mc=('`4`', [('`11`', 'Itu banyak semua karakter; `jumlah` hanya bertambah bila `huruf == "s"`'),
                 ('`1`', '`for` mengulang untuk **setiap** karakter, bukan berhenti di "s" pertama'),
                 ('`2`', 'Hitung lagi: m-i-s-s-i-s-s-i-p-p-i memuat empat "s"')], 'b'),
     models=['kata = "mississippi"\njumlah = 0\nfor huruf in kata:\n    jumlah += 1\nprint(jumlah)\n'])]))
T.append(('s08', 2, 'TF-4', 'D3', [
  tv(OUT, 'Perulangan luar berjalan untuk `i` = 1, 2, 3. Setiap putaran luar mengosongkan `baris`, lalu perulangan dalam menambahkan `"*"` sebanyak `i` kali (`range(i)` menghasilkan i angka). Jadi tercetak 1, 2, lalu 3 bintang.',
     code='for i in range(1, 4):\n    baris = ""\n    for j in range(i):\n        baris += "*"\n    print(baris)\n', kind='out',
     mc=('`* / ** / ***`', [('`* / *** / ******`', 'Itu terjadi bila `baris` tidak dikosongkan di setiap putaran luar; di sini `baris = ""` ada di dalam perulangan luar'),
                            ('`* / ** / *** / ****`', 'Batas akhir `range(1, 4)` (4) tidak ikut, jadi hanya tiga baris'),
                            ('`** / *** / ****`', '`range(i)` menghasilkan tepat `i` angka (0 sampai i − 1), bukan i + 1')], 'a'),
     models=['baris = ""\nfor i in range(1, 4):\n    for j in range(i):\n        baris += "*"\n    print(baris)\n',
             'for i in range(1, 5):\n    baris = ""\n    for j in range(i):\n        baris += "*"\n    print(baris)\n',
             'for i in range(1, 4):\n    baris = ""\n    for j in range(i + 1):\n        baris += "*"\n    print(baris)\n']),
  tv(OUT, 'Perulangan luar berjalan untuk `i` = 2, 3, 4. Setiap putaran luar mengosongkan `baris`, lalu perulangan dalam menambahkan `"*"` sebanyak `i` kali (`range(i)` menghasilkan i angka). Jadi tercetak 2, 3, lalu 4 bintang.',
     code='for i in range(2, 5):\n    baris = ""\n    for j in range(i):\n        baris += "*"\n    print(baris)\n', kind='out',
     mc=('`** / *** / ****`', [('`** / ***** / *********`', 'Itu terjadi bila `baris` tidak dikosongkan di setiap putaran luar; di sini `baris = ""` ada di dalam perulangan luar'),
                               ('`** / *** / **** / *****`', 'Batas akhir `range(2, 5)` (5) tidak ikut, jadi hanya tiga baris'),
                               ('`*** / **** / *****`', '`range(i)` menghasilkan tepat `i` angka (0 sampai i − 1), bukan i + 1')], 'c'),
     models=['baris = ""\nfor i in range(2, 5):\n    for j in range(i):\n        baris += "*"\n    print(baris)\n',
             'for i in range(2, 6):\n    baris = ""\n    for j in range(i):\n        baris += "*"\n    print(baris)\n',
             'for i in range(2, 5):\n    baris = ""\n    for j in range(i + 1):\n        baris += "*"\n    print(baris)\n'])]))

# ================= LO3 akumulasi dan += / -= =================
T.append(('s09', 3, 'TF-1', 'D1', [
  tv('Apa output program berikut?', '`x += 3` sama dengan `x = x + 3`: nilai lama (5) ditambah 3 menjadi 8. `x -= 2` sama dengan `x = x - 2`: 8 dikurangi 2 menjadi 6.',
     code='x = 5\nx += 3\nx -= 2\nprint(x)\n', kind='out',
     mc=('`6`', [('`-2`', '`+=` dan `-=` tidak mengganti nilai dengan `3` lalu `-2`; keduanya memakai nilai lama `x`'),
                 ('`5`', '`x += 3` dan `x -= 2` mengubah nilai `x`'), ('`8`', 'Baris `x -= 2` juga dijalankan setelah `x += 3`')], 'b'),
     models=['x = 5\nx = +3\nx = -2\nprint(x)\n', 'x = 5\nx += 3\nprint(x)\n']),
  tv('Apa output program berikut?', '`y -= 4` sama dengan `y = y - 4`: nilai lama (10) dikurangi 4 menjadi 6. `y += 7` sama dengan `y = y + 7`: 6 ditambah 7 menjadi 13.',
     code='y = 10\ny -= 4\ny += 7\nprint(y)\n', kind='out',
     mc=('`13`', [('`7`', '`-=` dan `+=` tidak mengganti nilai dengan `-4` lalu `7`; keduanya memakai nilai lama `y`'),
                  ('`10`', '`y -= 4` dan `y += 7` mengubah nilai `y`'), ('`6`', 'Baris `y += 7` juga dijalankan setelah `y -= 4`')], 'd'),
     models=['y = 10\ny = -4\ny = +7\nprint(y)\n', 'y = 10\ny -= 4\nprint(y)\n'])]))
T.append(('s10', 3, 'TF-3', 'D2', [
  tv('Tulis output program berikut persis seperti yang tampil.', '`total` mulai dari 0 dan hanya ditambah bila `n >= 75`. Nilai 75 ikut (`>=` mencakup sama dengan) dan 90 ikut: 75 + 90 = 165. Nilai 70 dan 60 dilewati.',
     code='nilai = [70, 75, 60, 90]\ntotal = 0\nfor n in nilai:\n    if n >= 75:\n        total += n\nprint(total)\n', answer='165', normalization=NORM_TXT),
  tv('Tulis output program berikut persis seperti yang tampil.', '`total` mulai dari 0 dan hanya ditambah bila `h > 8000`. Nilai 8000 **tidak** ikut (`>` tidak mencakup sama dengan); 12000 dan 15000 ikut: 12000 + 15000 = 27000.',
     code='harga = [5000, 12000, 8000, 15000]\ntotal = 0\nfor h in harga:\n    if h > 8000:\n        total += h\nprint(total)\n', answer='27000', normalization=NORM_TXT)]))
T.append(('s11', 3, 'TF-1', 'D2', [
  tv('Program berikut dimaksudkan menjumlahkan isi `data`. Apa outputnya?', '`jumlah = 0` berada **di dalam** perulangan, jadi `jumlah` dikosongkan di awal setiap putaran. Setelah putaran terakhir, `jumlah` hanya berisi elemen terakhir (5). Nilai awal akumulator harus diberikan **sebelum** perulangan.',
     code='data = [4, 6, 5]\nfor x in data:\n    jumlah = 0\n    jumlah += x\nprint(jumlah)\n', kind='out',
     mc=('`5`', [('`15`', 'Itu hasil yang dimaksud, tetapi `jumlah = 0` di dalam perulangan menghapus total setiap putaran'),
                 ('`4`', '`jumlah` diisi ulang setiap putaran, sehingga yang tersisa adalah elemen **terakhir**, bukan pertama'),
                 ('Program berhenti dengan NameError', '`jumlah` sudah diberi nilai di dalam perulangan, sehingga tetap ada setelah perulangan selesai')], 'c'),
     models=['data = [4, 6, 5]\njumlah = 0\nfor x in data:\n    jumlah += x\nprint(jumlah)\n']),
  tv('Program berikut dimaksudkan menjumlahkan isi `poin`. Apa outputnya?', '`skor = 0` berada **di dalam** perulangan, jadi `skor` dikosongkan di awal setiap putaran. Setelah putaran terakhir, `skor` hanya berisi elemen terakhir (2). Nilai awal akumulator harus diberikan **sebelum** perulangan.',
     code='poin = [3, 8, 2]\nfor p in poin:\n    skor = 0\n    skor += p\nprint(skor)\n', kind='out',
     mc=('`2`', [('`13`', 'Itu hasil yang dimaksud, tetapi `skor = 0` di dalam perulangan menghapus total setiap putaran'),
                 ('`3`', '`skor` diisi ulang setiap putaran, sehingga yang tersisa adalah elemen **terakhir**, bukan pertama'),
                 ('Program berhenti dengan NameError', '`skor` sudah diberi nilai di dalam perulangan, sehingga tetap ada setelah perulangan selesai')], 'a'),
     models=['poin = [3, 8, 2]\nskor = 0\nfor p in poin:\n    skor += p\nprint(skor)\n'])]))
T.append(('s12', 3, 'TF-1', 'D3', [
  tv('Apa output program berikut?', 'Nilai awal `terbesar` adalah 0, dan semua suhu negatif. Karena tidak ada suhu yang lebih besar dari 0, `terbesar` tidak pernah diganti dan tetap 0. Nilai awal yang aman untuk mencari nilai terbesar adalah **elemen pertama** data, **dengan syarat list tidak kosong** (pada list kosong, `suhu[0]` menimbulkan IndexError, jadi list kosong harus ditangani tersendiri). Angka tetap hanya aman bila semua data yang mungkin ≥ angka itu.',
     code='suhu = [-5, -2, -9]\nterbesar = 0\nfor s in suhu:\n    if s > terbesar:\n        terbesar = s\nprint(terbesar)\n', kind='out',
     mc=('`0`', [('`-9`', '-9 adalah nilai **terkecil**, dan `s > terbesar` tidak pernah True'),
                 ('`-5`', 'Elemen pertama tidak otomatis dipakai; nilai awalnya 0'),
                 ('`-2`', 'Itu nilai terbesar sebenarnya, tetapi -2 > 0 bernilai False, jadi `terbesar` tidak pernah diganti')], 'd'),
     models=['suhu = [-5, -2, -9]\nterbesar = suhu[0]\nfor s in suhu:\n    if s > terbesar:\n        terbesar = s\nprint(terbesar)\n']),
  tv('Apa output program berikut?', 'Nilai awal `terkecil` adalah 0, dan semua jarak positif. Karena tidak ada jarak yang lebih kecil dari 0, `terkecil` tidak pernah diganti dan tetap 0. Nilai awal yang aman untuk mencari nilai terkecil adalah **elemen pertama** data, **dengan syarat list tidak kosong** (pada list kosong, `jarak[0]` menimbulkan IndexError, jadi list kosong harus ditangani tersendiri). Angka tetap hanya aman bila semua data yang mungkin ≤ angka itu.',
     code='jarak = [4, 7, 2]\nterkecil = 0\nfor j in jarak:\n    if j < terkecil:\n        terkecil = j\nprint(terkecil)\n', kind='out',
     mc=('`0`', [('`7`', '7 adalah nilai **terbesar**, dan `j < terkecil` tidak pernah True'),
                 ('`2`', 'Itu nilai terkecil sebenarnya, tetapi 2 < 0 bernilai False, jadi `terkecil` tidak pernah diganti'),
                 ('`4`', 'Elemen pertama tidak otomatis dipakai; nilai awalnya 0')], 'b'),
     models=['jarak = [4, 7, 2]\nterkecil = jarak[0]\nfor j in jarak:\n    if j < terkecil:\n        terkecil = j\nprint(terkecil)\n'])]))

# ================= LO4 fungsi =================
T.append(('s13', 4, 'TF-1', 'D1', [
  tv('Apa output program berikut?', '`dobel(4)` mengembalikan 8 (`return x * 2`). Nilai kembali itu menggantikan pemanggilan di ekspresi, jadi `hasil` = 8 + 1 = 9.',
     code='def dobel(x):\n    return x * 2\n\nhasil = dobel(4) + 1\nprint(hasil)\n', kind='out',
     mc=('`9`', [('`10`', 'Itu hasil `dobel(4 + 1)`; di sini 1 ditambahkan **setelah** nilai kembali 8'),
                 ('`8`', '`+ 1` juga dihitung setelah nilai kembali diterima'),
                 ('Program berhenti dengan TypeError', 'Nilai kembali `dobel(4)` adalah bilangan 8, yang boleh dijumlahkan dengan 1')], 'a'),
     models=['def dobel(x):\n    return x * 2\n\nhasil = dobel(4 + 1)\nprint(hasil)\n', 'def dobel(x):\n    return x * 2\n\nhasil = dobel(4)\nprint(hasil)\n']),
  tv('Apa output program berikut?', '`kurangi(10, 3)` memasangkan argumen menurut urutan (`a` = 10, `b` = 3) dan mengembalikan 7. Nilai kembali itu menggantikan pemanggilan di ekspresi, jadi tercetak 7 × 2 = 14.',
     code='def kurangi(a, b):\n    return a - b\n\nprint(kurangi(10, 3) * 2)\n', kind='out',
     mc=('`14`', [('`-14`', 'Argumen dipasangkan menurut urutan: `a` = 10 dan `b` = 3, bukan sebaliknya'),
                  ('`7`', '`* 2` juga dihitung setelah nilai kembali diterima'),
                  ('`4`', 'Itu hasil `kurangi(10, 3 * 2)`; di sini perkalian dilakukan **setelah** nilai kembali 7')], 'c'),
     models=['def kurangi(a, b):\n    return b - a\n\nprint(kurangi(10, 3) * 2)\n', 'def kurangi(a, b):\n    return a - b\n\nprint(kurangi(10, 3))\n',
             'def kurangi(a, b):\n    return a - b\n\nprint(kurangi(10, 3 * 2))\n'])]))
T.append(('s14', 4, 'TF-4', 'D2', [
  tv(OUT, '`tambah` mencetak 5, tetapi tidak memakai `return`. Fungsi tanpa `return` mengembalikan nilai khusus `None`, jadi `x` bernilai `None` dan baris terakhir mencetak `None`. Mencetak (`print`) tidak sama dengan mengembalikan nilai (`return`).',
     code='def tambah(a, b):\n    print(a + b)\n\nx = tambah(2, 3)\nprint(x)\n', kind='out',
     mc=('`5 / None`', [('`5 / 5`', 'Itu terjadi bila fungsi memakai `return a + b`; `print` di dalam fungsi tidak mengembalikan nilai'),
                        ('`5`', 'Baris `print(x)` juga dijalankan dan mencetak nilai `x`'),
                        ('`None / 5`', '`print(a + b)` dijalankan saat fungsi dipanggil, sebelum `print(x)`')], 'b'),
     models=['def tambah(a, b):\n    print(a + b)\n    return a + b\n\nx = tambah(2, 3)\nprint(x)\n']),
  tv(OUT, '`sapa` mencetak `Halo Rina`, tetapi tidak memakai `return`. Fungsi tanpa `return` mengembalikan nilai khusus `None`, jadi `h` bernilai `None` dan baris terakhir mencetak `None`. Mencetak (`print`) tidak sama dengan mengembalikan nilai (`return`).',
     code='def sapa(nama):\n    print("Halo", nama)\n\nh = sapa("Rina")\nprint(h)\n', kind='out',
     mc=('`Halo Rina / None`', [('`Halo Rina / Halo Rina`', 'Itu terjadi bila fungsi juga mengembalikan teks yang sama; `print` di dalam fungsi tidak mengembalikan nilai'),
                                ('`Halo Rina`', 'Baris `print(h)` juga dijalankan dan mencetak nilai `h`'),
                                ('`None / Halo Rina`', '`print("Halo", nama)` dijalankan saat fungsi dipanggil, sebelum `print(h)`')], 'd'),
     models=['def sapa(nama):\n    print("Halo", nama)\n    return "Halo " + nama\n\nh = sapa("Rina")\nprint(h)\n'])]))
# s15 TF-2: setiap pernyataan disertai bukti yang dijalankan: (teks, kode_bukti, harapan_bila_benar, benar?)
T.append(('s15', 4, 'TF-2', 'D1', [
  tv('Perhatikan program berikut. Pilih **semua** pernyataan yang benar.', '`return` mengembalikan nilai dan langsung menghentikan fungsi, sehingga baris sesudahnya tidak dijalankan. Argumen dipasangkan ke parameter menurut **urutan** (posisi). Variabel yang dibuat di dalam fungsi (`hasil`) hanya ada di dalam fungsi itu.',
     code='def luas(p, l):\n    hasil = p * l\n    return hasil\n    print("selesai")\n\nprint(luas(3, 4))\n',
     stmts=[('`luas(3, 4)` mengembalikan 12', 'print(luas(3, 4) == 12)\n', 'OUT:True', None),
            ('Baris `print("selesai")` tidak pernah dijalankan karena `return` sudah menghentikan fungsi', '', 'NOTIN:selesai', None),
            ('Pada pemanggilan `luas(3, 4)`, `p` bernilai 4 dan `l` bernilai 3', '#SELF\ndef luas(p, l):\n    print(p, l)\n    return p * l\n\nluas(3, 4)\n', 'OUT:3 4', 'Argumen dipasangkan menurut urutan: argumen pertama (3) ke `p`, kedua (4) ke `l`'),
            ('Menambahkan `print(hasil)` di akhir program (di luar fungsi) mencetak 12', 'print(hasil)\n', 'ERR:NameError', '`hasil` hanya ada di dalam fungsi; di luar fungsi `print(hasil)` menghasilkan NameError'),
            ('Argumen pertama `3` diberikan ke parameter pertama `p`', '#SELF\ndef luas(p, l):\n    print(p)\n    return p * l\n\nluas(3, 4)\n', 'OUT:3', None)]),
  tv('Perhatikan program berikut. Pilih **semua** pernyataan yang benar.', '`return` mengembalikan nilai dan langsung menghentikan fungsi, sehingga baris sesudahnya tidak dijalankan. Argumen dipasangkan ke parameter menurut **urutan** (posisi). Variabel yang dibuat di dalam fungsi (`beda`) hanya ada di dalam fungsi itu.',
     code='def selisih(a, b):\n    beda = a - b\n    return beda\n    print("beres")\n\nprint(selisih(9, 2))\n',
     stmts=[('Menambahkan `print(beda)` di akhir program (di luar fungsi) mencetak 7', 'print(beda)\n', 'ERR:NameError', '`beda` hanya ada di dalam fungsi; di luar fungsi `print(beda)` menghasilkan NameError'),
            ('`selisih(9, 2)` mengembalikan 7', 'print(selisih(9, 2) == 7)\n', 'OUT:True', None),
            ('Baris `print("beres")` tidak pernah dijalankan karena `return` sudah menghentikan fungsi', '', 'NOTIN:beres', None),
            ('Pada pemanggilan `selisih(9, 2)`, `a` bernilai 2 dan `b` bernilai 9', '#SELF\ndef selisih(a, b):\n    print(a, b)\n    return a - b\n\nselisih(9, 2)\n', 'OUT:9 2', 'Argumen dipasangkan menurut urutan: argumen pertama (9) ke `a`, kedua (2) ke `b`'),
            ('Argumen pertama `9` diberikan ke parameter pertama `a`', '#SELF\ndef selisih(a, b):\n    print(a)\n    return a - b\n\nselisih(9, 2)\n', 'OUT:9', None)])]))

# ================= LO5 fungsi atas koleksi; akumulasi per kunci (KA-10.5) =================
T.append(('s16', 5, 'TF-3', 'D2', [
  tv('Tulis output program berikut persis seperti yang tampil.', 'Setiap kata diperiksa dengan `if k in hitung`: kata yang sudah ada ditambah 1, kata baru diberi nilai awal 1. Urutan kunci mengikuti kemunculan pertama: apel, jeruk, pir.',
     code='kata = ["apel", "jeruk", "apel", "pir", "apel"]\nhitung = {}\nfor k in kata:\n    if k in hitung:\n        hitung[k] += 1\n    else:\n        hitung[k] = 1\nprint(hitung)\n',
     answer="{'apel': 3, 'jeruk': 1, 'pir': 1}", normalization=NORM_TXT),
  tv('Tulis output program berikut persis seperti yang tampil.', 'Setiap warna diperiksa dengan `if w in hitung`: warna yang sudah ada ditambah 1, warna baru diberi nilai awal 1. Urutan kunci mengikuti kemunculan pertama: merah, biru, hijau.',
     code='warna = ["merah", "biru", "biru", "hijau", "biru"]\nhitung = {}\nfor w in warna:\n    if w in hitung:\n        hitung[w] += 1\n    else:\n        hitung[w] = 1\nprint(hitung)\n',
     answer="{'merah': 1, 'biru': 3, 'hijau': 1}", normalization=NORM_TXT)]))
T.append(('s17', 5, 'TF-4', 'D3', [
  tv(OUT, '`return i` langsung menghentikan fungsi pada kecocokan **pertama** (indeks 1). Bila perulangan selesai tanpa kecocokan, baris `return -1` (sejajar `for`) dijalankan. Indeks dihitung dari 0.',
     code='def posisi(data, cari):\n    for i in range(len(data)):\n        if data[i] == cari:\n            return i\n    return -1\n\nprint(posisi([4, 7, 2, 7], 7))\nprint(posisi([4, 7], 9))\n', kind='out',
     mc=('`1 / -1`', [('`3 / -1`', 'Itu indeks kecocokan **terakhir**; `return` menghentikan fungsi pada kecocokan pertama'),
                      ('`2 / -1`', 'Indeks dihitung dari 0, jadi elemen kedua berindeks 1'),
                      ('`-1 / -1`', 'Itu terjadi bila `return -1` berada di dalam perulangan; di sini `return -1` sejajar `for`, jadi baru dijalankan setelah semua elemen diperiksa')], 'c'),
     models=['def posisi(data, cari):\n    hasil = -1\n    for i in range(len(data)):\n        if data[i] == cari:\n            hasil = i\n    return hasil\n\nprint(posisi([4, 7, 2, 7], 7))\nprint(posisi([4, 7], 9))\n',
             'def posisi(data, cari):\n    for i in range(len(data)):\n        if data[i] == cari:\n            return i + 1\n    return -1\n\nprint(posisi([4, 7, 2, 7], 7))\nprint(posisi([4, 7], 9))\n',
             'def posisi(data, cari):\n    for i in range(len(data)):\n        if data[i] == cari:\n            return i\n        return -1\n\nprint(posisi([4, 7, 2, 7], 7))\nprint(posisi([4, 7], 9))\n']),
  tv(OUT, '`return i` langsung menghentikan fungsi pada kecocokan **pertama** (indeks 1). Bila perulangan selesai tanpa kecocokan, baris `return -1` (sejajar `for`) dijalankan. Indeks dihitung dari 0.',
     code='def cari_huruf(teks, h):\n    for i in range(len(teks)):\n        if teks[i] == h:\n            return i\n    return -1\n\nprint(cari_huruf("kakak", "a"))\nprint(cari_huruf("kakak", "u"))\n', kind='out',
     mc=('`1 / -1`', [('`3 / -1`', 'Itu indeks kecocokan **terakhir**; `return` menghentikan fungsi pada kecocokan pertama'),
                      ('`2 / -1`', 'Indeks dihitung dari 0, jadi karakter kedua berindeks 1'),
                      ('`-1 / -1`', 'Itu terjadi bila `return -1` berada di dalam perulangan; di sini `return -1` sejajar `for`, jadi baru dijalankan setelah semua karakter diperiksa')], 'a'),
     models=['def cari_huruf(teks, h):\n    hasil = -1\n    for i in range(len(teks)):\n        if teks[i] == h:\n            hasil = i\n    return hasil\n\nprint(cari_huruf("kakak", "a"))\nprint(cari_huruf("kakak", "u"))\n',
             'def cari_huruf(teks, h):\n    for i in range(len(teks)):\n        if teks[i] == h:\n            return i + 1\n    return -1\n\nprint(cari_huruf("kakak", "a"))\nprint(cari_huruf("kakak", "u"))\n',
             'def cari_huruf(teks, h):\n    for i in range(len(teks)):\n        if teks[i] == h:\n            return i\n        return -1\n\nprint(cari_huruf("kakak", "a"))\nprint(cari_huruf("kakak", "u"))\n'])]))
T.append(('s18', 5, 'TF-2', 'D2', [
  tv('Perhatikan program berikut. Pilih **semua** pernyataan yang benar.', 'Fungsi membuat list **baru** `hasil` dan hanya menambahkan nilai ≥ `batas`; list masukan tidak diubah. List kosong menghasilkan list kosong. Nilai kembali berupa list, bukan banyaknya elemen. `return` yang dipindah ke dalam perulangan menghentikan fungsi pada putaran pertama.',
     code='def lulus(nilai, batas):\n    hasil = []\n    for n in nilai:\n        if n >= batas:\n            hasil.append(n)\n    return hasil\n\ndata = [80, 65, 75]\nbaru = lulus(data, 75)\n',
     stmts=[('`baru` bernilai `[80, 75]`', 'print(baru)\n', 'OUT:[80, 75]', None),
            ('`data` tetap `[80, 65, 75]` setelah pemanggilan', 'print(data)\n', 'OUT:[80, 65, 75]', None),
            ('`lulus([], 75)` mengembalikan `[]`', 'print(lulus([], 75))\n', 'OUT:[]', None),
            ('`lulus(data, 75)` mengembalikan `2`, yaitu banyak nilai yang lulus', 'print(lulus(data, 75))\n', 'OUT:[80, 75]', 'Nilai kembali adalah list `hasil` (`[80, 75]`), bukan bilangan'),
            ('Bila `return hasil` dipindah ke dalam `for` (sejajar `if`), `lulus(data, 75)` tetap mengembalikan `[80, 75]`', 'MOVE', 'OUT:[80]', '`return` di dalam perulangan menghentikan fungsi pada putaran pertama, sehingga hasilnya `[80]`')]),
  tv('Perhatikan program berikut. Pilih **semua** pernyataan yang benar.', 'Fungsi membuat list **baru** `hasil` dan hanya menambahkan teks yang panjangnya ≥ `minimal`; list masukan tidak diubah. List kosong menghasilkan list kosong. Nilai kembali berupa list, bukan banyaknya elemen. `return` yang dipindah ke dalam perulangan menghentikan fungsi pada putaran pertama.',
     code='def panjang(kata, minimal):\n    hasil = []\n    for k in kata:\n        if len(k) >= minimal:\n            hasil.append(k)\n    return hasil\n\ndaftar = ["meja", "ac", "kursi"]\nbaru = panjang(daftar, 4)\n',
     stmts=[('`panjang(daftar, 4)` mengembalikan `2`, yaitu banyak kata yang cukup panjang', 'print(panjang(daftar, 4))\n', "OUT:['meja', 'kursi']", 'Nilai kembali adalah list `hasil` (`[\'meja\', \'kursi\']`), bukan bilangan'),
            ('`baru` bernilai `[\'meja\', \'kursi\']`', 'print(baru)\n', "OUT:['meja', 'kursi']", None),
            ('Bila `return hasil` dipindah ke dalam `for` (sejajar `if`), `panjang(daftar, 4)` tetap mengembalikan `[\'meja\', \'kursi\']`', 'MOVE', "OUT:['meja']", '`return` di dalam perulangan menghentikan fungsi pada putaran pertama, sehingga hasilnya `[\'meja\']`'),
            ('`daftar` tetap `[\'meja\', \'ac\', \'kursi\']` setelah pemanggilan', 'print(daftar)\n', "OUT:['meja', 'ac', 'kursi']", None),
            ('`panjang([], 4)` mengembalikan `[]`', 'print(panjang([], 4))\n', 'OUT:[]', None)])]))

# ================= LO6 debugging =================
T.append(('s19', 6, 'TF-1', 'D1', [
  tv('Program berikut berhenti dengan error. Jenis error dan nomor baris yang disebut **penelusuran balik** (traceback) adalah …', '`range(len(data) + 1)` menghasilkan 0, 1, 2, 3, padahal indeks terbesar `data` adalah 2. Pada putaran keempat `data[3]` dibaca di **baris 4**, sehingga terjadi `IndexError`. Penelusuran balik menyebut baris tempat error terjadi, bukan baris `for`.',
     code='data = [5, 6, 7]\ntotal = 0\nfor i in range(len(data) + 1):\n    total += data[i]\nprint(total)\n', kind='err', err=('IndexError', 4),
     mc=('`IndexError` di baris 4', [('`IndexError` di baris 3', 'Baris 3 hanya membuat `range`; error terjadi saat `data[i]` dibaca di baris 4'),
                                     ('`ValueError` di baris 4', 'Indeks di luar jangkauan list adalah `IndexError`, bukan `ValueError`'),
                                     ('Tidak ada error; program mencetak `18`', '`range(len(data) + 1)` menghasilkan satu indeks terlalu banyak (3)')], 'd')),
  tv('Program berikut berhenti dengan error. Jenis error dan nomor baris yang disebut **penelusuran balik** (traceback) adalah …', '`range(1, len(kata) + 1)` menghasilkan 1, 2, 3, padahal indeks terbesar `kata` adalah 2. Pada putaran ketiga `kata[3]` dibaca di **baris 4**, sehingga terjadi `IndexError`. Penelusuran balik menyebut baris tempat error terjadi, bukan baris `for`.',
     code='kata = "abc"\nhasil = ""\nfor i in range(1, len(kata) + 1):\n    hasil += kata[i]\nprint(hasil)\n', kind='err', err=('IndexError', 4),
     mc=('`IndexError` di baris 4', [('`IndexError` di baris 3', 'Baris 3 hanya membuat `range`; error terjadi saat `kata[i]` dibaca di baris 4'),
                                     ('`TypeError` di baris 4', 'Indeks di luar jangkauan teks adalah `IndexError`, bukan `TypeError`'),
                                     ('Tidak ada error; program mencetak `bc`', '`range(1, len(kata) + 1)` menghasilkan indeks 3 yang tidak ada')], 'b'))]))
T.append(('s20', 6, 'TF-1', 'D3', [
  tv('Fungsi berikut seharusnya menjumlahkan **semua** bilangan positif di `data`, tetapi ada bug. Kasus uji mana yang **menunjukkan** bug itu (nilai kembalinya berbeda dari yang seharusnya)?', '`range(1, len(data))` mulai dari indeks 1, sehingga elemen **pertama** tidak pernah diperiksa. Bug hanya terlihat bila elemen pertama positif: `[3, -1, 2]` menghasilkan 2, padahal seharusnya 5. Kasus uji yang baik dipilih agar bagian yang dicurigai benar-benar diuji.',
     code='def jumlah_positif(data):\n    total = 0\n    for i in range(1, len(data)):\n        if data[i] > 0:\n            total += data[i]\n    return total\n', kind='bug',
     fixed='def jumlah_positif(data):\n    total = 0\n    for i in range(len(data)):\n        if data[i] > 0:\n            total += data[i]\n    return total\n', fn='jumlah_positif',
     mc=('`jumlah_positif([3, -1, 2])`', [('`jumlah_positif([-4, 5, 6])`', 'Elemen pertama negatif tidak dijumlahkan, jadi hasil bug (11) sama dengan yang seharusnya'),
                                          ('`jumlah_positif([])`', 'List kosong memberi 0 pada versi bug maupun versi benar'),
                                          ('`jumlah_positif([0, 2, 3])`', 'Elemen pertama 0 tidak menambah total, jadi hasil bug (5) sama dengan yang seharusnya')], 'a')),
  tv('Fungsi berikut seharusnya menghitung berapa kali huruf `h` muncul di **seluruh** `teks`, tetapi ada bug. Kasus uji mana yang **menunjukkan** bug itu (nilai kembalinya berbeda dari yang seharusnya)?', '`range(len(teks) - 1)` berhenti satu indeks terlalu cepat, sehingga karakter **terakhir** tidak pernah diperiksa. Bug hanya terlihat bila karakter terakhir sama dengan `h`: `hitung_huruf("data", "a")` menghasilkan 1, padahal seharusnya 2. Kasus uji yang baik dipilih agar bagian yang dicurigai benar-benar diuji.',
     code='def hitung_huruf(teks, h):\n    jumlah = 0\n    for i in range(len(teks) - 1):\n        if teks[i] == h:\n            jumlah += 1\n    return jumlah\n', kind='bug',
     fixed='def hitung_huruf(teks, h):\n    jumlah = 0\n    for i in range(len(teks)):\n        if teks[i] == h:\n            jumlah += 1\n    return jumlah\n', fn='hitung_huruf',
     mc=('`hitung_huruf("data", "a")`', [('`hitung_huruf("adam", "a")`', 'Karakter terakhir (m) bukan "a", jadi hasil bug (2) sama dengan yang seharusnya'),
                                         ('`hitung_huruf("", "a")`', 'Teks kosong memberi 0 pada versi bug maupun versi benar'),
                                         ('`hitung_huruf("bola", "o")`', 'Karakter terakhir (a) bukan "o", jadi hasil bug (1) sama dengan yang seharusnya')], 'c'))]))
T.sort(key=lambda t: t[0])

VERSION = {'s12': '1.1'}   # TPL-17: 1.0 produksi awal CB-3.4; s12 1.1 minor (penjelasan menyatakan prasyarat list tidak kosong, W12-F02)

def build_theory():
    slots, S = [], 0
    for sid, lo, fmt_, dif, vs in T:
        variants = []
        for x, v in zip('AB', vs):
            d = {'item_id': f'item-w12-t-{sid}-{x.lower()}', 'variant_id': f'mod-w12.theory.{sid}.v{x}', 'item_version': VERSION.get(sid, '1.0'), 'stem': v['stem']}
            if 'code' in v:
                d['code'] = v['code']
                check(not W.python_topic_errors(v['code'], '12'), f'{sid} v{x}: kode subset W12 (KA-01) {W.python_topic_errors(v["code"], "12")}')
            if 'stdin' in v: d['input_lines'] = v['stdin']
            if 'mc' in v:
                c, ds, key = v['mc']; opts, dr = mc(c, ds, key)
                d['options'] = opts; d['key'] = key; d['scoring_note'] = TPB; d['distractor_rationale'] = dr
            elif 'ranges' in v or 'stmts' in v:
                if 'ranges' in v:
                    multi = [(f'`{r}` menghasilkan {vals}' if vals else f'`{r}` tidak menghasilkan nilai apa pun, sehingga badan `for` tidak dijalankan', v['why'].get(i)) for i, (r, vals) in enumerate(v['ranges'])]
                else:
                    multi = [(t, why) for t, _, _, why in v['stmts']]
                d['options'] = [{'id': L, 'text': t} for L, (t, _) in zip('abcde', multi)]
                d['key'] = [L for L, (t, why) in zip('abcde', multi) if why is None]
                d['scoring_note'] = TPB; d['distractor_rationale'] = {L: why for L, (t, why) in zip('abcde', multi) if why}
            elif 'answer' in v:
                d['accepted_answers'] = [v['answer']]; d['normalization'] = v['normalization']; d['scoring_note'] = TPB
            elif 'items' in v:
                d['items'] = [{'id': L, 'text': t} for L, t in zip('ABCD', v['items'])]
                d['display_order'] = v['display']; d['accepted_sequences'] = [['A', 'B', 'C', 'D']]; d['scoring_note'] = TPB
            d['explanation'] = v['explanation']
            variants.append(d)
        doc = {'slot_id': f'mod-w12.theory.{sid}', 'competency': COMP[lo], 'format': fmt_, 'difficulty': dif, 'max_points': PTS[dif],
               'estimated_seconds': BASE[fmt_] + EXTRA[dif], 'content_version': VERSION.get(sid, '1.0'), 'feedback_stage': FB, 'variants': variants}
        dump(f'theory/items/{sid}.yaml', doc, '# W12 — bank soal teori (kunci jawaban; tidak ditampilkan sebelum dinilai)')
        slots.append({'slot': sid, 'competency': COMP[lo], 'format': fmt_, 'difficulty': dif, 'points': PTS[dif], 'estimated_seconds': BASE[fmt_] + EXTRA[dif]})
        S += BASE[fmt_] + EXTRA[dif]
    buf = math.ceil(S * 11 / 10); std = max(10, math.ceil(buf / 60) + 2)
    bp = {'module_id': 'mod-w12', 'component': 'mod-w12.theory', 'content_version': '1.0', 'slot_count': 20,
          'difficulty_counts': dict(sorted(Counter(s['difficulty'] for s in slots).items())),
          'format_counts': dict(sorted(Counter(s['format'] for s in slots).items())),
          'competency_counts': {COMP[i]: sum(1 for s in slots if s['competency'] == COMP[i]) for i in range(1, 7)},
          'max_points': sum(s['points'] for s in slots),
          'duration': {'S_seconds': S, 'S_buffer_seconds': buf, 'standard_minutes': std, 'accessibility_TA_B_minutes': math.ceil(std * 3 / 2),
                       'scheduled_feedback_review_minutes': 45 - std, 'U_allocation_minutes': 45},
          'option_order_policy': 'Urutan opsi ditulis tetap oleh penyusun (tanpa pengacakan); posisi kunci diseimbangkan di seluruh bank (generator menempatkan kunci pada huruf sasaran)',
          'code_policy': 'Kode di field `code` hanya memakai subset W9–W12 (KA-01): termasuk while, for (list, teks, range), += dan -=, def tingkat modul dengan parameter posisi dan return; tanpa break/continue/pass, tuple, atau builtin di luar daftar. Tidak ada kode yang sengaja salah sintaks di bank W12',
          'slots': slots}
    check(bp['difficulty_counts'] == {'D1': 8, 'D2': 8, 'D3': 4} and bp['max_points'] == 56 and std == 33, f'blueprint 8/8/4, 56, 33 menit ({bp["difficulty_counts"]}, S={S}, {std})')
    check(bp['format_counts'] == {'TF-1': 10, 'TF-2': 3, 'TF-3': 3, 'TF-4': 3, 'TF-5': 1}, f'format {bp["format_counts"]}')
    check(all(v >= 2 for v in bp['competency_counts'].values()), 'setiap kompetensi ≥ 2 slot (TQ-B)')
    dump('theory/blueprint.yaml', bp, '# W12 — blueprint ujian teori (OP-5, D-26)')
    return bp

def spec_of(sid):
    return [t for t in T if t[0] == sid][0][4]

def _prints(o, word):
    return sum(1 for l in o.split('\n') if l == word)

def verify_theory():
    """HITUNG: setiap kunci dan setiap pengecoh bernilai diturunkan dengan menjalankan kode di CPython desktop."""
    def V(sid): return load(f'theory/items/{sid}.yaml')['variants']
    def opt(v, k): return next(o['text'] for o in v['options'] if o['id'] == k)
    def others(v): return [unq(o['text']) for o in v['options'] if o['id'] != v['key']]
    # W12-F02: prasyarat "list tidak kosong" pada penjelasan s12 dijalankan: elemen pertama dari list kosong → IndexError
    for v, (nm, cmp_) in zip(V('s12'), (('suhu', '>'), ('jarak', '<'))):
        check('list tidak kosong' in v['explanation'], f's12 {v["variant_id"][-2:]}: penjelasan menyatakan prasyarat list tidak kosong')
        check(err_of(f'{nm} = []\nx = {nm}[0]\n') == 'IndexError', f's12: {nm}[0] pada list kosong → IndexError')
    for sid, lo, fmt_, dif, vs in T:
        for sp, v in zip(vs, V(sid)):
            vx = v['variant_id'][-2:]; kind = sp.get('kind')
            if kind == 'out':
                st, o, e = out(v['code'], v.get('input_lines', [])); check(st == 'OK', f'{sid} {vx}: program berjalan ({e[-60:]})')
                got = fmt(o); check(unq(opt(v, v['key'])) == got, f'{sid} {vx}: kunci {opt(v, v["key"])} = CPython {got!r}')
                check(got not in others(v), f'{sid} {vx}: tidak ada pengecoh yang sama dengan keluaran')
                for mcode in sp.get('models', []):
                    mst, mo, _ = out(mcode); mf = fmt(mo) if mst == 'OK' else None
                    check(mst == 'OK' and mf in others(v), f'{sid} {vx}: model miskonsepsi → {mf!r} adalah pengecoh')
            elif kind == 'last':
                st, o, _ = out(v['code']); got = o.split('\n')[-1]
                check(unq(opt(v, v['key'])) == got, f'{sid} {vx}: angka terakhir {got} = kunci'); check(got not in others(v), f'{sid} {vx}: pengecoh ≠ kunci')
                for mcode in sp['models']: check(out(mcode)[1].split('\n')[-1] in others(v), f'{sid} {vx}: model batas inklusif = pengecoh')
                check(str(len(o.split('\n'))) in others(v), f'{sid} {vx}: pengecoh "banyak angka" = {len(o.split(chr(10)))}')
            elif kind == 'count':
                st, o, _ = out(v['code']); n = _prints(o, sp['word'])
                check(st == 'OK' and unq(opt(v, v['key'])) == f'{n} kali', f'{sid} {vx}: {sp["word"]} dicetak {n} kali = kunci')
                for nm, mcode, want in sp['models']: check(_prints(out(mcode)[1], sp['word']) == want and f'{want} kali' in others(v), f'{sid} {vx}: model {nm} → {want} kali (pengecoh)')
                check(err_of(v['code']) is None, f'{sid} {vx}: program berhenti tanpa error (pengecoh "tidak pernah berhenti"/error salah)')
            elif kind == 'err':
                st, o, e = out(v['code']); tline = e.strip().splitlines()[-1].split(':')[0]
                lines = [int(x) for x in re.findall(r'line (\d+)', e)]
                check(tline == sp['err'][0] and lines and lines[-1] == sp['err'][1], f'{sid} {vx}: {tline} di baris {lines[-1] if lines else None} = kunci')
            elif kind == 'bug':
                diffs = []
                for o in v['options']:
                    call = unq(o['text'])
                    b = out(v['code'] + f'print({call})\n')[1]; f = out(sp['fixed'] + f'print({call})\n')[1]
                    diffs.append(b != f)
                check([L for L, dd in zip('abcd', diffs) if dd] == [v['key']], f'{sid} {vx}: hanya kasus uji kunci yang membedakan versi bug dan versi benar')
                check(not W.python_topic_errors(sp['fixed'], '12'), f'{sid} {vx}: versi benar subset W12')
            if 'trace' in sp:   # TF-5: instrumentasi kondisi while
                var, cond = sp['trace']
                inst = v['code'].replace(f'while {cond}:', f'while ({var} < 0 or True) and LOG({var}, {cond}):')
                logs = []
                ns = {'LOG': lambda val, c: (logs.append((val, c)), c)[1], 'print': lambda *a: logs.append(('print', ' '.join(str(x) for x in a)))}
                exec(compile(inst, 'p', 'exec'), ns)
                steps = [f'Memeriksa `{cond}` dengan `{var}` = {val} → {c}' for val, c in logs if val != 'print'] + [f'Mencetak `{c}`' for val, c in logs if val == 'print']
                check([it['text'] for it in v['items']] == steps, f'{sid} {vx}: urutan langkah = instrumentasi {steps}')
                check(v['display_order'] != ['A', 'B', 'C', 'D'], f'{sid} {vx}: urutan tampilan diacak')
            if 'answer' in sp:
                st, o, e = out(v['code']); check(st == 'OK' and o == v['accepted_answers'][0], f'{sid} {vx}: keluaran CPython {o!r} = kunci')
            if 'ranges' in sp:
                for (r, vals), o in zip(sp['ranges'], v['options']):
                    actual = ev(f'list({r})'); want = '[' + (vals or '') + ']'
                    is_true = actual == want if vals else actual == '[]'
                    check(is_true == (o['id'] in v['key']), f'{sid} {vx}: `{r}` → {actual}; pernyataan {"benar" if is_true else "salah"} sesuai kunci')
            if 'stmts' in sp:
                for (t, proof, expect, why), o in zip(sp['stmts'], v['options']):
                    code = v['code']
                    if proof == 'MOVE':
                        lines = code.split('\n'); i = lines.index('    return hasil')
                        moved = '\n'.join(lines[:i] + lines[i + 1:]).replace('            hasil.append(', 'HOLD', 1)
                        moved = moved.replace('HOLD', '            hasil.append(', 1)
                        ls = moved.split('\n'); k = max(n for n, l in enumerate(ls) if l.startswith('            hasil.append('))
                        ls.insert(k + 1, '        return hasil'); moved = '\n'.join(ls)
                        check(not W.python_topic_errors(moved, '12'), f'{sid} {vx}: model return di dalam for subset W12')
                        st, oo, e = out(moved + ('print(lulus(data, 75))\n' if 'lulus' in code else 'print(panjang(daftar, 4))\n'))
                    elif proof.startswith('#SELF'): st, oo, e = out(proof)
                    else: st, oo, e = out(code + proof)
                    kind_, want = expect.split(':', 1)
                    if kind_ == 'OUT': ok_ = st == 'OK' and oo.split('\n')[-1] == want
                    elif kind_ == 'NOTIN': ok_ = st == 'OK' and want not in oo.split('\n')
                    else: ok_ = st != 'OK' and e.strip().splitlines()[-1].startswith(want)
                    check(ok_, f'{sid} {vx}: bukti pernyataan {o["id"]} ({t[:45]}…) teramati {expect}')
                    check((why is None) == (o['id'] in v['key']), f'{sid} {vx}: status pernyataan {o["id"]} = kunci')
    # TF-2: kunci berbeda posisi antarvarian
    for sid in ('s06', 's15', 's18'):
        ks = [v['key'] for v in V(sid)]; check(ks[0] != ks[1] and len(ks[0]) == len(ks[1]) == 3, f'{sid}: tiga pernyataan benar, posisi kunci berbeda antarvarian {ks}')
