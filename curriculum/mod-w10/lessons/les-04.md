---
lesson_id: mod-w10.les-04
practice_id: mod-w10.prac-04
module_id: mod-w10
content_version: "1.1"   # TPL-17 minor: bool() pada list dan dict kosong (W10-F02)
title: "List dan Dict: Indeks, append, Kunci, dan Urutan Sisipan"
language: id
duration_minutes: 35        # materi 25 + latihan terbimbing 10
competencies: [comp-w10-list-01, comp-w10-dict-01]
prerequisites: [mod-w10.les-03]
bridges: [KA-06]            # KA-06.2 untuk list: A[1] (W8) ↔ a[0] (Python)
accessibility:
  diagrams:
    - id: dg-w10-06
      alt: "List sebagai deretan kotak bernomor dan dict sebagai pasangan label-isi."
      long_description: >
        Kiri: list jadwal berisi tiga kotak berderet, "Senin", "Rabu",
        "Jumat", dengan indeks 0, 1, 2 di atasnya; panah append menambah
        kotak keempat "Sabtu" di ujung kanan. Kanan: dict nilai berupa tiga
        baris pasangan, kunci "mtk" ke 80, kunci "ipa" ke 75, kunci "ips"
        ke 90; isi diambil lewat kunci, bukan nomor.
  tables_with_core_data: ["Tabel operasi list", "Tabel jembatan indeks W8 untuk list", "Tabel operasi dict", "Tabel list vs dict", "Tabel miskonsepsi"]
  english_terms: [list, element, append, mutable, dictionary, key, value, key-value pair, insertion order, membership, KeyError]
---

# Pelajaran 4 — List dan Dict: Indeks, append, Kunci, dan Urutan Sisipan

## Tujuan pelajaran

Setelah pelajaran ini kamu dapat:

1. Membuat **list**, mengambil elemennya dengan indeks dan slicing,
   menambah elemen dengan `append()`, menghitung elemen dengan `len()`, dan
   memeriksa keanggotaan dengan `in`.
2. Menjelaskan bahwa list **dapat diubah** (berbeda dari teks), dan
   memakai list hasil `split()`.
3. Membuat **dict**, mengambil nilai lewat **kunci**, mengubah nilai, dan
   menambah pasangan baru.
4. Memakai `keys()`, `values()`, `len()`, dan `in` pada dict, serta
   menjelaskan **urutan sisipan**.
5. Memilih list atau dict sesuai bentuk data.

## Mengapa ini penting?

Variabel biasa hanya menyimpan satu nilai. Data nyata sering berupa
**kumpulan**: daftar hobi, nilai beberapa mata pelajaran, stok beberapa
barang. Python menyediakan dua wadah utama. **List** menyimpan nilai
berurutan yang diakses dengan nomor. **Dict** menyimpan pasangan
*kunci → nilai* yang diakses dengan nama. Di W12 kamu akan mengolah semua
isi list dan dict dengan perulangan, dan di capstone W16 rekap menit per
modul disimpan dalam dict dengan urutan sisipan.

## 1. List: kumpulan nilai berurutan

*Deskripsi diagram dg-w10-06:* list `["Senin", "Rabu", "Jumat"]` berindeks
0–2; `append("Sabtu")` menambah di ujung; dict `{"mtk": 80, "ipa": 75,
"ips": 90}` diakses lewat kunci.

List ditulis dengan kurung siku; elemennya dipisah koma. Elemen boleh
bertipe apa pun.

```python
jadwal = ["Senin", "Rabu", "Jumat"]
print(jadwal)
print(len(jadwal))
print(jadwal[0], jadwal[-1])
print(jadwal[1:])
```

```text
['Senin', 'Rabu', 'Jumat']
3
Senin Jumat
['Rabu', 'Jumat']
```

Perhatikan cara Python **mencetak list**: kurung siku, dan teks memakai
tanda kutip satu. Bentuk ini perlu ditiru persis bila sebuah test
membandingkan keluaran list.

### Indeks list: jembatan dari W8 lagi

Aturan indeks list sama dengan teks (pelajaran 2): mulai **0**.

| Yang dimaksud | W8 (kertas) | Python | Untuk `jadwal` |
|---|---|---|---|
| Elemen pertama | `A[1]` | `a[0]` | `"Senin"` |
| Elemen kedua | `A[2]` | `a[1]` | `"Rabu"` |
| Elemen terakhir dari n | `A[n]` | `a[n - 1]` atau `a[-1]` | `"Jumat"` |

Indeks di luar jangkauan (`jadwal[3]`) menimbulkan `IndexError`. Slicing
(`jadwal[1:]`) menghasilkan **list baru** dan tidak pernah IndexError.

