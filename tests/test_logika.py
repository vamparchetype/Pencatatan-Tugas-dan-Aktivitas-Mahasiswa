"""Uji logika (logika.py) berdasarkan kasus uji di requirement.md.

Jalankan dari folder proyek:
    python -m unittest discover -s tests -t .
"""

import unittest
from datetime import date

from logika import (
    DAFTAR_MATA_KULIAH,
    Aktivitas,
    Tugas,
    ambil_id,
    ambil_kategori_unik,
    ambil_pengingat,
    buat_kegiatan,
    filter_kegiatan,
    hapus_kegiatan,
    hitung_peringatan,
    hitung_progres_kumulatif,
    hitung_rekap,
    muat_data_awal,
    muat_simpanan,
    ubah_ke_simpanan,
    simpan_kegiatan,
    teks_sisa_hari,
    ubah_ke_tabel,
    ubah_rekap_ke_tabel,
    ubah_tanggal,
    urutkan_tenggat,
    validasi_input,
    validasi_pencatat,
    PESAN_NAMA_KOSONG,
    PESAN_KATEGORI_KOSONG,
    PESAN_TANGGAL_SALAH,
    PESAN_PRIORITAS_SALAH,
    PESAN_PENCATAT_KOSONG,
    PESAN_MATKUL_TIDAK_ADA,
    PESAN_JENIS_SALAH,
)

HARI_INI = date(2026, 12, 1)


def tugas(id_kegiatan, tenggat, prioritas=2, nama="Tugas", kategori="Sistem Operasi"):
    """Membuat objek Tugas singkat untuk pengujian."""
    return Tugas(id_kegiatan, nama, kategori, ubah_tanggal(tenggat), prioritas, "pribadi", "Uji")


def aktivitas(id_kegiatan, tenggat, prioritas=2, nama="Rapat", organisasi="Himpunan Mahasiswa"):
    """Membuat objek Aktivitas singkat untuk pengujian."""
    return Aktivitas(id_kegiatan, nama, organisasi, ubah_tanggal(tenggat), prioritas,
                     "pribadi", "Uji")


