# ERD dan Rancangan Struktur Data
## Pencatatan Tugas & Aktivitas Mahasiswa

Aplikasi ini **tidak memakai database**. ERD di bawah adalah model data konseptual: entitas dan relasinya diwujudkan sebagai class Python, list, dictionary, dan `st.session_state`, bukan tabel database.

---

## 1. ERD Konseptual

```mermaid
erDiagram
    PRIORITAS ||--o{ KEGIATAN : "menentukan"
    KEGIATAN ||--o| TUGAS : "dispesialisasi menjadi"
    KEGIATAN ||--o| AKTIVITAS : "dispesialisasi menjadi"
    MATA_KULIAH ||--o{ TUGAS : "memiliki"
    ORGANISASI ||--o{ AKTIVITAS : "mengadakan"

    PRIORITAS {
        int level PK "1, 2, atau 3"
        string label "Tinggi, Sedang, Rendah"
    }
    KEGIATAN {
        int id PK "unik, dari id_berikutnya"
        string nama "tidak boleh kosong"
        string jenis "Tugas atau Aktivitas"
        date tenggat "dari teks DD-MM-YYYY"
        int prioritas FK "1 sampai 3"
        bool selesai "awal False"
        string sumber "kelas atau pribadi"
        string pencatat "nama mahasiswa yang mencatat"
    }
    TUGAS {
        int id PK, FK
        string mata_kuliah FK
    }
    AKTIVITAS {
        int id PK, FK
        string organisasi FK
    }
    MATA_KULIAH {
        string nama PK
        string hari "Senin sampai Kamis"
    }
    ORGANISASI {
        string nama PK
    }
```

### Penjelasan relasi

| Relasi | Kardinalitas | Wujud di kode |
|---|---|---|
| PRIORITAS – KEGIATAN | 1 prioritas dipakai 0..n kegiatan | Atribut `prioritas` (int) dan dict `LABEL_PRIORITAS` |
| KEGIATAN – TUGAS / AKTIVITAS | Generalisasi/spesialisasi (setiap kegiatan tepat salah satu) | Inheritance: `Tugas(Kegiatan)`, `Aktivitas(Kegiatan)` |
| MATA_KULIAH – TUGAS | 1 mata kuliah memiliki 0..n tugas | Atribut `mata_kuliah` (str) pada `Tugas` |
| ORGANISASI – AKTIVITAS | 1 organisasi mengadakan 0..n aktivitas | Atribut `organisasi` (str) pada `Aktivitas` |

MATA_KULIAH disimpan sebagai dict tetap `HARI_KULIAH` (nama mata kuliah ke hari kuliah) di `logika.py`; Tugas hanya boleh memakai nama dari dict ini. ORGANISASI tidak disimpan sebagai daftar tersendiri karena Aktivitas (rapat, mentoring) diisi bebas. Pilihan filter mata kuliah/organisasi diambil dari kegiatan yang ada dengan `set` (fungsi `ambil_kategori_unik()`), sehingga tidak ada nama ganda.

**Data turunan (tidak disimpan):** sisa hari, label urgensi, dan rekap progres selalu dihitung ulang dari data kegiatan setiap kali skrip dijalankan, supaya tidak pernah basi.

---

## 2. Diagram Class

```mermaid
classDiagram
    class Kegiatan {
        +int id
        +str nama
        +str jenis
        +date tenggat
        +int prioritas
        +bool selesai
        +str sumber
        +str pencatat
        +__init__(id_kegiatan, nama, jenis, tenggat, prioritas, sumber, pencatat)
        +sisa_hari(hari_ini) int
        +label_urgensi(hari_ini) str
        +tandai_selesai() bool
        +ambil_kategori() str
        +hari_kuliah() str
        +ke_dict(hari_ini) dict
    }
    class Tugas {
        +str mata_kuliah
        +__init__(id_kegiatan, nama, mata_kuliah, tenggat, prioritas, sumber, pencatat)
        +ambil_kategori() str
        +hari_kuliah() str
    }
    class Aktivitas {
        +str organisasi
        +__init__(id_kegiatan, nama, organisasi, tenggat, prioritas, sumber, pencatat)
        +ambil_kategori() str
    }
    Kegiatan <|-- Tugas
    Kegiatan <|-- Aktivitas
```

