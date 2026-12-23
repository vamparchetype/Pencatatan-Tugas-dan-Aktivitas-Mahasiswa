"""Halaman Tambah Kegiatan: form input dengan validasi (F1)."""

# pyrefly: ignore[missing-import]
import streamlit as st

from logika import (
    DAFTAR_MATA_KULIAH,
    HARI_KULIAH,
    JENIS_KEGIATAN,
    LABEL_PRIORITAS,
    buat_kegiatan,
    simpan_kegiatan,
    ubah_tanggal,
    validasi_input,
    validasi_pencatat,
)
from tampilan import simpan_pesan, tampilkan_pesan


# Konsep: Callback form, percabangan, perulangan for
# Fungsi: Memvalidasi isian, menampilkan kesalahan, atau menyimpan kegiatan baru lalu mengosongkan form.
def proses_simpan():
    """Memvalidasi form tambah lalu menyimpan kegiatan baru bila valid."""
    nama = st.session_state.form_nama
    jenis = st.session_state.form_jenis
    if jenis == "Tugas":
        kategori = st.session_state.form_matkul
        if kategori is None:                      # belum memilih mata kuliah
            kategori = ""
    else:
        kategori = st.session_state.form_organisasi
    tanggal = ""                                  # belum memilih tanggal
    if st.session_state.form_tanggal is not None:
        tanggal = st.session_state.form_tanggal.strftime("%d-%m-%Y")
    prioritas = st.session_state.form_prioritas
    pencatat = st.session_state.nama_pencatat

    kesalahan = validasi_pencatat(pencatat) + validasi_input(nama, jenis, kategori, tanggal,
                                                             prioritas)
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
    if jenis == "Tugas":
        st.session_state.form_matkul = None
    else:
        st.session_state.form_organisasi = ""
    st.session_state.form_tanggal = None


st.header("Tambah kegiatan")
if st.session_state.nama_pencatat.strip() == "":
    st.info("Isi **Nama kamu** di sidebar dulu. Nama itu dicatat di setiap kegiatan "
            "yang kamu tambahkan.", icon=":material/badge:")
tampilkan_pesan()

# Jenis di luar form agar pilihan mata kuliah/organisasi langsung berganti.
jenis = st.selectbox("Jenis", JENIS_KEGIATAN, key="form_jenis",
                     help="Tugas: pilih mata kuliah. Aktivitas (rapat, mentoring): "
                          "isi bebas, tenggat hari apa saja.")
with st.form("form_tambah"):
    st.text_input("Nama kegiatan", key="form_nama", placeholder="Masukkan Nama Kegiatan")
    if jenis == "Tugas":
        st.selectbox("Mata kuliah", DAFTAR_MATA_KULIAH, key="form_matkul", index=None,
                     placeholder="Pilih mata kuliah",
                     format_func=lambda matkul: f"{HARI_KULIAH[matkul]} - {matkul}")
    else:
        st.text_input("Organisasi atau acara", key="form_organisasi",
                      placeholder="Masukkan Acara")
    st.date_input("Tenggat", key="form_tanggal", value=None, format="DD-MM-YYYY")
    st.selectbox("Prioritas", (1, 2, 3), key="form_prioritas", index=1,
                 format_func=lambda angka: f"{angka} - {LABEL_PRIORITAS[angka]}")
    st.form_submit_button("Simpan", type="primary", icon=":material/save:",
                          on_click=proses_simpan)