### Operasi list W10

| Operasi | Contoh (`jadwal` di atas) | Hasil | Catatan |
|---|---|---|---|
| Panjang | `len(jadwal)` | `3` | Jumlah **elemen**, bukan jumlah huruf |
| Ambil | `jadwal[1]` | `"Rabu"` | |
| Potongan | `jadwal[:2]` | `['Senin', 'Rabu']` | List baru |
| Keanggotaan | `"Rabu" in jadwal` | `True` | Membandingkan elemen utuh |
| Keanggotaan | `"Rab" in jadwal` | `False` | `"Rab"` bukan elemen (berbeda dengan `in` pada teks) |
| Tambah | `jadwal.append("Sabtu")` | list menjadi 4 elemen | Menambah di **akhir** |
| Ubah elemen | `jadwal[0] = "Selasa"` | elemen pertama diganti | |
| Kosong? | `bool(jadwal)`, `bool([])` | `True`, `False` | Hanya list kosong bernilai `False`; isi tidak dibaca (`bool([0])` → `True`) |

### List dapat diubah

Berbeda dengan teks, list **dapat diubah** (*mutable*). `append()`
mengubah list itu sendiri, tanpa perlu `jadwal = ...`. Pemberian nilai ke
indeks (`jadwal[0] = "Selasa"`) juga mengubah list.

```python
jadwal = ["Senin", "Rabu", "Jumat"]
jadwal.append("Sabtu")
jadwal[0] = "Selasa"
print(jadwal)
print(len(jadwal), jadwal[-1])
```

```text
['Selasa', 'Rabu', 'Jumat', 'Sabtu']
4 Sabtu
```

| Teks (`str`) | List |
|---|---|
| `nama.upper()` menghasilkan teks **baru**; `nama` tetap | `daftar.append(x)` mengubah `daftar` itu sendiri |
| `nama[0] = "B"` → `TypeError` (teks tidak dapat diubah) | `daftar[0] = "B"` sah |

### List dari `split()`

`split()` menghasilkan list teks. Bila perlu berhitung, konversi elemen
yang dibutuhkan satu per satu (di W10 jumlah elemennya tetap; mengolah
semua elemen dengan perulangan adalah W12).

```python
baris = "12,7,30"
angka = baris.split(",")
print(angka)
print(int(angka[0]) + int(angka[2]))
angka.append("5")
print(len(angka), angka)
```

```text
['12', '7', '30']
42
4 ['12', '7', '30', '5']
```

Elemen list `angka` adalah **teks** (`'12'`, dengan tanda kutip), bukan
bilangan.

## 2. Dict: pasangan kunci → nilai

**Dict** (*dictionary*, kamus) menyimpan **pasangan** kunci dan nilai.
Ditulis dengan kurung kurawal; setiap pasangan `kunci: nilai`, dipisah
koma. Nilai diambil lewat **kunci**, bukan nomor urut.

```python
nilai = {"mtk": 80, "ipa": 75, "ips": 90}
print(nilai)
print(nilai["ipa"])
print(len(nilai))
```

```text
{'mtk': 80, 'ipa': 75, 'ips': 90}
75
3
```

### Mengubah dan menambah

Pemberian nilai ke `d[kunci]` punya dua arti, bergantung pada apakah
kuncinya **sudah ada**:

| Keadaan | Kode | Akibat |
|---|---|---|
| Kunci sudah ada | `nilai["ipa"] = 85` | Nilai lama **diganti**; posisi kunci tetap |
| Kunci belum ada | `nilai["seni"] = 70` | Pasangan baru **ditambah di akhir** |
| Membaca kunci yang tidak ada | `nilai["bahasa"]` | **`KeyError`** |

Kunci dalam satu dict selalu **unik**: tidak mungkin ada dua pasangan
dengan kunci `"ipa"`.

```python
nilai = {"mtk": 80, "ipa": 75, "ips": 90}
nilai["ipa"] = 85
nilai["seni"] = 70
print(nilai)
```

```text
{'mtk': 80, 'ipa': 85, 'ips': 90, 'seni': 70}
```

`"ipa"` tetap di posisi kedua walaupun nilainya diubah terakhir. `"seni"`
yang baru muncul di akhir.

### Urutan sisipan

Dict Python **mempertahankan urutan sisipan**: kunci tampil sesuai urutan
**pertama kali** ditambahkan. Mengubah nilai sebuah kunci tidak
memindahkannya. Sifat ini dijamin sejak Python 3.7, jadi berlaku untuk
semua versi yang dipakai kursus (3.10 ke atas). Capstone W16 memakai sifat
ini untuk menyusun laporan per modul sesuai urutan kemunculan pertama
(KA-10.3).

