# Flowchart
## Pencatatan Tugas & Aktivitas Mahasiswa

Dokumen ini berisi alur utama aplikasi dan satu flowchart untuk setiap fitur (F1–F5). Nama fungsi dan method sama dengan rancangan di [ERD.md](ERD.md).

Simbol: oval `([ ])` = mulai/selesai, persegi `[ ]` = proses, belah ketupat `{ }` = keputusan, jajaran genjang `[/ /]` = input/output.

---

## 0. Alur Utama Aplikasi (`app.py`)

Streamlit menjalankan ulang alur ini dari atas setiap kali pengguna berinteraksi.

```mermaid
flowchart TD
    A(["Mulai: skrip app.py dijalankan"]) --> B{"'daftar_kegiatan' ada di<br/>st.session_state?"}
    B -- Tidak --> C["inisialisasi_data():<br/>muat DATA_AWAL_KELAS,<br/>buat objek dengan sumber='kelas',<br/>isi daftar_kegiatan, indeks, id_berikutnya"]
    B -- Ya --> D
    C --> C2["Komponen penyimpanan membaca localStorage.<br/>Ada simpanan valid? muat_simpanan()<br/>mengganti data kelas (sekali per sesi)"]
    C2 --> D["Hitung jumlah kegiatan<br/>Terlambat dan Mendesak"]
    D --> E{"Jumlah > 0?"}
    E -- Ya --> F[/"st.warning: jumlah dan nama kegiatan<br/>terlambat dan mendesak (maks. 5)"/]
    E -- Tidak --> G
    F --> G[/"Pilih halaman: klik menu sidebar (st.navigation)<br/>atau tombol hamburger ☰ (st.menu_button)"/]
    G --> H{"Halaman?"}
    H -- "Daftar Kegiatan" --> I["Halaman Daftar:<br/>F3 urutkan, F2 status,<br/>F4 cari, filter, tandai, hapus"]
    H -- "Tambah Kegiatan" --> J["Halaman Tambah:<br/>F1 tampilkan_form_tambah()"]
    H -- "Rekap Progres" --> K["Halaman Rekap:<br/>F5 hitung_rekap()"]
    I --> Z(["Tunggu interaksi pengguna<br/>lalu skrip dijalankan ulang"])
    J --> Z
    K --> Z
```

---

## F1. Tambah Tugas & Aktivitas

```mermaid
flowchart TD
    A(["Mulai"]) --> B0[/"Pilih jenis (di atas form)"/]
    B0 --> B[/"Input: nama; mata kuliah dari daftar (Tugas)<br/>atau organisasi/acara bebas (Aktivitas);<br/>tanggal dari kalender; prioritas"/]
    B --> C{"Tombol Simpan ditekan?"}
    C -- Tidak --> Z(["Selesai"])
    C -- Ya --> D["kesalahan = validasi_pencatat(nama_pencatat)<br/>+ validasi_input(nama, jenis, kategori, tanggal, prioritas)"]
    D --> E{"len(kesalahan) > 0?"}
    E -- Ya --> F[/"st.error: tampilkan semua<br/>pesan di list kesalahan"/]
    F --> Z
    E -- Tidak --> G["tenggat = ubah_tanggal(tanggal)"]
    G --> H["id_baru = st.session_state.id_berikutnya"]
    H --> I{"jenis == 'Tugas'?"}
    I -- Ya --> J["objek = Tugas(id_baru, nama, kategori,<br/>tenggat, prioritas, 'pribadi', nama_pencatat)"]
    I -- Tidak --> K["objek = Aktivitas(id_baru, nama, kategori,<br/>tenggat, prioritas, 'pribadi', nama_pencatat)"]
    J --> L["daftar_kegiatan.append(objek)<br/>indeks[id_baru] = objek<br/>id_berikutnya += 1"]
    K --> L
    L --> M[/"st.success: kegiatan tersimpan<br/>lalu form dikosongkan"/]
    M --> Z
```

### F1a. `validasi_input(nama, jenis, kategori, tanggal, prioritas)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B["kesalahan = []"]
    B --> C{"nama.strip() kosong?"}
    C -- Ya --> C1["tambah 'Nama kegiatan wajib diisi'"] --> J
    C -- Tidak --> J{"jenis bukan Tugas/Aktivitas?"}
    J -- Ya --> J1["tambah 'Jenis harus Tugas atau Aktivitas'"] --> D
    J -- Tidak --> D{"kategori.strip() kosong?"}
    D -- Ya --> D1["tambah 'Mata kuliah/organisasi wajib diisi'"] --> E
    D -- Tidak --> D2{"jenis == 'Tugas' dan kategori<br/>tidak ada di DAFTAR_MATA_KULIAH?"}
    D2 -- Ya --> D3["tambah 'Mata kuliah harus dipilih<br/>dari daftar mata kuliah'"] --> E
    D2 -- Tidak --> E["coba ubah_tanggal(tanggal)"]
    E --> F{"ValueError terjadi?"}
    F -- Ya --> F1["tambah 'Format tanggal harus DD-MM-YYYY<br/>dan tanggalnya harus ada'"] --> G
    F -- Tidak --> G{"prioritas bukan int<br/>atau di luar 1 sampai 3?"}
    G -- Ya --> G1["tambah 'Prioritas harus 1, 2, atau 3'"] --> H
    G -- Tidak --> H(["Kembalikan kesalahan"])
