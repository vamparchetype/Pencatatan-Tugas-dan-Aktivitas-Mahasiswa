"""Halaman Rekap Progres: angka ringkasan, grafik progres, dan progres per kategori (F5)."""

import pandas as pd
# pyrefly: ignore[missing-import]
import streamlit as st

from logika import hitung_progres_kumulatif, hitung_rekap, ubah_rekap_ke_tabel

BIRU = "#3B82F6"
UNGU = "#8B5CF6"


# Konsep: Fungsi dengan nilai balik dictionary bersarang (nested)
# Fungsi: Membuat pengaturan warna gradien untuk area di bawah garis grafik.
def gradien(warna_atas, warna_bawah):
    """Membuat warna gradien vertikal ECharts untuk area di bawah garis."""
    return {
        "type": "linear", "x": 0, "y": 0, "x2": 0, "y2": 1,
        "colorStops": [{"offset": 0, "color": warna_atas},
                       {"offset": 1, "color": warna_bawah}],
    }


# Konsep: Fungsi berparameter agar kode tidak ditulis dua kali
# Fungsi: Membuat pengaturan satu garis grafik; dipakai untuk garis total dan garis selesai.
def garis(nama, kolom, warna, rgb):
    """Membuat satu seri garis halus dengan titik dan area bergradien.

    rgb: komponen warna "R, G, B" untuk gradien area (pekat di atas, transparan di bawah).
    """
    return {
        "type": "line",
        "name": nama,
        "encode": {"x": "Tanggal", "y": kolom},
        "smooth": True,
        "symbol": "circle",
        "symbolSize": 8,
        "lineStyle": {"width": 3, "color": warna},
        "itemStyle": {"color": warna},
        "areaStyle": {"color": gradien(f"rgba({rgb}, 0.30)", f"rgba({rgb}, 0)")},
        "emphasis": {"focus": "series"},
    }


# Konsep: Pandas DataFrame, dictionary, pemanggilan fungsi
# Fungsi: Menampilkan grafik garis progres dari data kumulatif.
def tampilkan_grafik(daftar):
    """Menampilkan grafik garis progres kumulatif: biru = total, ungu = selesai."""
    data = pd.DataFrame(hitung_progres_kumulatif(daftar))
    terakhir = data.iloc[-1]
    st.echarts_chart(
        {
            "tooltip": {"trigger": "axis"},
            "legend": {"top": 0},
            "dataset": {"source": data},
            "xAxis": {"type": "category", "boundaryGap": False},
            "yAxis": {"type": "value", "minInterval": 1},
            "series": [
                garis("Total kegiatan", "Total", BIRU, "59, 130, 246"),
                garis("Selesai", "Selesai", UNGU, "139, 92, 246"),
            ],
            "animationDuration": 1200,
            "animationEasing": "cubicOut",
        },
        height=340,
        alt=(f"Progres kumulatif per tanggal tenggat: {terakhir['Selesai']} dari "
             f"{terakhir['Total']} kegiatan selesai sampai {terakhir['Tanggal']}"),
    )


st.header("Rekap progres")
daftar = st.session_state.daftar_kegiatan
total, selesai, terlambat, persen, per_kategori = hitung_rekap(daftar)

kolom = st.columns(4)
kolom[0].metric("Total kegiatan", total, border=True)
kolom[1].metric("Selesai", selesai, border=True)
kolom[2].metric("Terlambat", terlambat, border=True)
kolom[3].metric("Persentase selesai", f"{persen}%", border=True)

if total == 0:
    st.info("Belum ada kegiatan. Tambahkan lewat menu Tambah Kegiatan.", icon=":material/inbox:")
else:
    with st.container(border=True):
        st.subheader("Grafik progres")
        st.caption("Garis biru: jumlah kegiatan yang tenggatnya sudah sampai tanggal itu. "
                   "Garis ungu: berapa di antaranya yang sudah selesai. "
                   "Grafik berubah langsung saat kegiatan ditambah atau ditandai selesai.")
        tampilkan_grafik(daftar)

    st.subheader("Progres per mata kuliah/organisasi")
    st.table(pd.DataFrame(ubah_rekap_ke_tabel(per_kategori)), hide_index=True,
             alt="Jumlah kegiatan total dan selesai per mata kuliah/organisasi")
