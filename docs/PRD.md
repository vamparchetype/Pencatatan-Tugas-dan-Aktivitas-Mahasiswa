# Product Requirements Document (PRD)
## Pencatatan Tugas & Aktivitas Mahasiswa

| Atribut | Keterangan |
|---|---|
| Kelompok | Kelompok 15 – AntiDeadline |
| Kelas | TI01-Siang, Teknik Informatika, STT Terpadu Nurul Fikri |
| Mata Kuliah | Dasar-Dasar Pemrograman (KMIE11002TI) |
| Dosen Pengampu | Pudy Prima, S.T., M.Kom |
| Versi Dokumen | 1.0 – 30 November 2026 |
| Status | Disetujui tim untuk dokumen rancangan (Minggu 11) |
| Repositori | https://github.com/vamparchetype/Pencatatan-Tugas-dan-Aktivitas-Mahasiswa |
| Tautan Aplikasi (rencana) | https://pencatatan-tugas-dan-aktivitas-mahasiswa.streamlit.app |

---

## 1. Ringkasan

Pencatatan Tugas & Aktivitas Mahasiswa adalah aplikasi web berbasis Python dan Streamlit untuk mencatat tugas kuliah dan aktivitas non-akademik (organisasi, kepanitiaan, rapat) dalam satu tempat. Aplikasi menghitung sisa hari menuju tenggat, memberi label urgensi, mengurutkan kegiatan dari tenggat terdekat, menyediakan pencarian dan filter, serta menampilkan rekap progres per mata kuliah atau organisasi.

