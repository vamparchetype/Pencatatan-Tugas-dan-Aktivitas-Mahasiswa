# Spesifikasi Kebutuhan
## Pencatatan Tugas & Aktivitas Mahasiswa

Dokumen ini merinci kebutuhan fungsional, kebutuhan non-fungsional, dan kasus uji. Latar belakang dan tujuan ada di [docs/PRD.md](docs/PRD.md). File `requirements.txt` (berbeda dengan dokumen ini) berisi library yang dipasang Streamlit Community Cloud.

---

## 1. Kebutuhan Fungsional

| ID | Kebutuhan | Fitur | Fungsi/Method |
|---|---|---|---|
| FR-01 | Saat sesi baru dibuka, sistem memuat daftar tugas kelas dari `data_awal.py` ke `st.session_state` tepat satu kali | Inisialisasi | `inisialisasi_data()`, `buat_kegiatan()` |
| FR-02 | Pengguna dapat menambah kegiatan dengan isian nama, jenis (Tugas/Aktivitas), mata kuliah (Tugas, dipilih dari daftar) atau organisasi/acara (Aktivitas, teks bebas), tanggal tenggat yang dipilih dari kalender, dan prioritas 1–3 | F1 | `tampilkan_form_tambah()` |
| FR-03 | Sistem menolak nama atau mata kuliah/organisasi yang kosong atau hanya berisi spasi | F1 | `validasi_input()` |
| FR-04 | Sistem menolak tanggal yang formatnya bukan `DD-MM-YYYY`, mengandung huruf, atau tidak ada di kalender | F1 | `validasi_input()`, `ubah_tanggal()` |
| FR-05 | Sistem menolak prioritas di luar 1, 2, atau 3 | F1 | `validasi_input()` |
| FR-06 | Sistem menampilkan semua pesan kesalahan sekaligus dan tidak menyimpan data bila ada kesalahan | F1 | `validasi_input()` |
| FR-07 | Kegiatan baru disimpan sebagai objek `Tugas` atau `Aktivitas` dengan id unik, `sumber="pribadi"`, dan `pencatat` berisi nama dari sidebar | F1 | `Tugas`, `Aktivitas`, `buat_kegiatan()` |
| FR-08 | Sistem menghitung sisa hari setiap kegiatan terhadap tanggal hari ini | F2 | `sisa_hari()` |
| FR-09 | Sistem memberi label Terlambat (sisa < 0), Mendesak (0–2), Segera (3–7), Aman (> 7), atau `-` bila selesai | F2 | `label_urgensi()` |
| FR-10 | Di bagian atas halaman, sistem menampilkan pengingat berisi jumlah kegiatan Terlambat dan Mendesak serta nama kegiatannya (paling banyak 5 nama, urut tenggat) bila ada | F2 | `ambil_pengingat()`, `teks_sisa_hari()` |
| FR-11 | Daftar kegiatan ditampilkan urut dari tenggat terdekat; tenggat yang sama diurutkan dari prioritas tertinggi | F3 | `urutkan_tenggat()`, `gabung()` |
| FR-12 | Pengurutan memakai merge sort rekursif buatan sendiri, bukan `sorted()` atau `list.sort()` | F3 | `urutkan_tenggat()` |
| FR-13 | Pengguna dapat mencari kegiatan dengan kata kunci (tidak peka huruf besar/kecil) pada nama dan mata kuliah/organisasi | F4 | `filter_kegiatan()` |
| FR-14 | Pengguna dapat menyaring berdasarkan jenis, status, dan mata kuliah/organisasi | F4 | `filter_kegiatan()`, `ambil_kategori_unik()` |
| FR-15 | Pilihan mata kuliah/organisasi pada filter tidak berisi nama ganda | F4 | `ambil_kategori_unik()` |
| FR-16 | Pengguna dapat menandai kegiatan sebagai selesai | F4 | `tandai_selesai()` |
| FR-17 | Pengguna dapat menghapus kegiatan dari sesi setelah menekan konfirmasi "Ya, hapus" | F4 | `hapus_kegiatan()` |
| FR-18 | Sistem menampilkan total kegiatan, jumlah selesai, jumlah terlambat, dan persentase penyelesaian | F5 | `hitung_rekap()` |
| FR-19 | Sistem menampilkan tabel jumlah total dan selesai per mata kuliah/organisasi | F5 | `hitung_rekap()` |
| FR-27 | Halaman Rekap menampilkan grafik garis progres kumulatif per tanggal tenggat: garis biru = total kegiatan, garis ungu = selesai; grafik berubah saat data berubah | F5 | `hitung_progres_kumulatif()` |
| FR-28 | Menu halaman tampil sebagai daftar yang bisa diklik di sidebar (bukan dropdown), dan bisa dibuka juga lewat tombol hamburger di samping judul | Navigasi | `app.py`, `tampilan.py` |
| FR-29 | Setiap perubahan (tambah, tandai selesai, hapus, nama pencatat) disimpan otomatis di localStorage browser dan dimuat lagi saat halaman dibuka atau di-refresh | Penyimpanan | `ubah_ke_simpanan()`, `muat_simpanan()`, `penyimpanan.py` |
| FR-30 | Saat memuat simpanan, tugas kelas baru di `data_awal.py` ikut ditambahkan, tugas kelas yang sudah dihapus tidak kembali, dan simpanan yang rusak diabaikan (aplikasi memakai data kelas) | Penyimpanan | `muat_simpanan()`, `kunci_data_kelas()` |
| FR-20 | Semua tabel ditampilkan lewat pandas DataFrame dari list of dict | F2–F5 | `ubah_ke_tabel()`, `ke_dict()` |
| FR-21 | Sidebar menyediakan isian "Nama kamu" (nama pencatat) yang bertahan selama sesi | F1 | `app.py` |
| FR-22 | Sistem menolak menyimpan kegiatan bila nama pencatat kosong atau hanya spasi; pesannya tampil bersama kesalahan lain | F1 | `validasi_pencatat()` |
| FR-23 | Tabel kegiatan menampilkan kolom "Dicatat Oleh" dan "Hari Kuliah"; data kelas memakai nama pencatat dari `data_awal.py` | F2, F4 | `ke_dict()`, `hari_kuliah()`, `muat_data_awal()` |
| FR-24 | Tugas hanya boleh memakai salah satu dari 7 mata kuliah di `HARI_KULIAH`; pilihan ditampilkan dengan hari kuliahnya (misalnya "Kamis - Sistem Operasi") | F1 | `validasi_input()`, `HARI_KULIAH` |
| FR-25 | Aktivitas (rapat, mentoring, dan sejenisnya) boleh diisi organisasi/acara apa saja dengan tenggat hari apa saja | F1 | `validasi_input()` |
| FR-26 | Data kelas di `data_awal.py` hanya berisi Tugas dari 7 mata kuliah tersebut | Inisialisasi | `data_awal.py` |

