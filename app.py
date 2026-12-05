"""Titik masuk aplikasi Streamlit Pencatatan Tugas & Aktivitas Mahasiswa.

File ini hanya berisi tampilan bersama: sidebar, menu, tombol hamburger,
dan pengingat. Isi tiap halaman ada di app_pages/; logika ada di logika.py.
"""

import streamlit as st

from penyimpanan import sinkronkan_browser
from tampilan import HALAMAN, inisialisasi_data, label_menu, tampilkan_peringatan

st.set_page_config(page_icon=":material/event_available:", layout="wide")
inisialisasi_data()

# Menu di sidebar: daftar halaman yang bisa langsung diklik (bukan dropdown).
daftar_halaman = []
for nomor, data in enumerate(HALAMAN):
    daftar_halaman.append(st.Page(data["file"], title=data["judul"], icon=data["ikon"],
                                  help=data["bantuan"], default=(nomor == 0)))
halaman_aktif = st.navigation({"AntiDeadline": daftar_halaman}, position="sidebar")

with st.sidebar:
    st.text_input(
        "Nama kamu",
        key="nama_pencatat",
        placeholder="contoh: Budi Santoso",
        help="Nama ini dicatat di setiap kegiatan yang kamu tambahkan.",
    )
    st.caption(
        "Perubahan tersimpan otomatis di browser ini, jadi tetap ada setelah refresh. "
        "Data tidak terbawa ke perangkat atau browser lain."
    )
    # Komponen tak terlihat: memuat data dari browser lalu menyimpan setiap perubahan.
    sinkronkan_browser()

# Baris judul: tombol hamburger untuk pindah halaman, lalu judul aplikasi.
judul_halaman = []
for data in HALAMAN:
    judul_halaman.append(data["judul"])
with st.container(horizontal=True, vertical_alignment="center"):
    pilihan_menu = st.menu_button(":material/menu:", judul_halaman, key="menu_hamburger",
                                  type="tertiary", help="Menu halaman", format_func=label_menu)
    st.title("Pencatatan Tugas & Aktivitas Mahasiswa")

if pilihan_menu is not None and pilihan_menu != halaman_aktif.title:
    for data in HALAMAN:
        if data["judul"] == pilihan_menu:
            st.switch_page(data["file"])

# Konfirmasi hapus hanya berlaku di halaman Daftar Kegiatan.
if halaman_aktif.title != "Daftar Kegiatan":
    st.session_state.konfirmasi_hapus = None

tampilkan_peringatan()
halaman_aktif.run()