```

### F1b. `ubah_tanggal(teks)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B["bagian = teks.strip().split('-')"]
    B --> C{"len(bagian) == 3 dan<br/>semua bagian berisi angka?"}
    C -- Tidak --> X(["raise ValueError"])
    C -- Ya --> D["hari = int(bagian[0])<br/>bulan = int(bagian[1])<br/>tahun = int(bagian[2])"]
    D --> E["date(tahun, bulan, hari)"]
    E --> F{"Tanggal ada di kalender?<br/>(contoh 31-02 ditolak)"}
    F -- Tidak --> X
    F -- Ya --> G(["Kembalikan objek date"])
```

---

## F2. Status Tenggat Otomatis

### F2a. `sisa_hari(hari_ini)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B{"hari_ini is None?"}
    B -- Ya --> C["hari_ini = date.today()"] --> D
    B -- Tidak --> D["sisa = (self.tenggat - hari_ini).days"]
    D --> E(["Kembalikan sisa"])
```

### F2b. `label_urgensi(hari_ini)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B{"self.selesai?"}
    B -- Ya --> L0(["Kembalikan '-'"])
    B -- Tidak --> C["sisa = self.sisa_hari(hari_ini)"]
    C --> D{"sisa < 0?"}
    D -- Ya --> L1(["Kembalikan 'Terlambat'"])
    D -- Tidak --> E{"sisa <= 2?"}
    E -- Ya --> L2(["Kembalikan 'Mendesak'"])
    E -- Tidak --> F{"sisa <= 7?"}
    F -- Ya --> L3(["Kembalikan 'Segera'"])
    F -- Tidak --> L4(["Kembalikan 'Aman'"])
```

---

## F3. Urutkan Berdasarkan Tenggat (Merge Sort Rekursif)

### F3a. `urutkan_tenggat(daftar)`

```mermaid
flowchart TD
    A(["Mulai: urutkan_tenggat(daftar)"]) --> B{"len(daftar) <= 1?"}
    B -- Ya --> C(["Kembalikan salinan daftar<br/>(kasus dasar)"])
    B -- Tidak --> D["tengah = len(daftar) // 2"]
    D --> E["kiri = urutkan_tenggat(daftar[:tengah])<br/>(panggilan rekursif)"]
    E --> F["kanan = urutkan_tenggat(daftar[tengah:])<br/>(panggilan rekursif)"]
    F --> G["hasil = gabung(kiri, kanan)"]
    G --> H(["Kembalikan hasil"])
```

### F3b. `gabung(kiri, kanan)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B["hasil = [], i = 0, j = 0"]
    B --> C{"i < len(kiri) dan<br/>j < len(kanan)?"}
    C -- Ya --> D["a = kiri[i], b = kanan[j]"]
    D --> E{"a.tenggat < b.tenggat, atau<br/>tenggat sama dan<br/>a.prioritas <= b.prioritas?"}
    E -- Ya --> F["hasil.append(a), i += 1"] --> C
    E -- Tidak --> G["hasil.append(b), j += 1"] --> C
    C -- Tidak --> H["hasil.extend(kiri[i:])<br/>hasil.extend(kanan[j:])"]
    H --> I(["Kembalikan hasil"])
```

Contoh jalannya rekursi untuk 4 kegiatan dengan tenggat tanggal 10, 3, 7, 1:

```
urutkan([10, 3, 7, 1])
├── urutkan([10, 3])
│   ├── urutkan([10]) -> [10]        (kasus dasar)
│   ├── urutkan([3])  -> [3]         (kasus dasar)
│   └── gabung -> [3, 10]
├── urutkan([7, 1])
│   ├── urutkan([7]) -> [7]
│   ├── urutkan([1]) -> [1]
│   └── gabung -> [1, 7]
└── gabung([3, 10], [1, 7]) -> [1, 3, 7, 10]
```

---

## F4. Cari, Filter, Tandai Selesai, dan Hapus

### F4a. `filter_kegiatan(daftar, kata_kunci, jenis, status, kategori)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B["hasil = []<br/>kunci = kata_kunci.strip().lower()"]
    B --> C{"Masih ada kegiatan k<br/>di daftar?"}
    C -- Tidak --> R(["Kembalikan hasil"])
    C -- Ya --> D{"kunci tidak kosong dan<br/>kunci tidak ada di k.nama.lower()<br/>maupun k.ambil_kategori().lower()?"}
    D -- Ya --> C
    D -- Tidak --> E{"jenis != 'Semua' dan<br/>k.jenis != jenis?"}
    E -- Ya --> C
    E -- Tidak --> F{"kategori != 'Semua' dan<br/>k.ambil_kategori() != kategori?"}
    F -- Ya --> C
    F -- Tidak --> G{"Cocok dengan status?<br/>Semua: selalu cocok<br/>Selesai: k.selesai<br/>Belum Selesai: not k.selesai<br/>Lainnya: k.label_urgensi() == status"}
    G -- Tidak --> C
    G -- Ya --> H["hasil.append(k)"] --> C