## 2. Kebutuhan Non-Fungsional

| ID | Kategori | Kebutuhan |
|---|---|---|
| NFR-01 | Keandalan | Tidak ada input pengguna yang menimbulkan traceback/error Streamlit |
| NFR-02 | Keandalan | Tidak terjadi `ZeroDivisionError` saat belum ada kegiatan |
| NFR-03 | Modularitas | `app.py`, `tampilan.py`, dan `app_pages/` hanya berisi tampilan dan pemanggilan fungsi; seluruh logika ada di `logika.py` |
| NFR-04 | Modularitas | Data awal terpisah di `data_awal.py` |
| NFR-05 | Kualitas kode | Setiap fungsi dan method punya docstring; nama variabel dan fungsi berbahasa Indonesia dengan `snake_case`; class dengan `PascalCase` |
| NFR-06 | Kualitas kode | Fungsi pendek dan fokus pada satu tugas |
| NFR-07 | Library | Hanya `streamlit` dan `pandas` (pandas hanya untuk tabel); modul standar `datetime` untuk tanggal (perlu konfirmasi dosen) |
| NFR-08 | Antarmuka | Hanya komponen dasar Streamlit (lihat PRD bagian 7) |
| NFR-09 | Penyimpanan | Data dipakai lewat `st.session_state` dan disalin ke localStorage browser sehingga bertahan setelah refresh; tanpa database |
| NFR-10 | Ketersediaan | Aplikasi ter-deploy di `*.streamlit.app` dan bisa dibuka tanpa error |
| NFR-11 | Kolaborasi | Setiap anggota memiliki commit atas fungsi/class yang ditulisnya |
| NFR-12 | Transparansi | README mencantumkan referensi dan penggunaan asisten AI |

## 3. Kasus Uji

Kolom "Hari ini" dipakai untuk uji F2; method menerima parameter `hari_ini` agar hasilnya bisa diuji dengan tanggal tetap.

### 3.1 F1 – Tambah Kegiatan