class TestF1TambahKegiatan(unittest.TestCase):
    """TC-01 sampai TC-16 dan kasus pencatat."""

    def test_tc01_input_valid_tersimpan(self):
        self.assertEqual(validasi_input("Laporan Praktikum", "Tugas", "Sistem Operasi", "10-12-2026", 1), [])
        daftar, indeks = [], {}
        objek = buat_kegiatan(1, "Laporan Praktikum", "Tugas", "Sistem Operasi",
                              ubah_tanggal("10-12-2026"), 1, "pribadi", "Budi")
        simpan_kegiatan(daftar, indeks, objek)
        self.assertIsInstance(objek, Tugas)
        self.assertEqual(indeks[1], objek)
        self.assertEqual(objek.sumber, "pribadi")
        self.assertEqual(objek.pencatat, "Budi")

    def test_tc02_aktivitas(self):
        objek = buat_kegiatan(2, "Rapat", "Aktivitas", "Himpunan Mahasiswa",
                              ubah_tanggal("10-12-2026"), 3, "pribadi", "Budi")
        self.assertIsInstance(objek, Aktivitas)
        self.assertEqual(objek.ambil_kategori(), "Himpunan Mahasiswa")

    def test_tc03_tc04_nama_kosong_atau_spasi(self):
        for nama in ("", "   "):
            self.assertIn(PESAN_NAMA_KOSONG, validasi_input(nama, "Aktivitas", "Rapat", "10-12-2026", 1))

    def test_tc05_kategori_kosong(self):
        self.assertIn(PESAN_KATEGORI_KOSONG, validasi_input("A", "Aktivitas", "", "10-12-2026", 1))

    def test_tc06_sampai_tc09_tc11_tc12_tanggal_ditolak(self):
        for teks in ("2026-12-10", "10/12/2026", "aa-12-2026", "31-02-2026",
                     "29-02-2027", "", "1-12-2026", "10-12-26"):
            with self.subTest(teks=teks):
                self.assertIn(PESAN_TANGGAL_SALAH, validasi_input("A", "Aktivitas", "B", teks, 1))
                with self.assertRaises(ValueError):
                    ubah_tanggal(teks)

    def test_tc10_tahun_kabisat_diterima(self):
        self.assertEqual(ubah_tanggal("29-02-2028"), date(2028, 2, 29))
        self.assertEqual(validasi_input("A", "Aktivitas", "B", "29-02-2028", 1), [])

    def test_tc13_tc14_prioritas_di_luar_rentang(self):
        for prioritas in (0, 4, "1", True):
            with self.subTest(prioritas=prioritas):
                self.assertIn(PESAN_PRIORITAS_SALAH, validasi_input("A", "Aktivitas", "B", "10-12-2026", prioritas))

    def test_tc15_tiga_kesalahan_sekaligus(self):
        kesalahan = validasi_input("", "Aktivitas", "B", "salah", 5)
        self.assertEqual(kesalahan, [PESAN_NAMA_KOSONG, PESAN_TANGGAL_SALAH, PESAN_PRIORITAS_SALAH])

    def test_tc16_tanggal_kemarin_diterima_dan_terlambat(self):
        self.assertEqual(validasi_input("A", "Aktivitas", "B", "30-11-2026", 1), [])
        self.assertEqual(tugas(1, "30-11-2026").label_urgensi(HARI_INI), "Terlambat")

    def test_pencatat_kosong_ditolak(self):
        self.assertEqual(validasi_pencatat(""), [PESAN_PENCATAT_KOSONG])
        self.assertEqual(validasi_pencatat("   "), [PESAN_PENCATAT_KOSONG])
        self.assertEqual(validasi_pencatat("Budi"), [])

    def test_pencatat_dan_isian_dirapikan(self):
        objek = buat_kegiatan(1, "  Laporan  ", "Tugas", " OS ", ubah_tanggal("10-12-2026"),
                              1, "pribadi", "  Budi ")
        self.assertEqual((objek.nama, objek.mata_kuliah, objek.pencatat), ("Laporan", "OS", "Budi"))

    def test_muat_data_awal(self):
        data = [{"nama": "A", "jenis": "Tugas", "kategori": "OS", "tenggat": "10-12-2026",
                 "prioritas": 1, "pencatat": "Admin"},
                {"nama": "B", "jenis": "Aktivitas", "kategori": "HIMA", "tenggat": "11-12-2026",
                 "prioritas": 2, "pencatat": "Admin"}]
        daftar, indeks, id_berikutnya = muat_data_awal(data)
        self.assertEqual(len(daftar), 2)
        self.assertEqual(id_berikutnya, 3)
        self.assertEqual(indeks[2].sumber, "kelas")
        self.assertEqual(indeks[2].pencatat, "Admin")

    def test_data_awal_kelas_valid(self):
        from data_awal import DATA_AWAL_KELAS
        for data in DATA_AWAL_KELAS:
            with self.subTest(nama=data["nama"]):
                self.assertEqual(validasi_input(data["nama"], data["jenis"], data["kategori"],
                                                data["tenggat"], data["prioritas"]), [])
                self.assertEqual(validasi_pencatat(data["pencatat"]), [])
                self.assertEqual(data["jenis"], "Tugas")
                self.assertIn(data["kategori"], DAFTAR_MATA_KULIAH)

    def test_tugas_wajib_mata_kuliah_dari_daftar(self):
        self.assertIn(PESAN_MATKUL_TIDAK_ADA,
                      validasi_input("A", "Tugas", "Kimia Dasar", "10-12-2026", 1))
        for matkul in DAFTAR_MATA_KULIAH:
            with self.subTest(matkul=matkul):
                self.assertEqual(validasi_input("A", "Tugas", matkul, "10-12-2026", 1), [])

    def test_aktivitas_bebas_hari_apa_saja(self):
        for tanggal in ("05-12-2026", "06-12-2026", "12-12-2026"):  # Sabtu, Minggu, Sabtu
            with self.subTest(tanggal=tanggal):
                self.assertEqual(validasi_input("Mentoring", "Aktivitas", "Mentoring",
                                                tanggal, 2), [])

    def test_jenis_salah(self):
        self.assertIn(PESAN_JENIS_SALAH, validasi_input("A", "Kuliah", "B", "10-12-2026", 1))

    def test_hari_kuliah(self):
        self.assertEqual(len(DAFTAR_MATA_KULIAH), 7)
        self.assertEqual(tugas(1, "10-12-2026", kategori="Sistem Operasi").hari_kuliah(), "Kamis")
        self.assertEqual(tugas(1, "10-12-2026", kategori="Bahasa Indonesia").hari_kuliah(), "Senin")
        self.assertEqual(aktivitas(2, "10-12-2026").hari_kuliah(), "-")
        self.assertEqual(aktivitas(2, "10-12-2026").ke_dict(HARI_INI)["Hari Kuliah"], "-")


