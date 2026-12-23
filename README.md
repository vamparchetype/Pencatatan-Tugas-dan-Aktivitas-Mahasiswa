# Pencatatan Tugas & Aktivitas Mahasiswa

Aplikasi web Python + Streamlit untuk mencatat tugas kuliah dan aktivitas organisasi dalam satu tempat, supaya tidak ada tenggat yang terlewat. Proyek Akhir mata kuliah Dasar-Dasar Pemrograman (KMIE11002TI), STT Terpadu Nurul Fikri.

**Tautan aplikasi:** https://pencatatan-tugas-dan-aktivitas-mahasiswa.streamlit.app

> Status: versi pertama selesai dan lolos 67 tes otomatis (Minggu 12).

---

## Fitur

| No | Fitur | Keterangan |
|---|---|---|
| 1 | Tambah Tugas & Aktivitas | Tugas: pilih salah satu dari 7 mata kuliah (lihat jadwal di bawah). Aktivitas seperti rapat atau mentoring: isi bebas, tenggat hari apa saja. Lalu isi nama, pilih tenggat dari kalender, dan prioritas 1–3. Nama pencatat diambil dari isian **Nama kamu** di sidebar. Input salah ditolak dengan pesan yang jelas. |
| 2 | Status Tenggat Otomatis | Sisa hari dan label urgensi: Terlambat, Mendesak (≤ 2 hari), Segera (≤ 7 hari), Aman. Pengingat di atas halaman menyebut nama kegiatan yang terlambat dan mendesak. |
| 3 | Urutkan Berdasarkan Tenggat | Merge sort rekursif; tenggat terdekat di atas, prioritas sebagai pembanding kedua. |
| 4 | Cari, Filter, Tandai Selesai, Hapus | Cari dengan kata kunci; saring per jenis, status, dan mata kuliah/organisasi. Hapus selalu meminta konfirmasi. |
| 5 | Rekap Progres | Total, selesai, terlambat, persentase, grafik garis progres (biru: total kegiatan, ungu: selesai), dan progres per mata kuliah/organisasi. |

Prioritas: **1 = Tinggi, 2 = Sedang, 3 = Rendah**.

Jadwal mata kuliah TI01-Siang:

| Hari | Mata kuliah |
|---|---|
| Senin | Bahasa Indonesia; Organisasi dan Arsitektur Komputer |
| Selasa | Literasi Digital dan Pembentukan Karakter |
| Rabu | Matematika Komputer; Dasar-Dasar Pemrograman |
| Kamis | Sistem Operasi; Desain UI/UX |

## Cara Pakai

1. Buka tautan aplikasi. Daftar tugas bersama kelas TI01-Siang sudah tampil.
2. Isi **Nama kamu** di sidebar. Nama ini dicatat di kolom "Dicatat Oleh" pada setiap kegiatan yang kamu tambahkan.
3. Pindah halaman lewat menu di sidebar (klik langsung) atau tombol hamburger ☰ di samping judul. Tombol hamburger berguna di HP saat sidebar tertutup.
4. Pilih **Tambah Kegiatan** untuk mencatat tugas atau aktivitas sendiri.
5. Pilih **Daftar Kegiatan** untuk melihat urutan tenggat, mencari, menyaring, menandai selesai, atau menghapus.
6. Pilih **Rekap Progres** untuk melihat ringkasan dan grafik progres.

> **Catatan penyimpanan:** aplikasi tidak memakai database. Kegiatan yang kamu tambahkan, status selesai, penghapusan, dan isian **Nama kamu** tersimpan otomatis di browser (localStorage), jadi tetap ada setelah refresh atau tab ditutup. Data ini hanya ada di browser dan perangkat yang kamu pakai, tidak terbawa ke perangkat lain. Tugas kelas baru yang ditambahkan di `data_awal.py` tetap muncul; tugas kelas yang sudah kamu hapus tidak kembali.

Tenggat dipilih dari kalender dan ditampilkan sebagai `DD-MM-YYYY`, misalnya `07-12-2026`.

## Menjalankan di Komputer Sendiri

Prasyarat: Python 3.10 atau lebih baru.

```bash
git clone https://github.com/vamparchetype/Pencatatan-Tugas-dan-Aktivitas-Mahasiswa.git
cd Pencatatan-Tugas-dan-Aktivitas-Mahasiswa
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi terbuka di `http://localhost:8501`.

Menjalankan tes (logika dan antarmuka, tanpa browser):

```bash
python -m unittest discover -s tests -t .
```

## Deploy ke Streamlit Community Cloud

1. Pastikan repositori GitHub publik dan berisi `app.py` serta `requirements.txt`.
2. Masuk ke https://share.streamlit.io dengan akun GitHub.
3. Pilih **Create app**, lalu pilih repositori ini, branch `main`, dan file `app.py`.
4. Atur subdomain menjadi `pencatatan-tugas-dan-aktivitas-mahasiswa`, lalu **Deploy**.
5. Setiap push ke `main` akan men-deploy ulang aplikasi secara otomatis.

## Memperbarui Daftar Tugas Kelas

Daftar tugas bersama kelas ditulis di `data_awal.py` sebagai list of dictionary:

```python
{"nama": "Laporan kelompok", "jenis": "Tugas",
 "kategori": "Sistem Operasi", "tenggat": "10-12-2026", "prioritas": 2,
 "pencatat": "Pengelola kelas"},
```

