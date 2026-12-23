"""Bagian tampilan yang dipakai bersama oleh app.py dan halaman di app_pages/.

Berisi daftar halaman (menu), pemuatan data sesi, pesan dari callback,
dan pengingat di atas halaman. Logika tetap ada di logika.py.
"""

# pyrefly: ignore[missing-import]
import streamlit as st

from data_awal import DATA_AWAL_KELAS
from logika import (
    BATAS_DAFTAR_PENGINGAT,
    ambil_pengingat,
    hitung_peringatan,
    muat_data_awal,
    teks_sisa_hari,
)

# Menu aplikasi: list of dict, satu dict per halaman.
HALAMAN = [
    {"judul": "Daftar Kegiatan", "file": "app_pages/daftar.py", "ikon": ":material/checklist:",
     "bantuan": "Semua tugas dan aktivitas, urut dari tenggat terdekat. "
                "Cari, saring, tandai selesai, atau hapus di sini."},
    {"judul": "Tambah Kegiatan", "file": "app_pages/tambah.py", "ikon": ":material/add_circle:",
     "bantuan": "Catat tugas mata kuliah atau aktivitas seperti rapat dan mentoring."},
    {"judul": "Rekap Progres", "file": "app_pages/rekap.py", "ikon": ":material/monitoring:",
     "bantuan": "Angka ringkasan, grafik progres, dan progres per mata kuliah/organisasi."},
]


# Konsep: Pencarian linear pada list of dictionary
# Fungsi: Mencari data halaman menu berdasarkan judulnya.
def cari_halaman(judul):
    """Mengembalikan dict halaman dengan judul tertentu, atau None bila tidak ada."""
    for halaman in HALAMAN:
        if halaman["judul"] == judul:
            return halaman
    return None


# Konsep: Pemanggilan fungsi lain, f-string
# Fungsi: Menyusun teks menu hamburger dari ikon dan judul.
def label_menu(judul):
    """Label menu hamburger: ikon halaman diikuti judulnya."""
    return f"{cari_halaman(judul)['ikon']} {judul}"


# Konsep: Percabangan, st.session_state (data selama sesi)
# Fungsi: Menyiapkan data awal sekali saja supaya tidak kembali ke awal setiap halaman dijalankan ulang.
def inisialisasi_data():
    """Memuat daftar tugas kelas ke st.session_state tepat satu kali per sesi."""
    if "daftar_kegiatan" not in st.session_state:
        daftar, indeks, id_berikutnya = muat_data_awal(DATA_AWAL_KELAS)
        st.session_state.daftar_kegiatan = daftar
        st.session_state.indeks = indeks
        st.session_state.id_berikutnya = id_berikutnya
    st.session_state.setdefault("pesan", None)
    st.session_state.setdefault("konfirmasi_hapus", None)
    st.session_state.setdefault("data_browser_dimuat", False)


# Konsep: Parameter default, tuple
# Fungsi: Menitipkan pesan dari callback untuk ditampilkan pada run berikutnya.
def simpan_pesan(jenis, teks, judul=None):
    """Menyimpan pesan dari callback agar tampil pada run berikutnya."""
    st.session_state.pesan = (jenis, teks, judul)


# Konsep: Percabangan, membongkar tuple (unpacking)
# Fungsi: Menampilkan pesan sukses, info, atau error satu kali lalu mengosongkannya.
def tampilkan_pesan():
    """Menampilkan lalu menghapus pesan yang disimpan oleh callback."""
    pesan = st.session_state.pesan
    if pesan is None:
        return
    jenis, teks, judul = pesan
    if jenis == "sukses":
        st.success(teks, icon=":material/check_circle:")
    elif jenis == "info":
        st.info(teks, icon=":material/info:")
    else:
        st.error(teks, icon=":material/error:", title=judul)
    st.session_state.pesan = None


# Konsep: Perulangan for, irisan list (slicing), penggabungan string
# Fungsi: Menampilkan pengingat berisi nama kegiatan yang terlambat dan mendesak.
def tampilkan_peringatan():
    """Menampilkan pengingat kegiatan Terlambat dan Mendesak beserta namanya."""
    daftar = st.session_state.daftar_kegiatan
    terlambat, mendesak = hitung_peringatan(daftar)
    if terlambat == 0 and mendesak == 0:
        return
    pengingat = ambil_pengingat(daftar)
    isi = ""
    for kegiatan in pengingat[:BATAS_DAFTAR_PENGINGAT]:
        isi += (f"- {kegiatan.nama} ({kegiatan.ambil_kategori()}): "
                f"{teks_sisa_hari(kegiatan.sisa_hari())}\n")
    if len(pengingat) > BATAS_DAFTAR_PENGINGAT:
        isi += f"- dan {len(pengingat) - BATAS_DAFTAR_PENGINGAT} kegiatan lainnya\n"
    st.warning(
        isi,
        icon=":material/alarm:",
        title=f"Pengingat: {terlambat} terlambat, {mendesak} mendesak (tenggat 0–2 hari lagi)",
    )