class TestF2StatusTenggat(unittest.TestCase):
    """TC-17 sampai TC-24 (hari ini = 01-12-2026)."""

    def test_sisa_hari_dan_label(self):
        kasus = [
            ("30-11-2026", False, -1, "Terlambat"),
            ("01-12-2026", False, 0, "Mendesak"),
            ("03-12-2026", False, 2, "Mendesak"),
            ("04-12-2026", False, 3, "Segera"),
            ("08-12-2026", False, 7, "Segera"),
            ("09-12-2026", False, 8, "Aman"),
            ("30-11-2026", True, -1, "-"),
            ("05-01-2027", False, 35, "Aman"),
        ]
        for tenggat, selesai, sisa, label in kasus:
            with self.subTest(tenggat=tenggat, selesai=selesai):
                objek = tugas(1, tenggat)
                if selesai:
                    objek.tandai_selesai()
                self.assertEqual(objek.sisa_hari(HARI_INI), sisa)
                self.assertEqual(objek.label_urgensi(HARI_INI), label)

    def test_hitung_peringatan(self):
        daftar = [tugas(1, "30-11-2026"), tugas(2, "02-12-2026"), tugas(3, "20-12-2026")]
        self.assertEqual(hitung_peringatan(daftar, HARI_INI), (1, 1))

    def test_ambil_pengingat_urut_dan_tanpa_yang_selesai(self):
        daftar = [tugas(1, "02-12-2026"), tugas(2, "20-12-2026"), tugas(3, "29-11-2026"),
                  tugas(4, "30-11-2026")]
        daftar[3].tandai_selesai()
        self.assertEqual([k.id for k in ambil_pengingat(daftar, HARI_INI)], [3, 1])

    def test_teks_sisa_hari(self):
        self.assertEqual(teks_sisa_hari(-2), "terlambat 2 hari")
        self.assertEqual(teks_sisa_hari(0), "hari ini")
        self.assertEqual(teks_sisa_hari(1), "besok")
        self.assertEqual(teks_sisa_hari(2), "2 hari lagi")


class TestF3Urutkan(unittest.TestCase):
    """TC-25 sampai TC-30."""

    def test_tc25_list_kosong(self):
        self.assertEqual(urutkan_tenggat([]), [])

    def test_tc26_satu_kegiatan(self):
        objek = tugas(1, "10-12-2026")
        self.assertEqual(urutkan_tenggat([objek]), [objek])

    def test_tc27_urut_tenggat(self):
        daftar = [tugas(1, "10-12-2026", 2), tugas(2, "03-12-2026", 1),
                  tugas(3, "07-12-2026", 3), tugas(4, "01-12-2026", 2)]
        hasil = [k.tenggat.day for k in urutkan_tenggat(daftar)]
        self.assertEqual(hasil, [1, 3, 7, 10])

    def test_tc28_tenggat_sama_urut_prioritas(self):
        daftar = [tugas(1, "05-12-2026", 3), tugas(2, "05-12-2026", 1), tugas(3, "05-12-2026", 2)]
        self.assertEqual([k.prioritas for k in urutkan_tenggat(daftar)], [1, 2, 3])

    def test_tc29_lintas_tahun(self):
        daftar = [tugas(1, "02-01-2027"), tugas(2, "30-12-2026")]
        self.assertEqual([k.id for k in urutkan_tenggat(daftar)], [2, 1])

    def test_tc30_list_asli_tidak_berubah(self):
        daftar = [tugas(1, "10-12-2026"), tugas(2, "03-12-2026")]
        urutkan_tenggat(daftar)
        self.assertEqual([k.id for k in daftar], [1, 2])