### `keys()`, `values()`, dan `in`

```python
stok = {"sapu": 4, "ember": 6}
print(stok.keys())
print(stok.values())
print("ember" in stok)
print(6 in stok)
print(6 in stok.values())
```

```text
dict_keys(['sapu', 'ember'])
dict_values([4, 6])
True
False
True
```

- `keys()` menghasilkan kumpulan kunci; `values()` kumpulan nilai. Python
  mencetaknya dengan bentuk `dict_keys([...])` dan `dict_values([...])`,
  dalam urutan sisipan.
- `in` pada dict memeriksa **kunci**, bukan nilai. `6 in stok` bernilai
  `False` karena 6 adalah nilai. Untuk memeriksa nilai, pakai
  `6 in stok.values()`.
- Memeriksa dengan `in` dulu adalah cara aman untuk menghindari `KeyError`;
  di W11 hasil pemeriksaan ini dipakai untuk memilih langkah.

```python
# SENGAJA-SALAH: membaca kunci yang belum ada
stok = {"sapu": 4, "ember": 6}
print(stok["kain"])
```

```text
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    print(stok["kain"])
KeyError: 'kain'
```

### Nilai dict boleh list

```python
siswa = {"nama": "Lina", "hobi": ["tari", "voli"]}
siswa["hobi"].append("musik")
print(siswa)
print(len(siswa["hobi"]))
```

```text
{'nama': 'Lina', 'hobi': ['tari', 'voli', 'musik']}
3
```

`siswa["hobi"]` adalah list, sehingga `append()` dapat dipanggil padanya.

## 3. List atau dict?

| Bentuk data | Pilihan | Alasan |
|---|---|---|
| Urutan penting, nilai sejenis (antrean, daftar hobi) | List | Akses dengan posisi; `append` menambah di akhir |
| Setiap nilai punya nama/label (nilai per mapel, stok per barang) | Dict | Akses dengan nama kunci; kunci unik |
| Riwayat semua catatan, termasuk yang berulang | List | Menyimpan setiap catatan |
| Nilai **terakhir** per label | Dict | Pemberian nilai ke kunci yang ada mengganti nilai lama |

Dua baris terakhir menunjukkan perbedaan penting. Bila tiga catatan
`ipa 70`, `mtk 80`, `ipa 85` disimpan di **list**, ketiganya tetap ada.
Bila disimpan di **dict** dengan kunci mapel, `ipa` hanya punya satu nilai,
yaitu yang terakhir (`85`).

## 4. Contoh terbimbing

**Soal:** Program sudah berisi dict jadwal piket
`{"Senin": "Ani", "Selasa": "Bayu"}`. Satu baris masukan berisi hari dan
nama petugas, dipisah `=`, misalnya `Rabu=Citra`. Tambahkan atau perbarui
jadwal sesuai masukan, lalu tampilkan jadwal, daftar hari (`keys()`), dan
banyak hari.

**Penyelesaian:**

1. `split("=")` memecah baris menjadi list dua teks; `strip()` setiap
   bagian.
2. `jadwal[hari] = nama`: bila hari sudah ada, petugasnya diganti dan
   posisinya tetap; bila belum, pasangan baru ditambah di akhir.

```python
jadwal = {"Senin": "Ani", "Selasa": "Bayu"}
bagian = input().split("=")
jadwal[bagian[0].strip()] = bagian[1].strip()
print(jadwal)
print(jadwal.keys())
print(len(jadwal))
```

| Masukan | Keluaran baris pertama | Banyak hari |
|---|---|---|
| `Rabu=Citra` | `{'Senin': 'Ani', 'Selasa': 'Bayu', 'Rabu': 'Citra'}` | `3` |
| ` Senin = Dodi ` | `{'Senin': 'Dodi', 'Selasa': 'Bayu'}` | `2` |

Masukan kedua mengubah petugas hari Senin; `"Senin"` tetap di posisi
pertama. Tanpa `strip()`, kuncinya menjadi `" Senin "` (dengan spasi),
sehingga Python menambah pasangan baru alih-alih memperbarui `"Senin"`.

## 5. Miskonsepsi umum