### Rincian method

| Method | Parameter | Nilai balik | Keterangan |
|---|---|---|---|
| `sisa_hari` | `hari_ini=None` | `int` | `(self.tenggat - hari_ini).days`. Bila `hari_ini` kosong, pakai `date.today()`. Parameter ini memudahkan pengujian. |
| `label_urgensi` | `hari_ini=None` | `str` | `"-"` bila selesai; selain itu Terlambat / Mendesak / Segera / Aman (lihat PRD F2) |
| `tandai_selesai` | – | `bool` | `True` bila status berubah; `False` bila sudah selesai sebelumnya |
| `ambil_kategori` | – | `str` | Di `Kegiatan` mengembalikan `"-"`; ditimpa (override) di `Tugas` (mengembalikan `mata_kuliah`) dan `Aktivitas` (mengembalikan `organisasi`) |
| `hari_kuliah` | – | `str` | Di `Kegiatan` mengembalikan `"-"`; ditimpa di `Tugas` dan mengembalikan hari dari `HARI_KULIAH` |
| `ke_dict` | `hari_ini=None` | `dict` | Satu baris tabel untuk pandas; memakai `ambil_kategori()` sehingga berlaku untuk kedua turunan |

Parameter id ditulis `id_kegiatan` agar tidak menimpa fungsi bawaan `id()`; atributnya tetap `self.id`. Atribut `pencatat` berisi nama dari isian "Nama kamu" di sidebar (data pribadi) atau dari kunci `"pencatat"` di `data_awal.py` (data kelas).

`Tugas.__init__` dan `Aktivitas.__init__` memanggil `super().__init__(...)` dengan `jenis` yang sudah ditetapkan (`"Tugas"` atau `"Aktivitas"`), sehingga atribut dan method induk dipakai ulang.

---

## 3. Fungsi di `logika.py`

| Fungsi | Parameter | Nilai balik | Fitur |
|---|---|---|---|
| `ubah_tanggal(teks)` | `str` `"DD-MM-YYYY"` | `date`; melempar `ValueError` bila salah | F1 |
| `validasi_input(nama, jenis, kategori, tanggal, prioritas)` | `str, str, str, str, int` | `list` pesan kesalahan (kosong = valid); Tugas wajib memakai mata kuliah dari `HARI_KULIAH` | F1 |
| `validasi_pencatat(nama_pencatat)` | `str` | `list` pesan kesalahan | F1 |
| `buat_kegiatan(id_kegiatan, nama, jenis, kategori, tenggat, prioritas, sumber, pencatat)` | – | objek `Tugas` atau `Aktivitas` | F1, pemuatan data awal |
| `simpan_kegiatan(daftar, indeks, kegiatan)` | `list, dict, Kegiatan` | – (menambah ke list dan dict) | F1 |
| `muat_data_awal(data_awal)` | `list` of `dict` | `tuple (daftar, indeks, id_berikutnya)` | Inisialisasi |
| `hitung_peringatan(daftar, hari_ini=None)` | `list` | `tuple (terlambat, mendesak)` | F2 |
| `ambil_pengingat(daftar, hari_ini=None)` | `list` | `list` kegiatan Terlambat dan Mendesak, urut tenggat | F2 |
| `teks_sisa_hari(sisa)` | `int` | `str`, misalnya `"besok"` atau `"terlambat 2 hari"` | F2 |
| `urutkan_tenggat(daftar)` | `list` | `list` baru yang terurut (rekursif) | F3 |
| `gabung(kiri, kanan)` | `list, list` | `list` gabungan terurut | F3 |
| `filter_kegiatan(daftar, kata_kunci, jenis, status, kategori="Semua", hari_ini=None)` | – | `list` hasil filter | F4 |
| `cocok_status(kegiatan, status, hari_ini=None)` | – | `bool` | F4 |
| `ambil_id(pilihan)` | `str` `"id - nama"` | `int` atau `None` | F4 |
| `ambil_kategori_unik(daftar)` | `list` | `list` terurut dari isi `set` | F4 |
| `hapus_kegiatan(daftar, indeks, id_kegiatan)` | `list, dict, int` | `bool` | F4 |
| `hitung_rekap(daftar, hari_ini=None)` | `list` | `tuple (total, selesai, terlambat, persen, per_kategori)` | F5 |
| `ubah_rekap_ke_tabel(per_kategori)` | `dict` | `list` of `dict` untuk tabel rekap | F5 |
| `kunci_data_kelas(data)` | `dict` | `str`: nama, kategori, dan tenggat digabung dengan tanda garis tegak | Penyimpanan |
| `ubah_ke_simpanan(daftar, id_berikutnya, pencatat, data_awal)` | – | `dict` simpanan untuk localStorage | Penyimpanan |
| `muat_simpanan(simpanan, data_awal)` | `dict, list` | `tuple (daftar, indeks, id_berikutnya, pencatat)` atau `None` bila rusak | Penyimpanan |
| `hitung_progres_kumulatif(daftar)` | `list` | `list` of `dict` `{"Tanggal", "Total", "Selesai"}` kumulatif per tanggal tenggat, untuk grafik garis | F5 |
| `ubah_ke_tabel(daftar, hari_ini=None)` | `list` | `list` of `dict` untuk `pd.DataFrame` | F2–F5 |

