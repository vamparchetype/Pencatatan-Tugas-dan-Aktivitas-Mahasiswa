"""Daftar tugas bersama kelas TI01-Siang.

Data ini dimuat setiap kali sesi baru dibuka, sehingga semua mahasiswa
melihat daftar yang sama. Untuk memperbarui: ubah list di bawah, lalu
commit dan push ke GitHub; Streamlit Community Cloud men-deploy ulang otomatis.

Format setiap entri:
    nama      : nama kegiatan
    jenis     : "Tugas" atau "Aktivitas"
    kategori  : mata kuliah (untuk Tugas) atau organisasi (untuk Aktivitas)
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
    {"nama": "Rapat koordinasi angkatan", "jenis": "Aktivitas",
     "kategori": "Himpunan Mahasiswa", "tenggat": "03-12-2026", "prioritas": 3,
     "pencatat": "Pengelola kelas"},
    {"nama": "Proyek Akhir DDP: slide presentasi dan demo", "jenis": "Tugas",
     "kategori": "Dasar-Dasar Pemrograman", "tenggat": "17-12-2026", "prioritas": 1,
     "pencatat": "Pengelola kelas"},
    {"nama": "Proyek Akhir DDP: repositori final dan presentasi", "jenis": "Tugas",
     "kategori": "Dasar-Dasar Pemrograman", "tenggat": "24-12-2026", "prioritas": 1,
     "pencatat": "Pengelola kelas"},
]