class TestF4CariFilterTandaiHapus(unittest.TestCase):
    """TC-31 sampai TC-42."""

    def setUp(self):
        self.daftar = [
            tugas(1, "10-12-2026", nama="Laporan Praktikum", kategori="Sistem Operasi"),
            tugas(2, "30-11-2026", nama="Kuis", kategori="Sistem Operasi"),
            aktivitas(3, "20-12-2026", nama="Rapat angkatan"),
        ]
        self.daftar[0].tandai_selesai()

    def cari(self, kata_kunci="", jenis="Semua", status="Semua", kategori="Semua"):
        return [k.id for k in filter_kegiatan(self.daftar, kata_kunci, jenis, status,
                                              kategori, HARI_INI)]

    def test_tc31_tidak_peka_huruf(self):
        self.assertEqual(self.cari("laporan"), [1])

    def test_tc32_cari_mata_kuliah(self):
        self.assertEqual(self.cari("sistem operasi"), [1, 2])

    def test_tc33_tidak_ada_hasil(self):
        self.assertEqual(self.cari("zzz"), [])

    def test_tc34_kata_kunci_spasi(self):
        self.assertEqual(self.cari("   "), [1, 2, 3])

    def test_tc35_filter_jenis(self):
        self.assertEqual(self.cari(jenis="Aktivitas"), [3])

    def test_tc36_tc37_filter_status(self):
        self.assertEqual(self.cari(status="Terlambat"), [2])
        self.assertEqual(self.cari(status="Selesai"), [1])
        self.assertEqual(self.cari(status="Belum Selesai"), [2, 3])
        self.assertEqual(self.cari(status="Aman"), [3])

    def test_filter_kategori(self):
        self.assertEqual(self.cari(kategori="Himpunan Mahasiswa"), [3])

    def test_tc38_kategori_unik(self):
        self.assertEqual(ambil_kategori_unik(self.daftar),
                         ["Semua", "Himpunan Mahasiswa", "Sistem Operasi"])

    def test_tc39_tc40_tandai_selesai(self):
        objek = self.daftar[1]
        self.assertTrue(objek.tandai_selesai())
        self.assertEqual(objek.label_urgensi(HARI_INI), "-")
        self.assertFalse(objek.tandai_selesai())

    def test_tc41_hapus_satu(self):
        indeks = {k.id: k for k in self.daftar}
        self.assertTrue(hapus_kegiatan(self.daftar, indeks, 2))
        self.assertNotIn(2, indeks)
        self.assertEqual([k.id for k in self.daftar], [1, 3])
        self.assertEqual(hitung_rekap(self.daftar, HARI_INI)[0], 2)
        self.assertFalse(hapus_kegiatan(self.daftar, indeks, 99))

    def test_tc42_hapus_semua(self):
        indeks = {k.id: k for k in self.daftar}
        for id_kegiatan in (1, 2, 3):
            hapus_kegiatan(self.daftar, indeks, id_kegiatan)
        self.assertEqual(self.daftar, [])
        self.assertEqual(ubah_ke_tabel(self.daftar), [])

    def test_ambil_id(self):
        self.assertEqual(ambil_id("12 - Laporan - bab 1"), 12)
        self.assertIsNone(ambil_id("abc"))


class TestF5Rekap(unittest.TestCase):
    """TC-43 sampai TC-47."""

    def test_tc43_kosong(self):
        self.assertEqual(hitung_rekap([], HARI_INI), (0, 0, 0, 0.0, {}))

    def test_tc44_sepertiga(self):
        daftar = [tugas(1, "10-12-2026"), tugas(2, "10-12-2026"), tugas(3, "10-12-2026")]
        daftar[0].tandai_selesai()
        self.assertEqual(hitung_rekap(daftar, HARI_INI)[3], 33.3)

    def test_tc45_semua_selesai(self):
        daftar = [tugas(i, "10-12-2026") for i in range(1, 5)]
        for objek in daftar:
            objek.tandai_selesai()
        self.assertEqual(hitung_rekap(daftar, HARI_INI)[3], 100.0)

    def test_tc46_per_kategori(self):
        daftar = [tugas(1, "10-12-2026", kategori="Dasar-Dasar Pemrograman"),
                  tugas(2, "10-12-2026", kategori="Dasar-Dasar Pemrograman"),
                  aktivitas(3, "10-12-2026")]
        daftar[0].tandai_selesai()
        self.assertEqual(hitung_rekap(daftar, HARI_INI)[4], {
            "Dasar-Dasar Pemrograman": {"total": 2, "selesai": 1},
            "Himpunan Mahasiswa": {"total": 1, "selesai": 0},
        })

    def test_tc47_terlambat_lalu_selesai(self):
        objek = tugas(1, "30-11-2026")
        self.assertEqual(hitung_rekap([objek], HARI_INI)[2], 1)
        objek.tandai_selesai()
        self.assertEqual(hitung_rekap([objek], HARI_INI)[2], 0)

    def test_ubah_rekap_ke_tabel(self):
        baris = ubah_rekap_ke_tabel({"OS": {"total": 3, "selesai": 1}})
        self.assertEqual(baris, [{"Mata Kuliah/Organisasi": "OS", "Total": 3,
                                  "Selesai": 1, "Progres": "33.3%"}])

    def test_progres_kumulatif(self):
        daftar = [tugas(1, "10-12-2026"), tugas(2, "03-12-2026"), tugas(3, "10-12-2026"),
                  tugas(4, "20-12-2026")]
        daftar[1].tandai_selesai()
        daftar[2].tandai_selesai()
        self.assertEqual(hitung_progres_kumulatif(daftar), [
            {"Tanggal": "03-12-2026", "Total": 1, "Selesai": 1},
            {"Tanggal": "10-12-2026", "Total": 3, "Selesai": 2},
            {"Tanggal": "20-12-2026", "Total": 4, "Selesai": 2},
        ])
        self.assertEqual(hitung_progres_kumulatif([]), [])

    def test_ke_dict_berisi_pencatat(self):
        baris = tugas(1, "10-12-2026").ke_dict(HARI_INI)
        self.assertEqual(baris["Dicatat Oleh"], "Uji")
        self.assertEqual(baris["Tenggat"], "10-12-2026")
        self.assertEqual(baris["Sisa Hari"], 9)