| Miskonsepsi | Yang benar |
|---|---|
| "Elemen pertama list adalah `daftar[1]`" | `daftar[0]` (W8 `A[1]` = Python `a[0]`) |
| "`append` menambah di awal" | Di **akhir**; elemen terakhir menjadi yang baru |
| "`daftar = daftar.append(x)` perlu ditulis" | `append` mengubah list langsung, dan hasil pemanggilannya **bukan** list; menulis `daftar = daftar.append(x)` justru menghilangkan list. Cukup `daftar.append(x)` |
| "`len(daftar)` menghitung huruf" | Menghitung **elemen** |
| "Elemen hasil `split` adalah bilangan" | Elemennya teks; konversi dengan `int()` |
| "Mengubah nilai kunci memindahkannya ke akhir" | Posisi tetap; hanya kunci **baru** yang ditambah di akhir |
| "Dict boleh punya dua kunci sama" | Kunci unik; pemberian nilai ke kunci yang ada mengganti nilainya |
| "`6 in d` memeriksa nilai dict" | `in` pada dict memeriksa kunci |
| "`d["x"] = 1` gagal bila `"x"` belum ada" | Menambah pasangan baru; yang gagal (KeyError) adalah **membaca** kunci yang tidak ada |

## 6. Latihan terbimbing (`mod-w10.prac-04`, tidak dinilai)

1. Diketahui `rak = ["novel", "komik", "atlas", "kamus"]`. Tentukan:
   (a) `rak[0]` (b) `rak[-2]` (c) `rak[1:3]` (d) `len(rak)`
   (e) `"kom" in rak` (f) padanan Python untuk W8 `A[3]`.
2. Lanjutan nomor 1: setelah `rak.append("ensiklopedia")` lalu
   `rak[1] = "majalah"`, tuliskan isi `rak` dan `len(rak)`.
3. Diketahui `harga = {"gula": 15000, "garam": 4000}`. Tuliskan isi `harga`
   setelah `harga["minyak"] = 20000` lalu `harga["gula"] = 16000`.
4. Lanjutan nomor 3: tentukan (a) `"garam" in harga` (b) `4000 in harga`
   (c) `len(harga)` (d) `harga.keys()`
5. Tiga catatan belanja: `gula 2`, `teh 1`, `gula 3`. Apa isi list jumlah
   dan isi dict jumlah per barang (nilai terakhir)?

## 7. Cek pemahaman (tidak dinilai)

- Mengapa `nama.upper()` perlu disimpan ulang, tetapi `daftar.append(x)`
  tidak?
- Kapan kamu memilih dict dibandingkan list?

## Pembahasan latihan (ditampilkan setelah pelajar mencoba)

1. (a) `"novel"` (b) `"atlas"` (c) `['komik', 'atlas']` (d) `4`
   (e) `False` (bukan elemen utuh) (f) `rak[2]` (`"atlas"`).
2. `['novel', 'majalah', 'atlas', 'kamus', 'ensiklopedia']`, panjang `5`.
3. `{'gula': 16000, 'garam': 4000, 'minyak': 20000}`.
4. (a) `True` (b) `False` (kunci, bukan nilai) (c) `3`
   (d) `dict_keys(['gula', 'garam', 'minyak'])`.
5. List: `[2, 1, 3]`; dict: `{'gula': 3, 'teh': 1}`.

Cek pemahaman: (1) teks tidak dapat diubah, sehingga `upper()` membuat teks
baru; list dapat diubah, sehingga `append()` mengubah list itu sendiri.
(2) Ketika setiap nilai punya label unik dan kamu perlu mengaksesnya
lewat label, bukan lewat posisi.

## Ringkasan

- List: `[a, b, c]`; indeks mulai 0; slicing menghasilkan list baru;
  `len`, `in`, `append` (di akhir); list dapat diubah.
- `split()` menghasilkan list teks.
- Dict: `{k: v}`; ambil `d[k]`; `d[k] = v` mengubah (kunci ada) atau
  menambah di akhir (kunci baru); membaca kunci yang tidak ada → `KeyError`.
- Urutan sisipan dipertahankan; `keys()`, `values()`; `in` memeriksa kunci.
- `bool()` pada list atau dict bernilai `False` hanya bila kosong (`[]`,
  `{}`); `bool({"a": 0})` bernilai `True` (aturan nilai kosong, pelajaran 1).

## Glosarium

| Istilah | Bahasa Inggris | Arti |
|---|---|---|
| Daftar (list) | list | Kumpulan nilai berurutan, ditulis `[ ]`, dapat diubah |
| Elemen | element | Satu nilai di dalam list |
| Indeks | index | Nomor posisi elemen, dimulai dari 0 |
| Kamus (dict) | dictionary (`dict`) | Kumpulan pasangan kunci → nilai, ditulis `{ }` |
| Kunci | key | Label unik untuk mengambil nilai di dict |
| Urutan sisipan | insertion order | Urutan kunci sesuai pertama kali ditambahkan |
| Dapat diubah | mutable | Sifat list dan dict: isinya dapat diganti tanpa membuat nilai baru |
| Galat (error) | error | Di sini `IndexError` (indeks list) dan `KeyError` (kunci dict) |
