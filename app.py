"""Antarmuka Streamlit untuk Pencatatan Tugas & Aktivitas Mahasiswa.

File ini hanya berisi tampilan dan pemanggilan fungsi.
Seluruh logika ada di logika.py; data awal kelas ada di data_awal.py.
"""

import pandas as pd
import streamlit as st

from data_awal import DATA_AWAL_KELAS
from logika import (
    JENIS_KEGIATAN,
    LABEL_PRIORITAS,
    PILIHAN_STATUS,
    ambil_id,
    ambil_kategori_unik,
    buat_kegiatan,
    filter_kegiatan,
    hapus_kegiatan,
    hitung_peringatan,
    hitung_rekap,
    muat_data_awal,
    simpan_kegiatan,
    ubah_ke_tabel,
    ubah_rekap_ke_tabel,
    ubah_tanggal,
    urutkan_tenggat,
    validasi_input,
    validasi_pencatat,
)

MENU = ("Daftar Kegiatan", "Tambah Kegiatan", "Rekap Progres")

# Warna label urgensi (DESIGN.md). Teks label tetap tampil, warna hanya penegas.
WARNA_URGENSI = {
    "Terlambat": "background-color: #FEF2F2; color: #B91C1C",
    "Mendesak": "background-color: #FFFBEB; color: #B45309",
    "Segera": "background-color: #EFF6FF; color: #1D4ED8",
    "Aman": "background-color: #F0FDF4; color: #15803D",
}


# ---------------------------------------------------------------------------
# Data sesi dan pesan
# ---------------------------------------------------------------------------

def inisialisasi_data():
    """Memuat daftar tugas kelas ke st.session_state tepat satu kali per sesi."""
    if "daftar_kegiatan" not in st.session_state:
        daftar, indeks, id_berikutnya = muat_data_awal(DATA_AWAL_KELAS)
        st.session_state.daftar_kegiatan = daftar
        st.session_state.indeks = indeks
        st.session_state.id_berikutnya = id_berikutnya
    st.session_state.setdefault("pesan", None)
    st.session_state.setdefault("konfirmasi_hapus", None)


def simpan_pesan(jenis, teks, judul=None):
    """Menyimpan pesan dari callback agar tampil pada run berikutnya."""
    st.session_state.pesan = (jenis, teks, judul)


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


def warna_urgensi(nilai):
    """Mengembalikan gaya CSS untuk satu sel kolom Urgensi (dipakai pandas Styler)."""
    return WARNA_URGENSI.get(nilai, "")


# ---------------------------------------------------------------------------
# Callback tombol (berjalan sebelum skrip dijalankan ulang)
# ---------------------------------------------------------------------------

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


def proses_simpan():
    """Memvalidasi form tambah lalu menyimpan kegiatan baru bila valid."""
    nama = st.session_state.form_nama
    jenis = st.session_state.form_jenis
    kategori = st.session_state.form_kategori
    tanggal = st.session_state.form_tanggal
    prioritas = st.session_state.form_prioritas
    pencatat = st.session_state.nama_pencatat

    kesalahan = validasi_pencatat(pencatat) + validasi_input(nama, kategori, tanggal, prioritas)
    if len(kesalahan) > 0:
        daftar_pesan = ""
        for pesan in kesalahan:
            daftar_pesan += f"- {pesan}\n"
        simpan_pesan("error", daftar_pesan, judul="Kegiatan belum disimpan")
        return

    id_baru = st.session_state.id_berikutnya
    kegiatan = buat_kegiatan(id_baru, nama, jenis, kategori, ubah_tanggal(tanggal),
                             prioritas, "pribadi", pencatat)
    simpan_kegiatan(st.session_state.daftar_kegiatan, st.session_state.indeks, kegiatan)
    st.session_state.id_berikutnya += 1
    simpan_pesan("sukses", f"“{kegiatan.nama}” tersimpan sebagai {kegiatan.jenis} "
                           f"(ID {kegiatan.id}). Lihat di menu Daftar Kegiatan.")
    # Kosongkan form setelah berhasil; isian tetap ada bila validasi gagal.
    st.session_state.form_nama = ""
    st.session_state.form_kategori = ""
    st.session_state.form_tanggal = ""


# ---------------------------------------------------------------------------
# Bagian tampilan
# ---------------------------------------------------------------------------