```

### F4b. Tandai Selesai dan Hapus (di halaman Daftar)

```mermaid
flowchart TD
    A(["Mulai"]) --> B[/"Pilih kegiatan (selectbox 'id - nama')<br/>lalu tekan Tandai Selesai atau Hapus"/]
    B --> C["id_pilih = int(pilihan.split(' - ')[0])"]
    C --> D{"id_pilih ada di indeks?"}
    D -- Tidak --> E[/"st.error: kegiatan tidak ditemukan"/] --> Z(["Selesai"])
    D -- Ya --> F{"Tombol yang ditekan?"}
    F -- "Tandai Selesai" --> G["berubah = indeks[id_pilih].tandai_selesai()"]
    G --> H{"berubah?"}
    H -- Ya --> I[/"st.success: ditandai selesai"/] --> Z
    H -- Tidak --> J[/"st.info: kegiatan sudah selesai"/] --> Z
    F -- "Hapus" --> K1[/"st.warning: Hapus kegiatan ini?<br/>tombol Ya, hapus dan Batal"/]
    K1 --> K2{"Tombol yang ditekan?"}
    K2 -- "Batal" --> Z
    K2 -- "Ya, hapus" --> K["hapus_kegiatan(daftar_kegiatan, indeks, id_pilih):<br/>hapus dari list dan dict"]
    K --> L[/"st.success: kegiatan dihapus"/] --> Z
```

### F4c. `ambil_kategori_unik(daftar)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B["unik = set()"]
    B --> C{"Masih ada kegiatan k?"}
    C -- Ya --> D["unik.add(k.ambil_kategori())"] --> C
    C -- Tidak --> E["pilihan = ['Semua'] + daftar terurut dari unik"]
    E --> F(["Kembalikan pilihan"])
```

---

## F5. Rekap Progres per Mata Kuliah/Organisasi

### `hitung_rekap(daftar)`

```mermaid
flowchart TD
    A(["Mulai"]) --> B["total = 0, selesai = 0, terlambat = 0<br/>per_kategori = {}"]
    B --> C{"Masih ada kegiatan k?"}
    C -- Ya --> D["total += 1<br/>nama_kat = k.ambil_kategori()"]
    D --> E{"nama_kat belum ada<br/>di per_kategori?"}
    E -- Ya --> F["per_kategori[nama_kat] =<br/>{'total': 0, 'selesai': 0}"] --> G
    E -- Tidak --> G["per_kategori[nama_kat]['total'] += 1"]
    G --> H{"k.selesai?"}
    H -- Ya --> I["selesai += 1<br/>per_kategori[nama_kat]['selesai'] += 1"] --> C
    H -- Tidak --> J{"k.label_urgensi() == 'Terlambat'?"}
    J -- Ya --> K["terlambat += 1"] --> C
    J -- Tidak --> C
    C -- Tidak --> L{"total > 0?"}
    L -- Ya --> M["persen = round(selesai / total * 100, 1)"] --> O
    L -- Tidak --> N["persen = 0.0"] --> O
    O(["Kembalikan tuple<br/>(total, selesai, terlambat, persen, per_kategori)"])
```

### Tampilan halaman Rekap (`app_pages/rekap.py`)

```mermaid
flowchart TD
    A(["Mulai"]) --> B["total, selesai, terlambat, persen, per_kategori =<br/>hitung_rekap(daftar_kegiatan)"]
    B --> C[/"4 x st.metric: Total, Selesai,<br/>Terlambat, Persentase"/]
    C --> D{"total > 0?"}
    D -- Tidak --> E[/"st.info: belum ada kegiatan"/] --> Z(["Selesai"])
    D -- Ya --> F["Ubah per_kategori ke list of dict<br/>(perulangan)"]
    F --> P["hitung_progres_kumulatif(daftar):<br/>urutkan_tenggat, lalu perulangan<br/>menjumlah total dan selesai per tanggal"]
    P --> Q[/"st.echarts_chart: garis biru (total)<br/>dan ungu (selesai)"/]
    Q --> G[/"st.table: progres per<br/>mata kuliah/organisasi"/] --> Z
```
