"""Halaman Daftar Kegiatan: urut tenggat, cari, filter, tandai selesai, hapus (F2-F4)."""

import pandas as pd
# pyrefly: ignore[missing-import]
import streamlit as st

from logika import (
    JENIS_KEGIATAN,
    PILIHAN_STATUS,
    ambil_id,
    ambil_kategori_unik,
    filter_kegiatan,
    hapus_kegiatan,
    ubah_ke_tabel,
    urutkan_tenggat,
)
from tampilan import simpan_pesan, tampilkan_pesan

# Warna label urgensi (DESIGN.md). Teks label tetap tampil, warna hanya penegas.
WARNA_URGENSI = {
    "Terlambat": "background-color: #FEF2F2; color: #B91C1C",
    "Mendesak": "background-color: #FFFBEB; color: #B45309",
    "Segera": "background-color: #EFF6FF; color: #1D4ED8",
    "Aman": "background-color: #F0FDF4; color: #15803D",
}


def warna_urgensi(nilai):
    """Mengembalikan gaya CSS untuk satu sel kolom Urgensi (dipakai pandas Styler)."""
    return WARNA_URGENSI.get(nilai, "")


def aksi_tandai_selesai():
    """Menandai kegiatan yang dipilih sebagai selesai."""
    st.session_state.konfirmasi_hapus = None
    id_pilih = ambil_id(st.session_state.pilih_kegiatan)
    kegiatan = st.session_state.indeks.get(id_pilih)
    if kegiatan is None:
        simpan_pesan("error", "Kegiatan tidak ditemukan.")
    elif kegiatan.tandai_selesai():
        simpan_pesan("sukses", f"“{kegiatan.nama}” ditandai selesai.")
    else:
        simpan_pesan("info", f"“{kegiatan.nama}” sudah selesai sebelumnya.")


def aksi_minta_hapus():
    """Meminta konfirmasi sebelum menghapus kegiatan yang dipilih."""
    id_pilih = ambil_id(st.session_state.pilih_kegiatan)
    if id_pilih not in st.session_state.indeks:
        simpan_pesan("error", "Kegiatan tidak ditemukan.")
        return
    st.session_state.konfirmasi_hapus = id_pilih


def aksi_hapus():
    """Menghapus kegiatan setelah pengguna menekan "Ya, hapus"."""
    id_hapus = st.session_state.konfirmasi_hapus
    st.session_state.konfirmasi_hapus = None
    kegiatan = st.session_state.indeks.get(id_hapus)
    if kegiatan is None:
        simpan_pesan("error", "Kegiatan tidak ditemukan.")
        return
    hapus_kegiatan(st.session_state.daftar_kegiatan, st.session_state.indeks, id_hapus)
    simpan_pesan("sukses", f"“{kegiatan.nama}” dihapus.")


def batal_hapus():
    """Membatalkan permintaan hapus yang sedang menunggu konfirmasi."""
    st.session_state.konfirmasi_hapus = None


def tampilkan_tabel(hasil):
    """Menampilkan tabel kegiatan dengan kolom Urgensi berwarna."""
    tabel = pd.DataFrame(ubah_ke_tabel(hasil))
    tabel_berwarna = tabel.style.map(warna_urgensi, subset=["Urgensi"])
    st.dataframe(
        tabel_berwarna,
        hide_index=True,
        alt="Daftar kegiatan, urut dari tenggat terdekat",
        column_config={
            "ID": st.column_config.NumberColumn("ID", width="small"),
            "Nama": st.column_config.TextColumn("Nama", width="large"),
        },
    )


def tampilkan_aksi(hasil):
    """Menampilkan pilihan kegiatan dan tombol Tandai selesai / Hapus."""
    st.subheader("Tandai selesai atau hapus")
    pilihan = []
    for kegiatan in hasil:
        pilihan.append(f"{kegiatan.id} - {kegiatan.nama}")
    kolom = st.columns([4, 1, 1], vertical_alignment="bottom")
    kolom[0].selectbox("Pilih kegiatan", pilihan, key="pilih_kegiatan")
    kolom[1].button("Tandai selesai", key="tombol_selesai", type="primary",
                    icon=":material/check:", on_click=aksi_tandai_selesai, width="stretch")
    kolom[2].button("Hapus", key="tombol_hapus", icon=":material/delete:",
                    on_click=aksi_minta_hapus, width="stretch")


def tampilkan_konfirmasi_hapus():
    """Menampilkan konfirmasi hapus bila ada kegiatan yang menunggu dihapus."""
    id_hapus = st.session_state.konfirmasi_hapus
    if id_hapus is None:
        return
    kegiatan = st.session_state.indeks.get(id_hapus)
    if kegiatan is None:
        st.session_state.konfirmasi_hapus = None
        return
    st.warning(f"Hapus “{kegiatan.nama}” dari daftar?", icon=":material/delete:")
    with st.container(horizontal=True):
        st.button("Ya, hapus", key="tombol_ya_hapus", type="primary", on_click=aksi_hapus)
        st.button("Batal", key="tombol_batal_hapus", on_click=batal_hapus)


st.header("Daftar kegiatan")
daftar = st.session_state.daftar_kegiatan

kolom = st.columns([2, 1, 1, 1])
kata_kunci = kolom[0].text_input("Cari", key="filter_kata_kunci",
                                 placeholder="Nama atau mata kuliah/organisasi")
jenis = kolom[1].selectbox("Jenis", ("Semua",) + JENIS_KEGIATAN, key="filter_jenis")
status = kolom[2].selectbox("Status", PILIHAN_STATUS, key="filter_status")
kategori = kolom[3].selectbox("Mata kuliah/organisasi", ambil_kategori_unik(daftar),
                              key="filter_kategori")

hasil = filter_kegiatan(urutkan_tenggat(daftar), kata_kunci, jenis, status, kategori)

tampilkan_pesan()
if len(daftar) == 0:
    st.info("Belum ada kegiatan. Tambahkan lewat menu Tambah Kegiatan.", icon=":material/inbox:")
elif len(hasil) == 0:
    st.info("Tidak ada kegiatan yang cocok. Coba kata kunci lain atau ubah filter ke Semua.",
            icon=":material/search_off:")
else:
    st.caption(f"Menampilkan {len(hasil)} dari {len(daftar)} kegiatan, "
               "urut dari tenggat terdekat.")
    tampilkan_tabel(hasil)
    tampilkan_aksi(hasil)
    tampilkan_konfirmasi_hapus()