Rancangan mengacu pada NezTracker (https://nez-tracker.vercel.app/), aplikasi pemantau tugas buatan anggota kelompok, yang dibangun ulang dengan Python dan Streamlit serta diperluas untuk aktivitas non-akademik.

## 2. Latar Belakang dan Masalah

Setiap mata kuliah memiliki jadwal dan tenggat tugas yang berbeda. Mahasiswa sering:

- lupa memeriksa tugas yang diberikan dosen,
- lupa tenggat pengumpulan,
- menumpuk pengerjaan di akhir waktu,
- kesulitan membagi waktu antara tugas kuliah dan kegiatan organisasi.

Akibatnya nilai turun, kedisiplinan menurun, dan aktivitas akademik terganggu.

## 3. Pengguna

| Persona | Kebutuhan |
|---|---|
| Mahasiswa kelas TI01-Siang | Melihat daftar tugas bersama satu kelas yang sudah tersedia saat aplikasi dibuka, lalu memantau progres pribadinya |
| Mahasiswa aktif organisasi | Mencatat rapat, kepanitiaan, dan kegiatan organisasi bersama tugas kuliah dalam satu daftar |

### Model data "kolektif"

Aplikasi tidak memakai database (sesuai ketentuan tugas). Agar tetap terasa kolektif untuk satu kelas:

1. **Data awal kelas** ditulis langsung di kode (`data_awal.py`) sebagai list of dictionary. Data ini dimuat setiap kali sesi baru dibuka, sehingga semua mahasiswa melihat daftar tugas kelas yang sama.
2. **Data pribadi** (kegiatan tambahan, status selesai, penghapusan, nama pencatat) dipakai lewat `st.session_state` dan disimpan otomatis di browser pengguna (localStorage, lewat `penyimpanan.py`). Data ini tetap ada setelah halaman dimuat ulang, tetapi hanya di browser dan perangkat itu. Tugas kelas baru di `data_awal.py` tetap ditambahkan; tugas kelas yang sudah dihapus pengguna tidak kembali.

Pembaruan daftar tugas kelas dilakukan dengan mengubah `data_awal.py` lalu melakukan commit ke GitHub; Streamlit Community Cloud akan men-deploy ulang secara otomatis.

## 4. Tujuan, Non-Goals, dan Anti-Goals

### 4.1 Tujuan
- Mahasiswa dapat mencatat tugas dan aktivitas beserta tenggat dan prioritasnya.
- Mahasiswa langsung tahu kegiatan mana yang terlambat atau mendesak saat membuka aplikasi.
- Mahasiswa dapat melihat progres penyelesaian secara keseluruhan dan per mata kuliah/organisasi.
- Seluruh konsep wajib DDP Minggu 1–13 diterapkan secara bermakna, ditambah inheritance dan rekursif sebagai nilai tambah.

### 4.2 Non-Goals (sengaja tidak dibuat)
- Database atau sinkronisasi data antar pengguna dan antar perangkat.
- Login atau akun pengguna.
- Notifikasi push, email, atau WhatsApp. Fungsi pengingat diwujudkan lewat label urgensi dan pesan peringatan di halaman.
- Kalender visual atau integrasi Google Calendar.
- Edit kegiatan yang sudah tersimpan (cukup hapus lalu tambah ulang).

### 4.3 Anti-Goals (dianggap gagal walaupun aplikasi berjalan)
- Logika panjang ditulis langsung di `app.py`.
- Aplikasi menampilkan error/traceback saat input salah (kolom kosong, huruf di kolom angka, format tanggal keliru).
- Memakai library yang menyelesaikan inti masalah (misalnya fungsi sort bawaan untuk fitur urut, atau library pengelola tugas).
- Ada anggota yang tidak bisa menjelaskan bagian kode yang ditulisnya.

## 5. Fitur

Label prioritas: **1 = Tinggi, 2 = Sedang, 3 = Rendah**.

### F1 – Tambah Tugas & Aktivitas
**Deskripsi:** Pengguna mengisi formulir lalu kegiatan baru disimpan ke sesi.

| | |
|---|---|
| Input | Jenis Tugas/Aktivitas (`st.selectbox`, di atas form agar isian berikutnya langsung menyesuaikan), nama kegiatan (`st.text_input`), mata kuliah (Tugas: `st.selectbox` berisi 7 mata kuliah berlabel hari) atau organisasi/acara (Aktivitas: `st.text_input` bebas, misalnya rapat atau mentoring), tanggal tenggat dipilih dari kalender, tampil sebagai `DD-MM-YYYY` (`st.date_input`), prioritas 1–3 (`st.selectbox`), tombol simpan (`st.form`). Nama pencatat diisi sekali di sidebar ("Nama kamu") dan otomatis dicatat di setiap kegiatan baru. |
| Proses | `validasi_input()` memeriksa semua isian. `ubah_tanggal()` memecah teks tanggal dengan `split("-")` lalu mengubah tiap bagian ke `int`. Jika valid, dibuat objek `Tugas` atau `Aktivitas` dengan `sumber="pribadi"`, lalu ditambahkan ke `daftar_kegiatan` dan `indeks` di `st.session_state`. |
| Output | `st.success` bila tersimpan; `st.error` berisi daftar kesalahan bila tidak valid |
| Konsep DDP | Variabel, tipe data, konversi `str` ke `int`; percabangan validasi; class dan inheritance |

**Kriteria penerimaan:**
- Nama, mata kuliah/organisasi, dan nama pencatat kosong atau hanya spasi ditolak.
- Tanggal yang bukan format `DD-MM-YYYY`, mengandung huruf, atau tidak ada di kalender (misalnya `31-02-2026`, `29-02-2027`) ditolak.
- Prioritas di luar 1–3 ditolak.
- Tugas dengan mata kuliah di luar daftar jadwal ditolak; Aktivitas boleh bertenggat hari apa saja.

**Jadwal mata kuliah TI01-Siang** (`HARI_KULIAH` di `logika.py`):

| Hari | Mata kuliah |
|---|---|
| Senin | Bahasa Indonesia; Organisasi dan Arsitektur Komputer |
| Selasa | Literasi Digital dan Pembentukan Karakter |
| Rabu | Matematika Komputer; Dasar-Dasar Pemrograman |
| Kamis | Sistem Operasi; Desain UI/UX |
- Tanggal tenggat yang sudah lewat tetap diterima dan langsung berlabel "Terlambat".
- Semua kesalahan ditampilkan sekaligus, bukan satu per satu.

### F2 – Status Tenggat Otomatis
**Deskripsi:** Setiap kegiatan mendapat sisa hari dan label urgensi.

| | |
|---|---|
| Input | Daftar kegiatan di sesi |
| Proses | `sisa_hari()` = tanggal tenggat − tanggal hari ini (dalam hari). `label_urgensi()` memakai percabangan bertingkat (tabel di bawah). |
| Output | Kolom "Sisa Hari" dan "Urgensi" di tabel; `st.warning` di atas halaman berisi jumlah dan nama kegiatan Terlambat dan Mendesak, misalnya "Laporan kelompok (Sistem Operasi): besok" (fungsi pengingat) |
| Konsep DDP | Operator aritmatika dan perbandingan; `if/elif/else`; method pada class |

| Kondisi | Label |
|---|---|
| Kegiatan sudah selesai | `-` (tidak diberi label) |
| `sisa < 0` | Terlambat |
| `0 ≤ sisa ≤ 2` | Mendesak |
| `3 ≤ sisa ≤ 7` | Segera |
| `sisa > 7` | Aman |

**Kriteria penerimaan:** tenggat hari ini berlabel Mendesak (sisa 0); tenggat kemarin berlabel Terlambat (sisa −1); kegiatan selesai tidak berlabel.

### F3 – Urutkan Berdasarkan Tenggat
**Deskripsi:** Daftar kegiatan ditampilkan dari tenggat terdekat.

| | |
|---|---|
| Input | List kegiatan |
| Proses | `urutkan_tenggat(daftar)` memakai merge sort rekursif. Kasus dasar: list berisi 0 atau 1 elemen dikembalikan apa adanya. Kasus rekursif: list dibagi dua, tiap bagian diurutkan dengan memanggil `urutkan_tenggat()` lagi, lalu digabung oleh `gabung(kiri, kanan)`. Pembanding: tenggat lebih awal didahulukan; bila tenggat sama, prioritas lebih kecil (lebih tinggi) didahulukan. |
| Output | Tabel kegiatan yang sudah terurut |
| Konsep DDP | Fungsi rekursif (nilai tambah); fungsi berparameter dengan nilai balik; list |

**Kriteria penerimaan:** list asli tidak diubah (fungsi mengembalikan list baru); tidak memakai `sorted()` atau `list.sort()`; list kosong tidak menimbulkan error.

### F4 – Cari, Filter, Tandai Selesai, dan Hapus
**Deskripsi:** Pengguna mencari kegiatan, menyaring tampilan, menandai kegiatan selesai, atau menghapus kegiatan.

| | |
|---|---|
| Input | Kata kunci (`st.text_input`); filter jenis, status, dan mata kuliah/organisasi (`st.selectbox`); pilihan kegiatan + tombol "Tandai Selesai" / "Hapus" |
| Proses | `filter_kegiatan()` memakai perulangan `for` untuk memeriksa tiap kegiatan terhadap kata kunci (tidak peka huruf besar/kecil, dicocokkan ke nama dan mata kuliah/organisasi) serta filter. Pilihan mata kuliah/organisasi diambil dari `set` agar tidak ganda. Kegiatan yang dipilih dicari lewat `indeks` (`dict {id: objek}`), lalu `tandai_selesai()` dipanggil, atau `hapus_kegiatan()` menghapusnya dari list dan dict. |
| Output | Tabel hasil (`st.dataframe` lewat pandas) dan daftar yang sudah diperbarui |
| Konsep DDP | Perulangan; `set`; `dict`; `st.session_state` |

Pilihan filter:
- Jenis: Semua, Tugas, Aktivitas
- Status: Semua, Belum Selesai, Selesai, Terlambat, Mendesak, Segera, Aman
- Mata kuliah/organisasi: Semua + isi `set` dari data

**Kriteria penerimaan:** pencarian tanpa hasil menampilkan `st.info("Tidak ada kegiatan yang cocok. Coba kata kunci lain atau ubah filter ke Semua.")`, bukan tabel kosong yang membingungkan; hapus baru dijalankan setelah pengguna menekan "Ya, hapus"; menandai kegiatan yang sudah selesai tidak mengubah apa pun; daftar pilihan tandai/hapus hanya berisi kegiatan yang ada.

### F5 – Rekap Progres per Mata Kuliah/Organisasi
**Deskripsi:** Ringkasan angka progres pengguna.

| | |
|---|---|
| Input | Seluruh kegiatan di sesi |
| Proses | `hitung_rekap(daftar)` memakai perulangan untuk menghitung total, selesai, dan terlambat; persentase = `selesai / total * 100` dengan pengecekan `total > 0`, dibulatkan 1 desimal; jumlah total dan selesai per mata kuliah/organisasi dikumpulkan ke dictionary. Hasil dikembalikan sebagai tuple. |
| Output | Empat `st.metric` (Total, Selesai, Terlambat, Persentase); grafik garis progres kumulatif per tanggal tenggat (`st.echarts_chart`, biru = total kegiatan, ungu = selesai, data dari `hitung_progres_kumulatif()`); tabel progres per mata kuliah/organisasi |
| Konsep DDP | Perulangan agregasi; dictionary; tuple sebagai nilai balik; operator aritmatika dan pembulatan; modul |

**Kriteria penerimaan:** saat tidak ada kegiatan, persentase bernilai 0.0 dan tidak terjadi `ZeroDivisionError`.

## 6. Alur Halaman

Navigasi memakai `st.navigation` dengan tiga `st.Page` (file di `app_pages/`). Menu tampil sebagai daftar yang langsung bisa diklik di sidebar, bukan dropdown. Tombol hamburger (`st.menu_button` berikon ☰) di samping judul membuka menu yang sama; berguna di layar kecil saat sidebar tertutup.

```
┌───────────────────┬───────────────────────────────────────────┐
│ AntiDeadline      │ ☰  Pencatatan Tugas & Aktivitas Mahasiswa │
│ ▸ Daftar Kegiatan │ ⚠ Pengingat: 1 terlambat, 1 mendesak      │  ← reminder (F2)
│   Tambah Kegiatan │                                           │
│   Rekap Progres   │ Isi halaman yang dipilih:                 │
│ ───────────────── │ 1. Daftar Kegiatan  → F2, F3, F4          │
│ Nama kamu [     ] │ 2. Tambah Kegiatan  → F1                  │
│                   │ 3. Rekap Progres    → F5                  │
└───────────────────┴───────────────────────────────────────────┘
```

## 7. Batasan Teknis (dari ketentuan tugas)

| Batasan | Penerapan |
|---|---|
| Library | `streamlit` (wajib) dan `pandas` hanya untuk menampilkan tabel. Modul standar `datetime` dipakai hanya untuk mengambil tanggal hari ini dan selisih hari. **Perlu konfirmasi ke dosen.** |
| Komponen Streamlit | Komponen dasar: `st.text_input`, `st.number_input`, `st.selectbox`, `st.button`, `st.form`, `st.write`, `st.metric`, `st.table`/`st.dataframe`, ditambah `st.success`/`st.error`/`st.warning`/`st.info` untuk pesan. Atas permintaan pengembang ditambah `st.date_input` (pilih tenggat), `st.navigation`/`st.Page` (menu sidebar), `st.menu_button` (hamburger), dan `st.echarts_chart` (grafik rekap); semuanya bawaan Streamlit, tanpa library tambahan. **Perlu konfirmasi ke dosen.** |
| Penyimpanan | `st.session_state` selama sesi, disalin ke localStorage browser agar bertahan setelah refresh (komponen bawaan `st.components.v2`, tanpa database); data awal di `data_awal.py` |
| Modul | Minimal 2 file `.py`; `app.py` hanya memanggil fungsi dan class |
| Deploy | Streamlit Community Cloud dari repositori GitHub publik |

## 8. Arsitektur Modul

```
Pencatatan-Tugas-dan-Aktivitas-Mahasiswa/
├── app.py            # titik masuk: st.navigation (menu sidebar), tombol hamburger, pengingat
├── tampilan.py       # HALAMAN (list of dict menu), inisialisasi_data(), pesan, pengingat
├── penyimpanan.py    # komponen localStorage: muat data saat sesi baru, simpan setiap perubahan
├── app_pages/        # daftar.py (F2–F4), tambah.py (F1), rekap.py (F5)
├── logika.py         # class Kegiatan/Tugas/Aktivitas + seluruh fungsi logika
├── data_awal.py      # DATA_AWAL_KELAS: list of dict tugas bersama kelas
├── requirements.txt  # streamlit, pandas
├── .streamlit/config.toml  # tema dari DESIGN.md
├── tests/            # uji logika (unittest) dan antarmuka (AppTest)
├── requirement.md    # kebutuhan fungsional/non-fungsional + kasus uji
├── README.md
└── docs/
    ├── PRD.md
    ├── ERD.md
    └── FLOWCHART.md
```

Rincian class, struktur data, dan `st.session_state` ada di [ERD.md](ERD.md). Alur tiap fitur ada di [FLOWCHART.md](FLOWCHART.md).

## 9. Pemetaan Konsep DDP

| Konsep | Status | Wujud di aplikasi |
|---|---|---|
| Variabel, tipe data, operator | Wajib | `int(bagian[0])` saat mengubah tanggal; `sisa = (tenggat - hari_ini).days`; `persen = selesai / total * 100` |
| Percabangan | Wajib | Validasi input; `label_urgensi()` bertingkat; pengecekan `total > 0` |
| Perulangan | Wajib | `filter_kegiatan()`, `hitung_rekap()`, `ubah_ke_tabel()`, pemuatan data awal |
| List dan koleksi | Wajib | List `daftar_kegiatan`; dict `indeks {id: objek}`; dict `LABEL_PRIORITAS`; tuple `JENIS_KEGIATAN` dan nilai balik `hitung_rekap()`; set mata kuliah/organisasi unik |
| Fungsi dan prosedur | Wajib | Semua logika di fungsi berparameter dengan nilai balik di `logika.py` |
| Modul | Wajib | `app.py`, `tampilan.py`, `penyimpanan.py`, `app_pages/`, `logika.py`, `data_awal.py` |
| Class dan objek | Wajib | `Kegiatan` dengan atribut dan method |
| Inheritance | Nilai tambah | `Tugas` dan `Aktivitas` turunan `Kegiatan`; method `ambil_kategori()` ditimpa di tiap turunan |
| Rekursif | Nilai tambah | `urutkan_tenggat()` dengan merge sort |

## 10. Pembagian Peran dan Kode

| Anggota | Peran | Fungsi/Class |
|---|---|---|
| Rava Melvino Nevada (0110226151) | Analis dan Perancang | `validasi_input()`, `ubah_tanggal()` di `logika.py` |
| Wahyu Surya Pratama (0110226058) | Pengembang Logika | Class `Kegiatan`, `Tugas`, `Aktivitas` (method `sisa_hari()`, `label_urgensi()`, `tandai_selesai()`), `urutkan_tenggat()` + `gabung()` di `logika.py` |
| Faatih Syafiq Al Ma'ruf (0110226055) | Pengembang Antarmuka dan Deploy | `filter_kegiatan()` di `logika.py`; `inisialisasi_data()`, `tampilkan_form_tambah()` di `app.py` |
| Syeikhal Islami (0110226041) | Penguji dan Dokumentasi | `hitung_rekap()`, `ubah_ke_tabel()` di `logika.py` |

Fungsi tambahan yang belum ada di proposal: `hapus_kegiatan()`, `ambil_kategori_unik()`, `buat_kegiatan()`, `gabung()`. Penanggung jawabnya ditentukan tim.

## 11. Perubahan dari Proposal

| Bagian | Proposal | PRD ini | Alasan |
|---|---|---|---|
| Pengguna kolektif | "Satu kelas secara kolektif" | Data awal kelas di kode, progres per sesi | Ketentuan tugas: tanpa database, data di `st.session_state` |
| Reminder | Disebut di calon pengguna | Label urgensi + `st.warning` | Notifikasi push di luar kemampuan Streamlit dasar |
| `validasi_input()` | `(nama, tanggal, prioritas)` | `(nama, kategori, tanggal, prioritas)` | Mata kuliah/organisasi juga wajib diisi |
| `filter_kegiatan()` | `(daftar, kata_kunci, jenis, status)` | Ditambah parameter opsional `kategori="Semua"` | Memakai set mata kuliah unik sebagai filter |
| Hapus | Disebut di F4 | `hapus_kegiatan()` dengan konfirmasi "Ya, hapus" / "Batal" | Melengkapi fitur F4; mencegah hapus tidak sengaja |
| Mata kuliah | Teks bebas | Tugas memilih dari 7 mata kuliah jadwal (Senin–Kamis); Aktivitas bebas | Nama mata kuliah konsisten untuk filter dan rekap; rapat dan mentoring tetap fleksibel |
| Pengingat | Jumlah Terlambat dan Mendesak | Jumlah + nama kegiatan (maks. 5) | Aplikasi dipakai untuk pencatatan sekaligus pengingat |
| Nama pencatat | – | Isian "Nama kamu" di sidebar; atribut `pencatat` dan kolom "Dicatat Oleh" | Mengetahui siapa yang mencatat setiap kegiatan. Tanpa database, catatan pribadi orang lain tetap tidak terlihat; nama pencatat data kelas terlihat semua orang |
| Penyimpanan | Data pribadi hilang saat refresh | Disimpan di localStorage browser; dimuat lagi saat halaman dibuka | Perubahan pengguna harus tetap ada setelah refresh; tetap tanpa database |
| Navigasi | `st.sidebar.selectbox("Menu")` | Menu daftar di sidebar (`st.navigation`) + tombol hamburger | Halaman bisa langsung diklik tanpa membuka dropdown; tetap mudah dipakai di HP |
| Rekap | Metrik + tabel | Ditambah grafik garis progres kumulatif biru–ungu | Perkembangan penyelesaian terlihat sekilas dan langsung berubah saat data berubah |

## 12. Jadwal

| Minggu | Luaran |
|---|---|
| 10 | Proposal (sudah dikumpulkan 19-11-2026) |
| 11 | Dokumen rancangan: PRD, ERD, flowchart tiap fitur, rancangan class |
| 12–13 | Versi konsol logika (`input()`/`print()`), lalu dibungkus Streamlit; deploy awal |
| 14 | Slide presentasi, demo |
| 15 | Repositori final, aplikasi ter-deploy tanpa error, presentasi, tanya jawab individu, penilaian sejawat |

## 13. Risiko

| Risiko | Mitigasi |
|---|---|
| Data pribadi hanya ada di satu browser/perangkat; hilang bila data browser dihapus | Dijelaskan di README dan di sidebar aplikasi (`st.caption`) |
| `datetime` dianggap melanggar aturan library | Konfirmasi ke dosen; cadangan: hitung jumlah hari manual dari (hari, bulan, tahun) dengan fungsi `hari_ke_angka()` |
| Masalah deploy di menit terakhir | Deploy setelah versi pertama berjalan (Minggu 12–13) |
| Commit hanya dari satu anggota | Tiap anggota commit fungsi miliknya sendiri |