### Konstanta

```python
JENIS_KEGIATAN = ("Tugas", "Aktivitas")                       # tuple, tidak berubah
LABEL_PRIORITAS = {1: "Tinggi", 2: "Sedang", 3: "Rendah"}     # dict
BATAS_MENDESAK = 2                                            # hari
BATAS_SEGERA = 7                                              # hari
PILIHAN_STATUS = ("Semua", "Belum Selesai", "Selesai",
                  "Terlambat", "Mendesak", "Segera", "Aman")
HARI_KULIAH = {                                               # dict mata kuliah -> hari
    "Bahasa Indonesia": "Senin",
    "Organisasi dan Arsitektur Komputer": "Senin",
    "Literasi Digital dan Pembentukan Karakter": "Selasa",
    "Matematika Komputer": "Rabu",
    "Dasar-Dasar Pemrograman": "Rabu",
    "Sistem Operasi": "Kamis",
    "Desain UI/UX": "Kamis",
}
DAFTAR_MATA_KULIAH = tuple(HARI_KULIAH)                       # tuple nama mata kuliah
BATAS_DAFTAR_PENGINGAT = 5                                    # nama di pengingat
```

---

## 4. Struktur `st.session_state`

Streamlit menjalankan ulang seluruh skrip setiap kali pengguna berinteraksi. Data yang harus bertahan selama sesi disimpan di `st.session_state`:

| Kunci | Tipe | Isi | Dibuat oleh |
|---|---|---|---|
| `daftar_kegiatan` | `list[Kegiatan]` | Semua objek kegiatan (kelas + pribadi) | `inisialisasi_data()` |
| `indeks` | `dict[int, Kegiatan]` | Akses cepat objek berdasarkan id | `inisialisasi_data()` |
| `id_berikutnya` | `int` | Id untuk kegiatan baru berikutnya | `inisialisasi_data()` |
| `nama_pencatat` | `str` | Isian "Nama kamu" di sidebar (key widget) | `st.text_input` |
| `konfirmasi_hapus` | `int` atau `None` | Id kegiatan yang menunggu konfirmasi hapus | `aksi_minta_hapus()` |
| `pesan` | `tuple` atau `None` | Pesan sukses/info/error dari callback tombol, tampil sekali | `simpan_pesan()` |
| `data_browser_dimuat` | `bool` | `True` setelah browser mengirim isi localStorage (sekali per sesi) | `terapkan_data_browser()` |
| `penyimpanan_browser` | state komponen | Isi localStorage yang dikirim browser (`tersimpan`) | komponen di `penyimpanan.py` |