DATA_KELAS_UJI = [
    {"nama": "Laporan kelompok", "jenis": "Tugas", "kategori": "Sistem Operasi",
     "tenggat": "10-12-2026", "prioritas": 2, "pencatat": "Pengelola kelas"},
    {"nama": "Presentasi", "jenis": "Tugas", "kategori": "Desain UI/UX",
     "tenggat": "12-12-2026", "prioritas": 1, "pencatat": "Pengelola kelas"},
]


class TestPenyimpananBrowser(unittest.TestCase):
    """TC-49, TC-63 sampai TC-66: data tetap ada setelah refresh (localStorage)."""

    def buat_simpanan(self):
        daftar, indeks, id_berikutnya = muat_data_awal(DATA_KELAS_UJI)
        indeks[1].tandai_selesai()
        rapat = buat_kegiatan(id_berikutnya, "Rapat", "Aktivitas", "Himpunan Mahasiswa",
                              ubah_tanggal("06-12-2026"), 3, "pribadi", "Budi")
        simpan_kegiatan(daftar, indeks, rapat)
        hapus_kegiatan(daftar, indeks, 2)
        return ubah_ke_simpanan(daftar, id_berikutnya + 1, "Budi", DATA_KELAS_UJI)

    def test_tc49_simpan_lalu_muat_sama_persis(self):
        hasil = muat_simpanan(self.buat_simpanan(), DATA_KELAS_UJI)
        daftar, indeks, id_berikutnya, pencatat = hasil
        self.assertEqual(sorted(indeks), [1, 3])           # ID 2 tetap terhapus
        self.assertTrue(indeks[1].selesai)
        self.assertIsInstance(indeks[3], Aktivitas)
        self.assertEqual(indeks[3].ambil_kategori(), "Himpunan Mahasiswa")
        self.assertEqual(indeks[3].pencatat, "Budi")
        self.assertEqual(indeks[3].tenggat, date(2026, 12, 6))
        self.assertEqual(id_berikutnya, 4)
        self.assertEqual(pencatat, "Budi")

    def test_tc63_tugas_kelas_baru_ikut_dimuat(self):
        data_baru = DATA_KELAS_UJI + [
            {"nama": "Kuis", "jenis": "Tugas", "kategori": "Matematika Komputer",
             "tenggat": "15-12-2026", "prioritas": 2, "pencatat": "Pengelola kelas"}]
        daftar, indeks, id_berikutnya, _ = muat_simpanan(self.buat_simpanan(), data_baru)
        self.assertEqual(sorted(indeks), [1, 3, 4])
        self.assertEqual(indeks[4].nama, "Kuis")
        self.assertEqual(indeks[4].sumber, "kelas")
        self.assertEqual(id_berikutnya, 5)

    def test_tc64_simpanan_rusak_ditolak(self):
        rusak = self.buat_simpanan()
        rusak["kegiatan"][0]["tenggat"] = "31-02-2026"
        self.assertIsNone(muat_simpanan(rusak, DATA_KELAS_UJI))
        self.assertIsNone(muat_simpanan({"versi": 1}, DATA_KELAS_UJI))
        self.assertIsNone(muat_simpanan("bukan dict", DATA_KELAS_UJI))
        self.assertIsNone(muat_simpanan(None, DATA_KELAS_UJI))

    def test_tc65_versi_lain_ditolak(self):
        simpanan = self.buat_simpanan()
        simpanan["versi"] = 99
        self.assertIsNone(muat_simpanan(simpanan, DATA_KELAS_UJI))

    def test_tc66_id_ganda_atau_prioritas_salah_ditolak(self):
        ganda = self.buat_simpanan()
        ganda["kegiatan"][1]["id"] = ganda["kegiatan"][0]["id"]
        self.assertIsNone(muat_simpanan(ganda, DATA_KELAS_UJI))
        salah = self.buat_simpanan()
        salah["kegiatan"][0]["prioritas"] = 7
        self.assertIsNone(muat_simpanan(salah, DATA_KELAS_UJI))


if __name__ == "__main__":
    unittest.main()
