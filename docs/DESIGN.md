---
name: AntiDeadline – Pencatatan Tugas & Aktivitas Mahasiswa
description: Dashboard Streamlit monokrom minimal untuk mencatat tugas kuliah dan aktivitas organisasi, dengan label urgensi berwarna semantik.
colors:
  # Tier 1 – primitive
  primitive:
    white: "#FFFFFF"
    zinc-50: "#FAFAFA"
    zinc-100: "#F4F4F5"
    zinc-200: "#E4E4E7"
    zinc-300: "#D4D4D8"
    zinc-400: "#A1A1AA"
    zinc-500: "#71717A"
    zinc-700: "#3F3F46"
    zinc-900: "#18181B"
    red-50: "#FEF2F2"
    red-200: "#FECACA"
    red-600: "#DC2626"
    red-700: "#B91C1C"
    amber-50: "#FFFBEB"
    amber-200: "#FDE68A"
    amber-500: "#F59E0B"
    amber-700: "#B45309"
    blue-50: "#EFF6FF"
    blue-200: "#BFDBFE"
    blue-500: "#3B82F6"
    blue-700: "#1D4ED8"
    green-50: "#F0FDF4"
    green-200: "#BBF7D0"
    green-500: "#22C55E"
    green-700: "#15803D"
    violet-50: "#F5F3FF"
    violet-700: "#6D28D9"
  # Tier 2 – semantic
  background: "{colors.primitive.zinc-100}"
  surface: "{colors.primitive.white}"
  sidebar: "{colors.primitive.zinc-50}"
  input: "{colors.primitive.zinc-100}"
  primary: "{colors.primitive.zinc-900}"
  primary-hover: "{colors.primitive.zinc-700}"
  on-primary: "{colors.primitive.zinc-50}"
  on-primary-muted: "{colors.primitive.zinc-400}"
  text-primary: "{colors.primitive.zinc-900}"
  text-secondary: "{colors.primitive.zinc-500}"
  border: "{colors.primitive.zinc-200}"
  border-input: "{colors.primitive.zinc-300}"
  error: "{colors.primitive.red-700}"
  error-bg: "{colors.primitive.red-50}"
  error-border: "{colors.primitive.red-200}"
  warning: "{colors.primitive.amber-700}"
  warning-bg: "{colors.primitive.amber-50}"
  warning-border: "{colors.primitive.amber-200}"
  info: "{colors.primitive.blue-700}"
  info-bg: "{colors.primitive.blue-50}"
  info-border: "{colors.primitive.blue-200}"
  success: "{colors.primitive.green-700}"
  success-bg: "{colors.primitive.green-50}"
  success-border: "{colors.primitive.green-200}"
  aktivitas: "{colors.primitive.violet-700}"
  aktivitas-bg: "{colors.primitive.violet-50}"
typography:
  title:
    fontFamily: "Inter"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -0.02em
  h2:
    fontFamily: "Inter"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.01em
  h3:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  body-md:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  body-md-medium:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  label:
    fontFamily: "Inter"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 20px
  caption:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  metric:
    fontFamily: "Inter"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.02em
rounded:
  sm: 6px
  md: 8px
  lg: 12px
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 40px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 40px
    padding: "0 16px"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
  button-danger:
    backgroundColor: "{colors.error-bg}"
    textColor: "{colors.error}"
    borderColor: "{colors.error-border}"
    rounded: "{rounded.md}"
    height: 40px
  card:
    backgroundColor: "{colors.surface}"
    borderColor: "{colors.border}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  card-inverse:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "20px"
  input:
    backgroundColor: "{colors.input}"
    borderColor: "{colors.border-input}"
    textColor: "{colors.text-primary}"
    rounded: "{rounded.md}"
    height: 40px
    padding: "0 12px"
  badge-urgensi:
    rounded: "{rounded.full}"
    padding: "4px 10px 4px 8px"
    typography: "{typography.caption}"
  table-row:
    minHeight: 48px
    padding: "14px 16px"
    borderBottom: "1px {colors.border}"
---

## Overview

Dashboard belajar yang tenang dan fungsional. Mahasiswa TI01-Siang membukanya untuk satu pertanyaan: "apa yang harus kukerjakan sekarang?". Tampilan monokrom (zinc) menjaga fokus. Warna hanya dipakai untuk makna: urgensi tenggat dan pesan sistem.

Gaya diambil dari dua referensi (dashboard Salleist dan Zenus): kanvas abu terang, kartu putih ber-border tipis, satu kartu gelap sebagai aksen, tabel padat dengan badge pill. Semua elemen dipetakan ke komponen dasar Streamlit sesuai PRD §7.

## Audit referensi (ringkas)