| ID | Input | Hasil yang diharapkan |
|---|---|---|
| TC-01 | nama `Laporan Praktikum`, jenis Tugas, kategori `Sistem Operasi`, tanggal `10-12-2026`, prioritas 1 | Tersimpan; `st.success`; id bertambah 1 |
| TC-02 | jenis Aktivitas, kategori `Himpunan Mahasiswa`, data lain valid | Tersimpan sebagai objek `Aktivitas` |
| TC-03 | nama kosong `""` | Ditolak: "Nama kegiatan wajib diisi" |
| TC-04 | nama hanya spasi `"   "` | Ditolak: "Nama kegiatan wajib diisi" |
| TC-05 | kategori kosong | Ditolak: "Mata kuliah/organisasi wajib diisi" |
| TC-06 | tanggal `2026-12-10` (format terbalik) | Ditolak: pesan format tanggal |
| TC-07 | tanggal `10/12/2026` (pemisah salah) | Ditolak: pesan format tanggal |
| TC-08 | tanggal `aa-12-2026` (huruf) | Ditolak: pesan format tanggal |
| TC-09 | tanggal `31-02-2026` (tidak ada di kalender) | Ditolak: pesan format tanggal |
| TC-10 | tanggal `29-02-2028` (tahun kabisat) | Diterima |
| TC-11 | tanggal `29-02-2027` (bukan kabisat) | Ditolak: pesan format tanggal |
| TC-12 | tanggal kosong | Ditolak: pesan format tanggal |
| TC-13 | prioritas 0 | Ditolak: "Prioritas harus 1, 2, atau 3" |
| TC-14 | prioritas 4 | Ditolak: "Prioritas harus 1, 2, atau 3" |
| TC-15 | nama kosong, tanggal salah, prioritas 5 sekaligus | Ditolak; tiga pesan kesalahan tampil bersamaan |
| TC-16 | tanggal kemarin, data lain valid | Diterima; label langsung "Terlambat" |

### 3.2 F2 – Status Tenggat (hari ini = `01-12-2026`)

| ID | Tenggat | Selesai | `sisa_hari()` | `label_urgensi()` |
|---|---|---|---|---|
| TC-17 | `30-11-2026` | Tidak | -1 | Terlambat |
| TC-18 | `01-12-2026` | Tidak | 0 | Mendesak |
| TC-19 | `03-12-2026` | Tidak | 2 | Mendesak |
| TC-20 | `04-12-2026` | Tidak | 3 | Segera |
| TC-21 | `08-12-2026` | Tidak | 7 | Segera |
| TC-22 | `09-12-2026` | Tidak | 8 | Aman |
| TC-23 | `30-11-2026` | Ya | -1 | `-` |
| TC-24 | `05-01-2027` (lintas tahun) | Tidak | 35 | Aman |

### 3.3 F3 – Urutkan Tenggat

| ID | Input (tenggat, prioritas) | Hasil yang diharapkan |
|---|---|---|
| TC-25 | list kosong `[]` | `[]`, tanpa error |
| TC-26 | 1 kegiatan | List berisi kegiatan yang sama |
| TC-27 | `(10-12, 2), (03-12, 1), (07-12, 3), (01-12, 2)` | Urutan tenggat `01-12, 03-12, 07-12, 10-12` |
| TC-28 | `(05-12, 3), (05-12, 1), (05-12, 2)` | Urutan prioritas `1, 2, 3` |
| TC-29 | Tenggat lintas tahun `(02-01-2027), (30-12-2026)` | `30-12-2026` lebih dulu |
| TC-30 | List asli setelah diurutkan | List asli tidak berubah urutannya |

### 3.4 F4 – Cari, Filter, Tandai, Hapus

| ID | Aksi | Hasil yang diharapkan |
|---|---|---|
| TC-31 | Kata kunci `laporan` pada kegiatan bernama `Laporan Praktikum` | Ditemukan (tidak peka huruf besar/kecil) |
| TC-32 | Kata kunci `sistem operasi` | Menemukan kegiatan dengan mata kuliah Sistem Operasi |
| TC-33 | Kata kunci `zzz` | `st.info("Tidak ada kegiatan yang cocok. Coba kata kunci lain atau ubah filter ke Semua.")` |
| TC-34 | Kata kunci hanya spasi | Dianggap kosong; semua kegiatan tampil |
| TC-35 | Filter jenis Aktivitas | Hanya objek `Aktivitas` |
| TC-36 | Filter status Terlambat | Hanya kegiatan berlabel Terlambat |
| TC-37 | Filter status Selesai | Hanya kegiatan dengan `selesai == True` |
| TC-38 | Dua kegiatan dengan mata kuliah `Sistem Operasi` | Pilihan filter mata kuliah hanya memuat satu `Sistem Operasi` |
| TC-39 | Tandai selesai pada kegiatan yang belum selesai | Status jadi Selesai; urgensi jadi `-`; `st.success` |
| TC-40 | Tandai selesai pada kegiatan yang sudah selesai | Tidak berubah; `st.info` |
| TC-41 | Hapus satu kegiatan, lalu tekan "Ya, hapus" | Sebelum konfirmasi tidak ada yang terhapus; setelahnya hilang dari tabel dan dari `indeks`; total rekap berkurang 1 |
| TC-42 | Hapus semua kegiatan | Tabel kosong dengan pesan info; tanpa error |

