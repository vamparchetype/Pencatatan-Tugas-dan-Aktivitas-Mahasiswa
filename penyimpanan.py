"""Penyimpanan data di browser (localStorage) agar perubahan tetap ada setelah refresh.

Alurnya:
1. Sesi baru: komponen diminta membaca localStorage lalu mengirim isinya ke Python.
2. Callback terapkan_data_browser() membangun ulang kegiatan dari isi itu (logika.py).
3. Setelah itu, setiap run mengirim data terbaru ke komponen untuk ditulis ke localStorage.
Data hanya tersimpan di browser perangkat ini; tidak ada database.
"""

# pyrefly: ignore[missing-import]
import streamlit as st

from data_awal import DATA_AWAL_KELAS
from logika import muat_simpanan, ubah_ke_simpanan

KUNCI_KOMPONEN = "penyimpanan_browser"

_JS = """
const KUNCI_LOCAL_STORAGE = "antideadline-kegiatan-v1"

export default function (component) {
  const { data, setStateValue } = component
  if (!data) return

  if (data.muat) {
    let isi = null
    try {
      const teks = window.localStorage.getItem(KUNCI_LOCAL_STORAGE)
      if (teks) isi = JSON.parse(teks)
    } catch (e) {
      isi = null
    }
    setStateValue("tersimpan", { ada: isi !== null, isi: isi })
    return
  }

  if (data.simpan) {
    try {
      window.localStorage.setItem(KUNCI_LOCAL_STORAGE, JSON.stringify(data.simpan))
    } catch (e) {
      // localStorage penuh atau dimatikan: aplikasi tetap jalan seperti biasa.
    }
  }
}
"""

_KOMPONEN_PENYIMPANAN = st.components.v2.component("penyimpanan_browser", js=_JS)


# Konsep: Callback, percabangan, membongkar tuple (unpacking)
# Fungsi: Mengganti data sesi dengan data yang tersimpan di browser, bila ada dan tidak rusak.
def terapkan_data_browser():
    """Callback: memuat kegiatan yang dikirim browser, sekali di awal sesi."""
    st.session_state.data_browser_dimuat = True
    kiriman = st.session_state[KUNCI_KOMPONEN].tersimpan
    if type(kiriman) is not dict or not kiriman.get("ada"):
        return                                    # belum ada simpanan: pakai data kelas
    hasil = muat_simpanan(kiriman.get("isi"), DATA_AWAL_KELAS)
    if hasil is None:
        return                                    # simpanan rusak: pakai data kelas
    daftar, indeks, id_berikutnya, pencatat = hasil
    st.session_state.daftar_kegiatan = daftar
    st.session_state.indeks = indeks
    st.session_state.id_berikutnya = id_berikutnya
    st.session_state.konfirmasi_hapus = None
    if pencatat != "":
        st.session_state.nama_pencatat = pencatat


# Konsep: Percabangan, dictionary, komponen Streamlit
# Fungsi: Meminta data dari browser di awal sesi, lalu mengirim data terbaru untuk disimpan.
def sinkronkan_browser():
    """Memasang komponen penyimpanan: minta data saat sesi baru, lalu simpan setiap perubahan."""
    if st.session_state.data_browser_dimuat:
        data = {
            "muat": False,
            "simpan": ubah_ke_simpanan(st.session_state.daftar_kegiatan,
                                       st.session_state.id_berikutnya,
                                       st.session_state.get("nama_pencatat", ""),
                                       DATA_AWAL_KELAS),
        }
    else:
        data = {"muat": True, "simpan": None}
    _KOMPONEN_PENYIMPANAN(key=KUNCI_KOMPONEN, data=data, height=0,
                          on_tersimpan_change=terapkan_data_browser)