def tampilkan_sidebar():
    """Menampilkan sidebar: nama pencatat, menu, dan catatan penyimpanan."""
    with st.sidebar:
        st.header("AntiDeadline")
        st.caption("Pencatatan tugas & aktivitas mahasiswa TI01-Siang")
        st.text_input(
            "Nama kamu",
            key="nama_pencatat",
            placeholder="contoh: Budi Santoso",
            help="Nama ini dicatat di setiap kegiatan yang kamu tambahkan.",
        )
        menu = st.selectbox("Menu", MENU, key="menu", on_change=batal_hapus)
        st.caption(
            "Data yang kamu tambahkan hanya tersimpan selama tab ini terbuka. "
            "Saat halaman di-refresh, data kembali ke daftar tugas kelas."
        )
    return menu


def tampilkan_peringatan():
    """Menampilkan pengingat jumlah kegiatan Terlambat dan Mendesak bila ada."""
    terlambat, mendesak = hitung_peringatan(st.session_state.daftar_kegiatan)
    if terlambat > 0 or mendesak > 0:
        st.warning(
            f"{terlambat} kegiatan terlambat dan {mendesak} kegiatan mendesak "
            "(tenggat 0–2 hari lagi).",
            icon=":material/alarm:",
        )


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


def halaman_daftar():
    """Halaman Daftar Kegiatan: urut tenggat, cari, filter, tandai, hapus (F2-F4)."""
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
        st.info("Belum ada kegiatan. Tambahkan lewat menu Tambah Kegiatan.",
                icon=":material/inbox:")
        return
    if len(hasil) == 0:
        st.info("Tidak ada kegiatan yang cocok. Coba kata kunci lain atau ubah filter ke Semua.",
                icon=":material/search_off:")
        return

    st.caption(f"Menampilkan {len(hasil)} dari {len(daftar)} kegiatan, "
               "urut dari tenggat terdekat.")
    tampilkan_tabel(hasil)
    tampilkan_aksi(hasil)
    tampilkan_konfirmasi_hapus()


def tampilkan_form_tambah():
    """Halaman Tambah Kegiatan: form input dengan validasi (F1)."""
    st.header("Tambah kegiatan")
    if st.session_state.nama_pencatat.strip() == "":
        st.info("Isi **Nama kamu** di sidebar dulu. Nama itu dicatat di setiap kegiatan "
                "yang kamu tambahkan.", icon=":material/badge:")
    tampilkan_pesan()

    with st.form("form_tambah"):
        st.text_input("Nama kegiatan", key="form_nama",
                      placeholder="contoh: Laporan praktikum")
        st.selectbox("Jenis", JENIS_KEGIATAN, key="form_jenis")
        st.text_input("Mata kuliah/organisasi", key="form_kategori",
                      placeholder="contoh: Sistem Operasi atau Himpunan Mahasiswa")
        st.text_input("Tenggat (DD-MM-YYYY)", key="form_tanggal",
                      placeholder="contoh: 07-12-2026")
        st.selectbox("Prioritas", (1, 2, 3), key="form_prioritas", index=1,
                     format_func=lambda angka: f"{angka} - {LABEL_PRIORITAS[angka]}")
        st.form_submit_button("Simpan", type="primary", icon=":material/save:",
                              on_click=proses_simpan)


def halaman_rekap():
    """Halaman Rekap Progres: angka ringkasan dan progres per kategori (F5)."""
    st.header("Rekap progres")
    total, selesai, terlambat, persen, per_kategori = hitung_rekap(
        st.session_state.daftar_kegiatan)

    kolom = st.columns(4)
    kolom[0].metric("Total kegiatan", total, border=True)
    kolom[1].metric("Selesai", selesai, border=True)
    kolom[2].metric("Terlambat", terlambat, border=True)
    kolom[3].metric("Persentase selesai", f"{persen}%", border=True)

    if total == 0:
        st.info("Belum ada kegiatan. Tambahkan lewat menu Tambah Kegiatan.",
                icon=":material/inbox:")
        return
    st.subheader("Progres per mata kuliah/organisasi")
    st.table(pd.DataFrame(ubah_rekap_ke_tabel(per_kategori)), hide_index=True,
             alt="Jumlah kegiatan total dan selesai per mata kuliah/organisasi")


# ---------------------------------------------------------------------------
# Alur utama
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="Pencatatan Tugas & Aktivitas Mahasiswa",
    page_icon=":material/event_available:",
    layout="wide",
)

inisialisasi_data()
menu = tampilkan_sidebar()
st.title("Pencatatan Tugas & Aktivitas Mahasiswa")
tampilkan_peringatan()

if menu == "Daftar Kegiatan":
    halaman_daftar()
elif menu == "Tambah Kegiatan":
    tampilkan_form_tambah()
else:
    halaman_rekap()
