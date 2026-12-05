"""Daftar tugas bersama kelas TI01-Siang.

Data ini dimuat setiap kali sesi baru dibuka, sehingga semua mahasiswa
melihat daftar yang sama. Untuk memperbarui: ubah list di bawah, lalu
commit dan push ke GitHub; Streamlit Community Cloud men-deploy ulang otomatis.

Data kelas hanya berisi Tugas dari mata kuliah di logika.HARI_KULIAH:
    Senin  : Bahasa Indonesia, Organisasi dan Arsitektur Komputer
    Selasa : Literasi Digital dan Pembentukan Karakter
    Rabu   : Matematika Komputer, Dasar-Dasar Pemrograman
    Kamis  : Sistem Operasi, Desain UI/UX
Aktivitas seperti rapat atau mentoring ditambahkan sendiri oleh mahasiswa.

Format setiap entri:
    nama      : nama tugas
    jenis     : "Tugas"
    kategori  : nama mata kuliah, persis seperti di logika.HARI_KULIAH
    tenggat   : teks "DD-MM-YYYY"
    prioritas : 1 = Tinggi, 2 = Sedang, 3 = Rendah
    pencatat  : nama mahasiswa yang menambahkan entri ini
"""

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
    {"nama": "Proyek Akhir DDP: slide presentasi dan demo", "jenis": "Tugas",
     "kategori": "Dasar-Dasar Pemrograman", "tenggat": "17-12-2026", "prioritas": 1,
     "pencatat": "Pengelola kelas"},
    {"nama": "Proyek Akhir DDP: repositori final dan presentasi", "jenis": "Tugas",
     "kategori": "Dasar-Dasar Pemrograman", "tenggat": "24-12-2026", "prioritas": 1,
     "pencatat": "Pengelola kelas"},
]
