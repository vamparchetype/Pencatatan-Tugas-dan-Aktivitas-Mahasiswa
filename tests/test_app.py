"""Uji antarmuka (app.py) dengan st.testing.v1.AppTest, tanpa browser.

Jalankan dari folder proyek:
    python -m unittest discover -s tests -t .
"""

import unittest
from datetime import date
from pathlib import Path

from streamlit.testing.v1 import AppTest

from data_awal import DATA_AWAL_KELAS

FILE_APP = str(Path(__file__).resolve().parent.parent / "app.py")
HALAMAN_DAFTAR = "app_pages/daftar.py"
HALAMAN_TAMBAH = "app_pages/tambah.py"
HALAMAN_REKAP = "app_pages/rekap.py"


def buka_app():
    """Menjalankan app.py dari awal dan mengembalikan objek AppTest."""
    at = AppTest.from_file(FILE_APP, default_timeout=30)
    return at.run()


def isi_form(at, nama="Laporan Praktikum", kategori="Sistem Operasi",
             tanggal=date(2026, 12, 10), jenis="Tugas"):
    """Mengisi form Tambah Kegiatan lalu menekan Simpan.

    Untuk Tugas, kategori=None berarti mata kuliah tidak dipilih.
    tanggal=None berarti tenggat tidak dipilih.
    """
    at.selectbox(key="form_jenis").select(jenis).run()
    at.text_input(key="form_nama").set_value(nama)
    if jenis == "Tugas":
        if kategori is not None:
            at.selectbox(key="form_matkul").select(kategori)
    else:
        at.text_input(key="form_organisasi").set_value(kategori)
    at.date_input(key="form_tanggal").set_value(tanggal)
    at.form_submit_button[0].click().run()
    return at