`daftar_kegiatan` dan `indeks` menunjuk ke **objek yang sama**. Karena itu, `indeks[5].tandai_selesai()` langsung mengubah objek yang juga ada di list. Saat menghapus, objek harus dikeluarkan dari keduanya (`hapus_kegiatan()`).

```mermaid
flowchart LR
    DA["data_awal.py<br/>DATA_AWAL_KELAS<br/>(list of dict)"] -->|"inisialisasi_data()<br/>sekali per sesi"| SS
    subgraph SS["st.session_state"]
        L["daftar_kegiatan<br/>[obj1, obj2, obj3, ...]"]
        D["indeks<br/>{1: obj1, 2: obj2, ...}"]
        N["id_berikutnya<br/>int"]
    end
    F["Form Tambah (F1)"] -->|"objek baru, sumber=pribadi"| L
    F --> D
    F --> N
    L --> T["ubah_ke_tabel()<br/>list of dict"]
    T --> P["pandas DataFrame<br/>st.dataframe"]
    SS -->|"ubah_ke_simpanan()<br/>setiap run"| LS[("localStorage browser<br/>antideadline-kegiatan-v1")]
    LS -->|"muat_simpanan()<br/>sekali saat sesi baru"| SS
```

Isi localStorage (`ubah_ke_simpanan()`):

```python
{
    "versi": 1,
    "id_berikutnya": 7,
    "pencatat": "Budi",
    "kegiatan": [
        {"id": 2, "nama": "Presentasi kelompok", "jenis": "Tugas",
         "kategori": "Organisasi dan Arsitektur Komputer", "tenggat": "04-12-2026",
         "prioritas": 2, "sumber": "kelas", "pencatat": "Pengelola kelas", "selesai": True},
        # ...
    ],
    "kelas_dikenal": ["Presentasi kelompok|Organisasi dan Arsitektur Komputer|04-12-2026", ...],
}
```

---

## 5. Contoh Data Awal (`data_awal.py`)

Ditulis sebagai list of dictionary agar mudah diedit oleh siapa pun di kelas:

```python
DATA_AWAL_KELAS = [
    {"nama": "Proyek Akhir DDP: dokumen rancangan", "jenis": "Tugas",
     "kategori": "Dasar-Dasar Pemrograman", "tenggat": "07-12-2026", "prioritas": 1,
     "pencatat": "Pengelola kelas"},
    {"nama": "Presentasi kelompok", "jenis": "Tugas",
     "kategori": "Organisasi dan Arsitektur Komputer", "tenggat": "04-12-2026", "prioritas": 2,
     "pencatat": "Pengelola kelas"},
    {"nama": "Laporan kelompok", "jenis": "Tugas",
     "kategori": "Sistem Operasi", "tenggat": "10-12-2026", "prioritas": 2,
     "pencatat": "Pengelola kelas"},
]
```

Isi di atas hanya contoh format; daftar sebenarnya diisi kelompok sesuai tugas kelas TI01-Siang. Setiap dict diubah menjadi objek dengan `buat_kegiatan(..., sumber="kelas")`.

## 6. Contoh Baris Tabel (`ke_dict()`)

```python
{
    "ID": 1,
    "Nama": "Proyek Akhir DDP: dokumen rancangan",
    "Jenis": "Tugas",
    "Mata Kuliah/Organisasi": "Dasar-Dasar Pemrograman",
    "Hari Kuliah": "Rabu",
    "Tenggat": "07-12-2026",
    "Sisa Hari": 7,
    "Prioritas": "Tinggi",
    "Urgensi": "Segera",
    "Status": "Belum Selesai",
    "Dicatat Oleh": "Pengelola kelas",
    "Sumber": "kelas",
}
```

## 7. Struktur Nilai Balik `hitung_rekap()`

```python
(
    6,          # total
    2,          # selesai
    1,          # terlambat
    33.3,       # persen, dibulatkan 1 desimal
    {           # per_kategori
        "Dasar-Dasar Pemrograman": {"total": 2, "selesai": 1},
        "Sistem Operasi": {"total": 1, "selesai": 0},
        "Himpunan Mahasiswa": {"total": 3, "selesai": 1},
    },
)
```