Data kelas hanya berisi Tugas, dan `kategori` harus sama persis dengan nama di `HARI_KULIAH` (`logika.py`). Daftar mata kuliah dan harinya juga diubah di `HARI_KULIAH`. Tambah atau ubah entri, lalu commit dan push. Aplikasi ter-deploy ulang dengan daftar baru.

## Struktur Repositori

```
Pencatatan-Tugas-dan-Aktivitas-Mahasiswa/
├── app.py            # titik masuk: menu sidebar, tombol hamburger, pengingat
├── tampilan.py       # daftar halaman (menu), data sesi, pesan, pengingat
├── penyimpanan.py    # simpan dan muat data di browser (localStorage)
├── app_pages/
│   ├── daftar.py     # halaman Daftar Kegiatan
│   ├── tambah.py     # halaman Tambah Kegiatan
│   └── rekap.py      # halaman Rekap Progres (metrik, grafik garis, tabel)
├── logika.py         # class Kegiatan, Tugas, Aktivitas dan fungsi logika
├── data_awal.py      # daftar tugas bersama kelas
├── requirements.txt  # library untuk deploy: streamlit, pandas
├── .streamlit/
│   └── config.toml   # tema (docs/DESIGN.md)
├── tests/
│   ├── test_logika.py  # uji logika per kasus uji requirement.md
│   └── test_app.py     # uji antarmuka dengan st.testing.v1.AppTest
├── requirement.md    # kebutuhan fungsional, non-fungsional, kasus uji
├── README.md
└── docs/
    ├── PRD.md        # product requirements document
    ├── ERD.md        # ERD, diagram class, struktur session_state
    └── FLOWCHART.md  # alur utama dan flowchart tiap fitur
```

## Penerapan Konsep DDP

| Konsep | Wujud di aplikasi |
|---|---|
| Variabel, tipe data, operator | Konversi teks tanggal ke `int`; hitung sisa hari dan persentase |
| Percabangan | Validasi input; label urgensi bertingkat |
| Perulangan | Pencarian, filter, rekap, pembuatan tabel |
| List, dict, tuple, set | `daftar_kegiatan` (list), `indeks` (dict), nilai balik `hitung_rekap()` (tuple), mata kuliah unik (set) |
| Fungsi | Semua logika di fungsi berparameter dengan nilai balik |
| Modul | `app.py`, `tampilan.py`, `penyimpanan.py`, `app_pages/`, `logika.py`, `data_awal.py` |
| Class dan objek | `Kegiatan` dengan atribut dan method |
| Inheritance (nilai tambah) | `Tugas` dan `Aktivitas` turunan `Kegiatan` |
| Rekursif (nilai tambah) | `urutkan_tenggat()` dengan merge sort |

Rincian lengkap ada di [docs/PRD.md](docs/PRD.md).

## Tim – Kelompok 15 AntiDeadline (TI01-Siang)

| Anggota | NIM | Peran | Kode yang ditulis |
|---|---|---|---|
| Rava Melvino Nevada | 0110226151 | Analis dan Perancang | `validasi_input()`, `ubah_tanggal()` |
| Wahyu Surya Pratama | 0110226058 | Pengembang Logika | Class `Kegiatan`, `Tugas`, `Aktivitas`; `urutkan_tenggat()` |
| Faatih Syafiq Al Ma'ruf | 0110226055 | Pengembang Antarmuka dan Deploy | `filter_kegiatan()`; `inisialisasi_data()`, `tampilkan_form_tambah()` |
| Syeikhal Islami | 0110226041 | Penguji dan Dokumentasi | `hitung_rekap()`, `ubah_ke_tabel()` |

Dosen pengampu: Pudy Prima, S.T., M.Kom.

## Referensi

1. Faatih Syafiq Al Ma'ruf, 2026, *NezTracker – Pantau Tugas Mahasiswa*, https://nez-tracker.vercel.app/
2. Streamlit Docs, *Deploy your app*, https://docs.streamlit.io/deploy
3. Streamlit Docs, *Session State*, https://docs.streamlit.io/develop/api-reference/caching-and-state/st.session_state
4. RPS Dasar-Dasar Pemrograman KMIE11002TI, STT Terpadu Nurul Fikri, 2026-1

## Penggunaan Asisten AI

Sesuai ketentuan tugas, penggunaan AI dicantumkan di sini.

| Alat | Dipakai untuk | Bagian |
|---|---|---|
| Claude (Anthropic) | Menyusun draf dokumen rancangan (PRD, ERD, flowchart, spesifikasi kebutuhan, README) dari proposal kelompok; draf ditinjau dan disesuaikan oleh tim | `docs/`, `requirement.md`, `README.md` |
| Claude (Anthropic) | Menulis kode aplikasi, tes otomatis, dan tema berdasarkan dokumen rancangan; menambahkan fitur nama pencatat, konfirmasi hapus, pilihan mata kuliah sesuai jadwal, pengingat bernama, menu sidebar + hamburger, grafik progres, dan penyimpanan di browser | `app.py`, `tampilan.py`, `penyimpanan.py`, `app_pages/`, `logika.py`, `data_awal.py`, `tests/`, `.streamlit/config.toml` |

Tambahkan baris baru bila AI dipakai untuk memahami konsep atau mencari penyebab error saat menulis kode. Setiap baris kode tetap ditulis dan harus bisa dijelaskan oleh anggota kelompok...


## Video Demonstrasi Penggunaan Aplikasi 

Link video demo: https://drive.google.com/drive/folders/1hkgR7mF6GWaYwSFmOJJHnTigCJIyu6V7?usp=sharing