class TestApp(unittest.TestCase):

    def test_halaman_awal_memuat_data_kelas(self):
        at = buka_app()
        self.assertFalse(at.exception)
        self.assertEqual(len(at.dataframe[0].value), len(DATA_AWAL_KELAS))
        self.assertIn("Dicatat Oleh", at.dataframe[0].value.columns)

    def test_semua_halaman_terbuka_tanpa_error(self):
        at = buka_app()
        for halaman in (HALAMAN_TAMBAH, HALAMAN_REKAP, HALAMAN_DAFTAR):
            at.switch_page(halaman).run()
            self.assertFalse(at.exception, halaman)
        self.assertFalse(at.selectbox(key="filter_jenis").disabled)  # kembali ke Daftar

    def test_menu_sidebar_bukan_dropdown(self):
        at = buka_app()
        self.assertNotIn("menu", [s.key for s in at.selectbox])

    def test_tambah_tanpa_nama_pencatat_ditolak(self):
        at = buka_app()
        at.switch_page(HALAMAN_TAMBAH).run()
        isi_form(at)
        self.assertFalse(at.exception)
        self.assertTrue(at.error)
        self.assertIn("Nama kamu wajib diisi", at.error[0].value)
        self.assertEqual(len(at.session_state.daftar_kegiatan), len(DATA_AWAL_KELAS))

    def test_tc15_semua_kesalahan_tampil_dan_isian_tetap(self):
        at = buka_app()
        at.text_input(key="nama_pencatat").set_value("Budi").run()
        at.switch_page(HALAMAN_TAMBAH).run()
        isi_form(at, nama="", tanggal=None)
        self.assertIn("Nama kegiatan wajib diisi", at.error[0].value)
        self.assertIn("Format tanggal", at.error[0].value)
        self.assertEqual(at.selectbox(key="form_matkul").value, "Sistem Operasi")

    def test_tc01_tc48_tambah_lalu_pindah_menu(self):
        at = buka_app()
        at.text_input(key="nama_pencatat").set_value("Budi").run()
        at.switch_page(HALAMAN_TAMBAH).run()
        isi_form(at)
        self.assertFalse(at.exception)
        self.assertTrue(at.success)
        self.assertEqual(at.text_input(key="form_nama").value, "")   # form dikosongkan
        self.assertIsNone(at.date_input(key="form_tanggal").value)
        self.assertEqual(at.session_state.daftar_kegiatan[-1].tenggat, date(2026, 12, 10))
        at.switch_page(HALAMAN_DAFTAR).run()
        tabel = at.dataframe[0].value
        self.assertEqual(len(tabel), len(DATA_AWAL_KELAS) + 1)
        baris_baru = tabel[tabel["Nama"] == "Laporan Praktikum"].iloc[0]
        self.assertEqual(baris_baru["Dicatat Oleh"], "Budi")
        self.assertEqual(baris_baru["Sumber"], "pribadi")

    def test_tugas_tanpa_mata_kuliah_ditolak(self):
        at = buka_app()
        at.text_input(key="nama_pencatat").set_value("Budi").run()
        at.switch_page(HALAMAN_TAMBAH).run()
        isi_form(at, kategori=None)
        self.assertIn("Mata kuliah/organisasi wajib diisi", at.error[0].value)
        self.assertEqual(at.selectbox(key="form_matkul").options[0], "Senin - Bahasa Indonesia")

    def test_aktivitas_bebas_dan_muncul_di_pengingat(self):
        at = buka_app()
        at.text_input(key="nama_pencatat").set_value("Budi").run()
        at.switch_page(HALAMAN_TAMBAH).run()
        isi_form(at, nama="Mentoring angkatan", kategori="Mentoring", tanggal=date.today(),
                 jenis="Aktivitas")
        self.assertFalse(at.exception)
        self.assertTrue(at.success)
        self.assertIn("Mentoring angkatan (Mentoring): hari ini", at.warning[0].value)
        at.switch_page(HALAMAN_DAFTAR).run()
        tabel = at.dataframe[0].value
        baris = tabel[tabel["Nama"] == "Mentoring angkatan"].iloc[0]
        self.assertEqual(baris["Jenis"], "Aktivitas")
        self.assertEqual(baris["Hari Kuliah"], "-")

    def test_tc33_pencarian_tanpa_hasil(self):
        at = buka_app()
        at.text_input(key="filter_kata_kunci").set_value("zzz").run()
        self.assertFalse(at.dataframe)
        self.assertIn("Tidak ada kegiatan yang cocok", at.info[0].value)

    def test_tc39_tc40_tandai_selesai(self):
        at = buka_app()
        pilihan = at.selectbox(key="pilih_kegiatan").value
        at.button(key="tombol_selesai").click().run()
        self.assertTrue(at.success)
        tabel = at.dataframe[0].value
        id_pilih = int(pilihan.split(" - ")[0])
        self.assertEqual(tabel[tabel["ID"] == id_pilih].iloc[0]["Status"], "Selesai")
        at.selectbox(key="pilih_kegiatan").select(pilihan).run()
        at.button(key="tombol_selesai").click().run()
        self.assertIn("sudah selesai", at.info[0].value)

    def test_tc41_hapus_dengan_konfirmasi(self):
        at = buka_app()
        at.button(key="tombol_hapus").click().run()
        self.assertEqual(len(at.dataframe[0].value), len(DATA_AWAL_KELAS))  # belum terhapus
        at.button(key="tombol_batal_hapus").click().run()
        self.assertIsNone(at.session_state.konfirmasi_hapus)
        at.button(key="tombol_hapus").click().run()
        at.button(key="tombol_ya_hapus").click().run()
        self.assertFalse(at.exception)
        self.assertEqual(len(at.dataframe[0].value), len(DATA_AWAL_KELAS) - 1)
        self.assertEqual(len(at.session_state.indeks), len(DATA_AWAL_KELAS) - 1)

    def test_tc42_hapus_semua(self):
        at = buka_app()
        for _ in range(len(DATA_AWAL_KELAS)):
            at.button(key="tombol_hapus").click().run()
            at.button(key="tombol_ya_hapus").click().run()
        self.assertFalse(at.exception)
        self.assertFalse(at.dataframe)
        self.assertIn("Belum ada kegiatan", at.info[0].value)
        at.switch_page(HALAMAN_REKAP).run()
        self.assertFalse(at.exception)
        self.assertEqual(at.metric[3].value, "0.0%")

    def test_rekap_menampilkan_metrik_dan_tabel(self):
        at = buka_app()
        at.switch_page(HALAMAN_REKAP).run()
        self.assertEqual(at.metric[0].value, str(len(DATA_AWAL_KELAS)))
        self.assertEqual(len(at.table), 1)

    def test_rekap_grafik_garis_biru_dan_ungu(self):
        at = buka_app()
        at.switch_page(HALAMAN_REKAP).run()
        self.assertFalse(at.exception)
        grafik = at.echarts_chart[0]
        seri = grafik.spec["series"]
        self.assertEqual([s["type"] for s in seri], ["line", "line"])
        self.assertEqual([s["itemStyle"]["color"] for s in seri], ["#3B82F6", "#8B5CF6"])
        sumber = grafik.spec["dataset"]["source"]
        data = grafik.datasets[sumber["name"]]
        self.assertEqual(int(data["Total"].iloc[-1]), len(DATA_AWAL_KELAS))

    def test_grafik_berubah_setelah_tandai_selesai(self):
        at = buka_app()
        at.button(key="tombol_selesai").click().run()
        at.switch_page(HALAMAN_REKAP).run()
        grafik = at.echarts_chart[0]
        data = grafik.datasets[grafik.spec["dataset"]["source"]["name"]]
        self.assertEqual(int(data["Selesai"].iloc[-1]), 1)


if __name__ == "__main__":
    unittest.main()