### 3.5 F5 – Rekap Progres

| ID | Kondisi | Hasil yang diharapkan |
|---|---|---|
| TC-43 | Tidak ada kegiatan | `(0, 0, 0, 0.0, {})`, tanpa `ZeroDivisionError` |
| TC-44 | 3 kegiatan, 1 selesai | Persentase `33.3` |
| TC-45 | 4 kegiatan, semua selesai | Persentase `100.0` |
| TC-46 | 2 tugas DDP (1 selesai) dan 1 aktivitas Himpunan (0 selesai) | `per_kategori` = `{"Dasar-Dasar Pemrograman": {"total": 2, "selesai": 1}, "Himpunan Mahasiswa": {"total": 1, "selesai": 0}}` |
| TC-47 | 1 kegiatan terlambat yang kemudian ditandai selesai | `terlambat` tidak menghitungnya lagi |
| TC-60 | Tenggat 03-12 (selesai), 10-12 (selesai), 10-12, 20-12 | Progres kumulatif: 03-12 → total 1, selesai 1; 10-12 → 3, 2; 20-12 → 4, 2 |
| TC-61 | Buka Rekap Progres, lalu tandai satu kegiatan selesai dan kembali ke Rekap | Grafik punya 2 garis (biru, ungu); titik terakhir garis ungu naik menjadi 1 |

### 3.6 Sesi dan Deploy

| ID | Aksi | Hasil yang diharapkan |
|---|---|---|
| TC-48 | Tambah kegiatan lalu pindah menu | Kegiatan tetap ada (session_state bertahan) |
| TC-62 | Pilih "Rekap Progres" dari tombol hamburger ☰ | Pindah ke halaman Rekap Progres; menu sidebar menandai halaman itu |
| TC-49 | Isi Nama kamu, tandai satu kegiatan selesai, lalu refresh browser | Nama, status selesai, dan kegiatan tambahan tetap ada (dimuat dari localStorage) |
| TC-63 | Tugas kelas baru ditambahkan di `data_awal.py`, lalu pengguna lama membuka aplikasi | Tugas baru muncul di samping data simpanan |
| TC-64 | Isi localStorage rusak (misalnya tanggal `31-02-2026`) | Simpanan diabaikan; data kelas tampil tanpa error |
| TC-65 | Simpanan berversi lain | Diabaikan; data kelas tampil |
| TC-66 | Simpanan berisi id ganda atau prioritas di luar 1–3 | Diabaikan; data kelas tampil |
| TC-50 | Buka tautan `*.streamlit.app` dari perangkat lain | Aplikasi terbuka tanpa error dan menampilkan data kelas |

### 3.7 Nama Pencatat

| ID | Aksi | Hasil yang diharapkan |
|---|---|---|
| TC-51 | "Nama kamu" kosong, isi form dengan data valid, tekan Simpan | Ditolak: "Nama kamu wajib diisi di sidebar"; isian form tetap ada |
| TC-52 | "Nama kamu" hanya spasi | Ditolak dengan pesan yang sama |
| TC-53 | "Nama kamu" = `Budi`, data valid | Tersimpan; kolom "Dicatat Oleh" berisi `Budi`; form dikosongkan |
| TC-54 | Hapus lalu tekan "Batal" | Kegiatan tidak terhapus |

### 3.8 Mata Kuliah dan Pengingat

| Hari | Mata kuliah |
|---|---|
| Senin | Bahasa Indonesia; Organisasi dan Arsitektur Komputer |
| Selasa | Literasi Digital dan Pembentukan Karakter |
| Rabu | Matematika Komputer; Dasar-Dasar Pemrograman |
| Kamis | Sistem Operasi; Desain UI/UX |

| ID | Aksi | Hasil yang diharapkan |
|---|---|---|
| TC-55 | Tugas dengan mata kuliah `Kimia Dasar` (di luar daftar) | Ditolak: "Mata kuliah harus dipilih dari daftar mata kuliah" |
| TC-56 | Tugas tanpa memilih mata kuliah | Ditolak: "Mata kuliah/organisasi wajib diisi" |
| TC-57 | Aktivitas `Mentoring` dengan tenggat hari Minggu `06-12-2026` | Diterima; kolom Hari Kuliah berisi `-` |
| TC-58 | Pilihan mata kuliah di form | Berisi 7 mata kuliah dengan label hari, urut Senin–Kamis |
| TC-59 | Ada kegiatan dengan tenggat hari ini | Pengingat di atas halaman menyebut namanya dengan keterangan "hari ini" |

Semua kasus uji yang bisa diotomatiskan ada di `tests/` (jalankan `python -m unittest discover -s tests -t .`).