| Aspek | Temuan | Keyakinan |
|---|---|---|
| Style | Minimal SaaS dashboard, monokrom + aksen hitam | Tinggi |
| Font | Sans geometris netral, kemungkinan Inter | Sedang |
| Kanvas | Abu terang ≈ `#F4F4F5`, kartu putih | Estimasi |
| Radius | Kartu ≈ 12px, tombol/input ≈ 8px, badge pill | Estimasi |
| Elevasi | Hampir datar; border 1px + bayangan sangat halus | Tinggi |
| Spacing | Grid 4/8px, dashboard padat | Estimasi |
| Status warna | Hijau/merah/biru dalam pill berlatar tint | Tinggi |

Normalisasi yang diterapkan: teks utama `#18181B` (bukan hitam murni), kanvas `#F4F4F5` (bukan putih murni), semua pasangan teks lulus WCAG AA (perkiraan: `#71717A` di putih ≈ 4.8:1; `#B91C1C` di `#FEF2F2` ≈ 5.9:1; `#B45309` di `#FFFBEB` ≈ 4.9:1; `#15803D` di `#F0FDF4` ≈ 4.8:1).

## Colors

- **Primary (`#18181B`)** hanya untuk aksi utama per layar (Simpan, Tandai Selesai), kartu metrik "Total", dan logo. Bukan untuk dekorasi.
- **Urgensi (F2):** Terlambat = error/merah, Mendesak = warning/amber, Segera = info/biru, Aman = success/hijau, Selesai = netral abu dengan label `–`.
- **Pesan Streamlit:** `st.warning` = amber, `st.error` = merah, `st.success` = hijau, `st.info` = biru. Selaras dengan warna bawaan Streamlit.
- **Jenis:** Tugas = netral, Aktivitas = violet. Violet tidak dipakai di tempat lain.
- Warna tidak pernah jadi satu-satunya penanda: badge selalu berisi teks label.

## Typography

Inter untuk semua teks. Skala rapat (rasio ≈ 1.15–1.3) cocok untuk dashboard padat. Title 28px hanya sekali per halaman. Heading kartu 16px semibold. Isi tabel 14px. Caption 12px untuk keterangan dan header kolom. Angka metrik 32px semibold.

## Spacing & Layout

- Desktop 1440px: sidebar 264px + area konten 1176px (padding 40px, lebar isi 1096px).
- Jarak antar-blok utama 24px. Padding kartu 16–24px. Gap field 16px.
- Kolom angka (Sisa Hari, Total, Selesai, Progres) rata kanan.
- Tinggi baris tabel ikut isi (min 48px) agar nama panjang membungkus, bukan terpotong.

## Shapes

Radius 12px untuk kartu dan alert besar, 8px untuk tombol, input, dan alert. Badge urgensi berbentuk pill; badge jenis 6px.

## Elevation & Depth

Hampir datar. Kartu: border 1px `#E4E4E7` + bayangan `0 1px 2px rgba(24,24,27,0.05)`. Dropdown: `0 8px 24px -4px rgba(24,24,27,0.12)`.

## Components

| Komponen Figma | Streamlit | Catatan |
|---|---|---|
| Sidebar | `st.sidebar` | Brand, Menu, catatan data sesi (`st.caption`) |
| Menu Select | `st.sidebar.selectbox("Menu", ...)` | Interaktif di prototype: buka → pilih halaman |
| Input | `st.text_input`, `st.date_input` (tenggat) | Varian Placeholder/Terisi, opsi ikon cari |
| Select | `st.selectbox` | Jenis, Prioritas, filter, pilih kegiatan |
| Status Select | `st.selectbox` (filter) | Interaktif: Semua dan Terlambat terhubung |
| Button | `st.button` / `st.form_submit_button` | Primary, Secondary, Danger |
| Alert | `st.warning` / `st.error` / `st.success` / `st.info` | Error memuat semua kesalahan sekaligus |
| Metric | `st.metric` | Default dan Inverse |
| Tabel/Baris | `st.dataframe` | Varian Belum/Selesai (nama dicoret) |

### Tema Streamlit (`.streamlit/config.toml`)

```toml
[theme]
primaryColor = "#18181B"
backgroundColor = "#F4F4F5"
secondaryBackgroundColor = "#FAFAFA"
textColor = "#18181B"
font = "sans serif"
```

Badge, kartu, dan ikon di prototype adalah gambaran tampilan. Dengan komponen dasar saja, Streamlit menampilkan urgensi sebagai teks di kolom tabel.

## Rules to Never Break

- Hanya komponen Streamlit dasar dari PRD §7. Tidak ada komponen custom atau library UI tambahan.
- Pengingat `st.warning` (jumlah Terlambat dan Mendesak) tampil di atas setiap halaman.
- Validasi menampilkan semua kesalahan dalam satu `st.error`. Tidak pernah traceback.
- Hasil cari/filter kosong memakai `st.info("Tidak ada kegiatan yang cocok")`, bukan tabel kosong.
- Warna urgensi hanya untuk urgensi. Jangan pakai merah/amber untuk dekorasi.
- Jangan pakai `#000000` atau `#FFFFFF` untuk teks utama atau kanvas.
