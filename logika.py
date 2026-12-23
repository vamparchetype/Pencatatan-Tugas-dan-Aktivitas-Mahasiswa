from datetime import date

JENIS_KEGIATAN = ("Tugas", "Aktivitas")                       # tuple, tidak berubah
LABEL_PRIORITAS = {1: "Tinggi", 2: "Sedang", 3: "Rendah"}     # dict
BATAS_MENDESAK = 2                                            # hari
BATAS_SEGERA = 7                                              # hari
PILIHAN_STATUS = ("Semua", "Belum Selesai", "Selesai",
                  "Terlambat", "Mendesak", "Segera", "Aman")

# Jadwal kuliah TI01-Siang: mata kuliah -> hari kuliah (dict, urut Senin-Kamis).
# Tugas hanya boleh memakai mata kuliah di sini; Aktivitas (rapat, mentoring) bebas.
HARI_KULIAH = {
    "Bahasa Indonesia": "Senin",
    "Organisasi dan Arsitektur Komputer": "Senin",
    "Literasi Digital dan Pembentukan Karakter": "Selasa",
    "Matematika Komputer": "Rabu",
    "Dasar-Dasar Pemrograman": "Rabu",
    "Sistem Operasi": "Kamis",
    "Desain UI/UX": "Kamis",
}
DAFTAR_MATA_KULIAH = tuple(HARI_KULIAH)                       # tuple nama mata kuliah
BATAS_DAFTAR_PENGINGAT = 5                                    # nama yang ditulis di pengingat
VERSI_SIMPANAN = 1                                            # format data di browser

PESAN_NAMA_KOSONG = "Nama kegiatan wajib diisi"
PESAN_KATEGORI_KOSONG = "Mata kuliah/organisasi wajib diisi"
PESAN_MATKUL_TIDAK_ADA = "Mata kuliah harus dipilih dari daftar mata kuliah"
PESAN_JENIS_SALAH = "Jenis harus Tugas atau Aktivitas"
PESAN_TANGGAL_SALAH = ("Format tanggal harus DD-MM-YYYY dan tanggalnya harus ada "
                       "di kalender, misalnya 07-12-2026")
PESAN_PRIORITAS_SALAH = "Prioritas harus 1, 2, atau 3"
PESAN_PENCATAT_KOSONG = "Nama kamu wajib diisi di sidebar (dicatat sebagai pencatat)"


# ---------------------------------------------------------------------------
# Class
# ---------------------------------------------------------------------------

# Konsep: Class (OOP), sebagai class induk (superclass)
# Fungsi: Cetakan data dan perilaku yang dimiliki semua kegiatan; diwariskan ke Tugas dan Aktivitas.
class Kegiatan:
    """Satu kegiatan mahasiswa: tugas kuliah atau aktivitas organisasi."""

    # Konsep: Constructor dan atribut objek (self)
    # Fungsi: Mengisi data awal objek saat kegiatan dibuat; selesai selalu dimulai dari False.
    def __init__(self, id_kegiatan, nama, jenis, tenggat, prioritas, sumber, pencatat):
        """Membuat kegiatan baru yang belum selesai.

        Parameter:
            id_kegiatan (int): id unik kegiatan.
            nama (str): nama kegiatan.
            jenis (str): "Tugas" atau "Aktivitas".
            tenggat (date): tanggal tenggat.
            prioritas (int): 1 = Tinggi, 2 = Sedang, 3 = Rendah.
            sumber (str): "kelas" (dari data_awal.py) atau "pribadi".
            pencatat (str): nama mahasiswa yang mencatat kegiatan ini.
        """
        self.id = id_kegiatan
        self.nama = nama
        self.jenis = jenis
        self.tenggat = tenggat
        self.prioritas = prioritas
        self.selesai = False
        self.sumber = sumber
        self.pencatat = pencatat

    # Konsep: Method, parameter default, operasi tanggal
    # Fungsi: Menghitung berapa hari lagi menuju tenggat; hasil negatif berarti sudah lewat.
    def sisa_hari(self, hari_ini=None):
        """Mengembalikan selisih hari dari hari_ini ke tenggat (negatif = lewat).

        Parameter hari_ini dipakai saat pengujian; bila kosong memakai tanggal hari ini.
        """
        if hari_ini is None:
            hari_ini = date.today()
        return (self.tenggat - hari_ini).days

    # Konsep: Method, percabangan if-elif-else
    # Fungsi: Menentukan label urgensi dari status selesai dan sisa hari.
    def label_urgensi(self, hari_ini=None):
        """Mengembalikan label Terlambat, Mendesak, Segera, Aman, atau "-" bila selesai."""
        if self.selesai:
            return "-"
        sisa = self.sisa_hari(hari_ini)
        if sisa < 0:
            return "Terlambat"
        elif sisa <= BATAS_MENDESAK:
            return "Mendesak"
        elif sisa <= BATAS_SEGERA:
            return "Segera"
        else:
            return "Aman"

    # Konsep: Method yang mengubah atribut objek, nilai balik boolean
    # Fungsi: Mengubah status menjadi selesai dan memberi tahu apakah statusnya memang berubah.
    def tandai_selesai(self):
        """Menandai kegiatan selesai. Mengembalikan True bila status berubah."""
        if self.selesai:
            return False
        self.selesai = True
        return True

    # Konsep: Method induk untuk polimorfisme
    # Fungsi: Memberi nilai bawaan "-"; Tugas dan Aktivitas menimpanya dengan kategori masing-masing.
    def ambil_kategori(self):
        """Mengembalikan mata kuliah/organisasi. Ditimpa (override) oleh class turunan."""
        return "-"

    # Konsep: Method induk untuk polimorfisme
    # Fungsi: Memberi nilai bawaan "-"; ditimpa oleh Tugas, dipakai apa adanya oleh Aktivitas.
    def hari_kuliah(self):
        """Mengembalikan hari kuliah. Hanya Tugas yang punya hari kuliah."""
        return "-"

    # Konsep: Method, dictionary, polimorfisme
    # Fungsi: Menyusun satu baris tabel; ambil_kategori() yang jalan mengikuti class objeknya.
    def ke_dict(self, hari_ini=None):
        """Mengubah kegiatan menjadi satu baris tabel (dict) untuk pandas."""
        if self.selesai:
            status = "Selesai"
        else:
            status = "Belum Selesai"
        return {
            "ID": self.id,
            "Nama": self.nama,
            "Jenis": self.jenis,
            "Mata Kuliah/Organisasi": self.ambil_kategori(),
            "Hari Kuliah": self.hari_kuliah(),
            "Tenggat": self.tenggat.strftime("%d-%m-%Y"),
            "Sisa Hari": self.sisa_hari(hari_ini),
            "Prioritas": LABEL_PRIORITAS[self.prioritas],
            "Urgensi": self.label_urgensi(hari_ini),
            "Status": status,
            "Dicatat Oleh": self.pencatat,
            "Sumber": self.sumber,
        }


# Konsep: Inheritance (pewarisan), class turunan dari Kegiatan
# Fungsi: Mewakili tugas kuliah: mewarisi semua isi Kegiatan dan menambah atribut mata_kuliah.
class Tugas(Kegiatan):
    """Tugas kuliah yang terikat pada satu mata kuliah."""

    # Konsep: Constructor turunan, super()
    # Fungsi: Memanggil constructor Kegiatan dengan jenis "Tugas", lalu menyimpan mata kuliah.
    def __init__(self, id_kegiatan, nama, mata_kuliah, tenggat, prioritas, sumber, pencatat):
        """Membuat tugas; jenis otomatis "Tugas"."""
        super().__init__(id_kegiatan, nama, "Tugas", tenggat, prioritas, sumber, pencatat)
        self.mata_kuliah = mata_kuliah

    # Konsep: Override method (polimorfisme)
    # Fungsi: Menimpa method induk agar kategori tugas berisi mata kuliah.
    def ambil_kategori(self):
        """Mengembalikan nama mata kuliah."""
        return self.mata_kuliah

    # Konsep: Override method, pencarian di dictionary
    # Fungsi: Menimpa method induk agar hari kuliah diambil dari jadwal HARI_KULIAH.
    def hari_kuliah(self):
        """Mengembalikan hari kuliah mata kuliah ini dari HARI_KULIAH."""
        return HARI_KULIAH.get(self.mata_kuliah, "-")


# Konsep: Inheritance (pewarisan), class turunan dari Kegiatan
# Fungsi: Mewakili rapat, mentoring, dan sejenisnya: mewarisi Kegiatan dan menambah atribut organisasi.
class Aktivitas(Kegiatan):
    """Aktivitas non-akademik yang diadakan satu organisasi."""

    # Konsep: Constructor turunan, super()
    # Fungsi: Memanggil constructor Kegiatan dengan jenis "Aktivitas", lalu menyimpan organisasi.
    def __init__(self, id_kegiatan, nama, organisasi, tenggat, prioritas, sumber, pencatat):
        """Membuat aktivitas; jenis otomatis "Aktivitas"."""
        super().__init__(id_kegiatan, nama, "Aktivitas", tenggat, prioritas, sumber, pencatat)
        self.organisasi = organisasi

    # Konsep: Override method (polimorfisme)
    # Fungsi: Menimpa method induk agar kategori aktivitas berisi organisasi.
    def ambil_kategori(self):
        """Mengembalikan nama organisasi."""
        return self.organisasi


# ---------------------------------------------------------------------------
# F1 - Tambah kegiatan - Rava Melvino Nevada
# ---------------------------------------------------------------------------

# Konsep: Operasi string, perulangan for, konversi tipe (casting), raise exception
# Fungsi: Mengubah teks tanggal dari pengguna menjadi objek date dan menolak tanggal yang salah.
def ubah_tanggal(teks):
    """Mengubah teks "DD-MM-YYYY" menjadi objek date.

    Melempar ValueError bila format salah, mengandung huruf,
    atau tanggal tidak ada di kalender (misalnya 31-02-2026).
    """
    bagian = teks.strip().split("-")
    if len(bagian) != 3:
        raise ValueError("Tanggal harus terdiri dari 3 bagian")
    if len(bagian[0]) != 2 or len(bagian[1]) != 2 or len(bagian[2]) != 4:
        raise ValueError("Format tanggal harus DD-MM-YYYY")
    for potongan in bagian:
        if not potongan.isdigit():
            raise ValueError("Tanggal hanya boleh berisi angka")
    hari = int(bagian[0])
    bulan = int(bagian[1])
    tahun = int(bagian[2])
    return date(tahun, bulan, hari)  # date() melempar ValueError bila tanggal tidak ada


# Konsep: Percabangan, list, penanganan error try-except
# Fungsi: Memeriksa semua isian form dan mengumpulkan seluruh pesan kesalahan sekaligus.
def validasi_input(nama, jenis, kategori, tanggal, prioritas):
    """Memeriksa isian form tambah kegiatan.

    Tugas wajib memakai mata kuliah dari DAFTAR_MATA_KULIAH;
    Aktivitas boleh diisi nama organisasi/acara apa saja.
    Mengembalikan list pesan kesalahan; list kosong berarti semua isian valid.
    """
    kesalahan = []
    if nama.strip() == "":
        kesalahan.append(PESAN_NAMA_KOSONG)
    if jenis not in JENIS_KEGIATAN:
        kesalahan.append(PESAN_JENIS_SALAH)
    if kategori.strip() == "":
        kesalahan.append(PESAN_KATEGORI_KOSONG)
    elif jenis == "Tugas" and kategori.strip() not in DAFTAR_MATA_KULIAH:
        kesalahan.append(PESAN_MATKUL_TIDAK_ADA)
    try:
        ubah_tanggal(tanggal)
    except ValueError:
        kesalahan.append(PESAN_TANGGAL_SALAH)
    if type(prioritas) is not int or prioritas < 1 or prioritas > 3:
        kesalahan.append(PESAN_PRIORITAS_SALAH)
    return kesalahan


# Konsep: Percabangan, nilai balik list
# Fungsi: Memastikan nama pencatat di sidebar tidak kosong.
def validasi_pencatat(nama_pencatat):
    """Memeriksa nama pencatat dari sidebar. Mengembalikan list pesan kesalahan."""
    if nama_pencatat.strip() == "":
        return [PESAN_PENCATAT_KOSONG]
    return []


# Konsep: Pembuatan objek (instansiasi), percabangan
# Fungsi: Memilih class Tugas atau Aktivitas sesuai jenis, lalu membuat objeknya.
def buat_kegiatan(id_kegiatan, nama, jenis, kategori, tenggat, prioritas, sumber, pencatat):
    """Membuat objek Tugas atau Aktivitas sesuai jenis. Spasi di tepi isian dibuang."""
    nama = nama.strip()
    kategori = kategori.strip()
    pencatat = pencatat.strip()
    if jenis == "Tugas":
        return Tugas(id_kegiatan, nama, kategori, tenggat, prioritas, sumber, pencatat)
    return Aktivitas(id_kegiatan, nama, kategori, tenggat, prioritas, sumber, pencatat)


# Konsep: List dan dictionary (diubah langsung lewat parameter)
# Fungsi: Mencatat kegiatan di list untuk ditampilkan dan di dict untuk dicari cepat lewat id.
def simpan_kegiatan(daftar, indeks, kegiatan):
    """Menambahkan kegiatan ke list daftar dan ke dict indeks {id: objek}."""
    daftar.append(kegiatan)
    indeks[kegiatan.id] = kegiatan


# Konsep: Format string (f-string)
# Fungsi: Membuat teks penanda untuk mengenali satu tugas kelas.
def kunci_data_kelas(data):
    """Kunci unik satu tugas kelas di data_awal: "nama|kategori|tenggat"."""
    return f"{data['nama']}|{data['kategori']}|{data['tenggat']}"


# Konsep: Perulangan for, list of dictionary
# Fungsi: Mengubah objek kegiatan menjadi data sederhana yang bisa disimpan di browser.
def ubah_ke_simpanan(daftar, id_berikutnya, pencatat, data_awal):
    """Mengubah seluruh kegiatan menjadi dict yang disimpan di browser (localStorage).

    "kelas_dikenal" mencatat tugas kelas yang sudah pernah dimuat, supaya tugas
    kelas baru di data_awal tetap muncul dan tugas kelas yang dihapus tidak kembali.
    """
    kegiatan = []
    for item in daftar:
        kegiatan.append({
            "id": item.id,
            "nama": item.nama,
            "jenis": item.jenis,
            "kategori": item.ambil_kategori(),
            "tenggat": item.tenggat.strftime("%d-%m-%Y"),
            "prioritas": item.prioritas,
            "sumber": item.sumber,
            "pencatat": item.pencatat,
            "selesai": item.selesai,
        })
    kelas_dikenal = []
    for data in data_awal:
        kelas_dikenal.append(kunci_data_kelas(data))
    return {
        "versi": VERSI_SIMPANAN,
        "id_berikutnya": id_berikutnya,
        "pencatat": pencatat,
        "kegiatan": kegiatan,
        "kelas_dikenal": kelas_dikenal,
    }


# Konsep: Try-except, perulangan, set, nilai balik tuple
# Fungsi: Mengubah data dari browser kembali menjadi objek dan menolak data yang rusak.
def muat_simpanan(simpanan, data_awal):
    """Membangun ulang kegiatan dari dict simpanan browser.

    Tugas kelas di data_awal yang belum ada di "kelas_dikenal" ditambahkan.
    Mengembalikan tuple (daftar, indeks, id_berikutnya, pencatat), atau None bila
    simpanan rusak atau versinya berbeda (aplikasi lalu memakai data kelas).
    """
    if type(simpanan) is not dict or simpanan.get("versi") != VERSI_SIMPANAN:
        return None
    daftar = []
    indeks = {}
    try:
        id_berikutnya = int(simpanan["id_berikutnya"])
        for data in simpanan["kegiatan"]:
            id_kegiatan = int(data["id"])
            prioritas = int(data["prioritas"])
            if (data["jenis"] not in JENIS_KEGIATAN or prioritas not in LABEL_PRIORITAS
                    or id_kegiatan in indeks):
                return None
            kegiatan = buat_kegiatan(id_kegiatan, data["nama"], data["jenis"], data["kategori"],
                                     ubah_tanggal(data["tenggat"]), prioritas, data["sumber"],
                                     data["pencatat"])
            if data["selesai"] is True:
                kegiatan.tandai_selesai()
            simpan_kegiatan(daftar, indeks, kegiatan)
            if id_kegiatan >= id_berikutnya:
                id_berikutnya = id_kegiatan + 1
        kelas_dikenal = set(simpanan["kelas_dikenal"])
    except (KeyError, TypeError, ValueError, AttributeError):
        return None

    for data in data_awal:
        if kunci_data_kelas(data) not in kelas_dikenal:      # tugas kelas baru
            kegiatan = buat_kegiatan(id_berikutnya, data["nama"], data["jenis"], data["kategori"],
                                     ubah_tanggal(data["tenggat"]), data["prioritas"], "kelas",
                                     data["pencatat"])
            simpan_kegiatan(daftar, indeks, kegiatan)
            id_berikutnya += 1

    pencatat = simpanan.get("pencatat", "")
    if type(pencatat) is not str:
        pencatat = ""
    return daftar, indeks, id_berikutnya, pencatat


# Konsep: Perulangan for, list of dictionary, nilai balik tuple
# Fungsi: Mengubah daftar tugas kelas di data_awal.py menjadi objek kegiatan ber-id.
def muat_data_awal(data_awal):
    """Mengubah list of dict data kelas menjadi objek kegiatan.

    Mengembalikan tuple (daftar, indeks, id_berikutnya).
    """
    daftar = []
    indeks = {}
    id_berikutnya = 1
    for data in data_awal:
        kegiatan = buat_kegiatan(
            id_berikutnya,
            data["nama"],
            data["jenis"],
            data["kategori"],
            ubah_tanggal(data["tenggat"]),
            data["prioritas"],
            "kelas",
            data["pencatat"],
        )
        simpan_kegiatan(daftar, indeks, kegiatan)
        id_berikutnya += 1
    return daftar, indeks, id_berikutnya


# ---------------------------------------------------------------------------
# F2 - Status tenggat
# ---------------------------------------------------------------------------

# Konsep: Perulangan for, percabangan, variabel penghitung (counter)
# Fungsi: Menghitung jumlah kegiatan yang terlambat dan mendesak untuk judul pengingat.
def hitung_peringatan(daftar, hari_ini=None):
    """Menghitung jumlah kegiatan Terlambat dan Mendesak.

    Mengembalikan tuple (jumlah_terlambat, jumlah_mendesak).
    """
    terlambat = 0
    mendesak = 0
    for kegiatan in daftar:
        label = kegiatan.label_urgensi(hari_ini)
        if label == "Terlambat":
            terlambat += 1
        elif label == "Mendesak":
            mendesak += 1
    return terlambat, mendesak


# Konsep: Perulangan for, penyaringan list
# Fungsi: Mengambil kegiatan terlambat dan mendesak yang akan disebut di pengingat.
def ambil_pengingat(daftar, hari_ini=None):
    """Mengembalikan list kegiatan Terlambat dan Mendesak, urut dari tenggat terdekat."""
    hasil = []
    for kegiatan in urutkan_tenggat(daftar):
        if kegiatan.label_urgensi(hari_ini) in ("Terlambat", "Mendesak"):
            hasil.append(kegiatan)
    return hasil


# Konsep: Percabangan if-elif-else, f-string
# Fungsi: Mengubah angka sisa hari menjadi kalimat yang mudah dibaca.
def teks_sisa_hari(sisa):
    """Mengubah sisa hari menjadi kalimat pendek, misalnya "besok" atau "terlambat 2 hari"."""
    if sisa < 0:
        return f"terlambat {-sisa} hari"
    elif sisa == 0:
        return "hari ini"
    elif sisa == 1:
        return "besok"
    else:
        return f"{sisa} hari lagi"


# --------------------------------------------------------------------------
# F3 - Urutkan berdasarkan tenggat (merge sort rekursif) Wahyu Surya Pratama
# ---------------------------------------------------------------------------

# Konsep: REKURSIF, algoritma merge sort (divide and conquer)
# Fungsi: Membagi list menjadi dua dan memanggil dirinya sendiri sampai sisa 0-1 data (kasus dasar), lalu menggabungkannya terurut.
def urutkan_tenggat(daftar):
    """Mengurutkan kegiatan dari tenggat terdekat dengan merge sort rekursif.

    Tenggat sama diurutkan dari prioritas tertinggi (angka terkecil).
    Mengembalikan list baru; list asli tidak diubah.
    """
    if len(daftar) <= 1:
        return daftar[:]                       # kasus dasar
    tengah = len(daftar) // 2
    kiri = urutkan_tenggat(daftar[:tengah])    # panggilan rekursif
    kanan = urutkan_tenggat(daftar[tengah:])   # panggilan rekursif
    return gabung(kiri, kanan)


# Konsep: Perulangan while dengan dua indeks (iteratif, bukan rekursif)
# Fungsi: Langkah gabung pada merge sort: mengambil data terkecil dari dua list yang sudah terurut.
def gabung(kiri, kanan):
    """Menggabungkan dua list kegiatan yang sudah terurut menjadi satu list terurut."""
    hasil = []
    i = 0
    j = 0
    while i < len(kiri) and j < len(kanan):
        a = kiri[i]
        b = kanan[j]
        if a.tenggat < b.tenggat or (a.tenggat == b.tenggat and a.prioritas <= b.prioritas):
            hasil.append(a)
            i += 1
        else:
            hasil.append(b)
            j += 1
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


# ---------------------------------------------------------------------------
# F4 - Cari, filter, tandai selesai, hapus - Faatih Syafiq Al Ma'ruf
# ---------------------------------------------------------------------------

# Konsep: Percabangan, nilai balik boolean
# Fungsi: Memeriksa apakah satu kegiatan sesuai dengan pilihan filter status.
def cocok_status(kegiatan, status, hari_ini=None):
    """Mengembalikan True bila kegiatan cocok dengan pilihan filter status."""
    if status == "Semua":
        return True
    if status == "Selesai":
        return kegiatan.selesai
    if status == "Belum Selesai":
        return not kegiatan.selesai
    return kegiatan.label_urgensi(hari_ini) == status


# Konsep: Pencarian linear: perulangan for, operator logika, continue
# Fungsi: Mengambil kegiatan yang lolos semua filter: kata kunci, jenis, kategori, dan status.
def filter_kegiatan(daftar, kata_kunci, jenis, status, kategori="Semua", hari_ini=None):
    """Menyaring kegiatan berdasarkan kata kunci, jenis, status, dan kategori.

    Kata kunci tidak peka huruf besar/kecil dan dicocokkan ke nama
    serta mata kuliah/organisasi. Mengembalikan list hasil.
    """
    hasil = []
    kunci = kata_kunci.strip().lower()
    for kegiatan in daftar:
        if kunci != "" and kunci not in kegiatan.nama.lower() \
                and kunci not in kegiatan.ambil_kategori().lower():
            continue
        if jenis != "Semua" and kegiatan.jenis != jenis:
            continue
        if kategori != "Semua" and kegiatan.ambil_kategori() != kategori:
            continue
        if not cocok_status(kegiatan, status, hari_ini):
            continue
        hasil.append(kegiatan)
    return hasil


# Konsep: Set (himpunan tanpa data ganda), perulangan for
# Fungsi: Menyusun pilihan filter kategori tanpa nama yang berulang.
def ambil_kategori_unik(daftar):
    """Mengembalikan pilihan filter: "Semua" + mata kuliah/organisasi tanpa nama ganda."""
    unik = set()
    for kegiatan in daftar:
        unik.add(kegiatan.ambil_kategori())
    return ["Semua"] + sorted(unik, key=str.lower)


# Konsep: Operasi string, konversi tipe (casting)
# Fungsi: Mengambil angka id dari teks pilihan di selectbox.
def ambil_id(pilihan):
    """Mengambil id dari teks pilihan "id - nama". Mengembalikan None bila tidak valid."""
    bagian = pilihan.split(" - ")[0].strip()
    if not bagian.isdigit():
        return None
    return int(bagian)


# Konsep: Penghapusan data pada list dan dictionary
# Fungsi: Menghapus kegiatan dari kedua struktur data supaya isinya tetap sama.
def hapus_kegiatan(daftar, indeks, id_kegiatan):
    """Menghapus kegiatan dari list dan dict. Mengembalikan True bila berhasil."""
    if id_kegiatan not in indeks:
        return False
    kegiatan = indeks[id_kegiatan]
    daftar.remove(kegiatan)
    del indeks[id_kegiatan]
    return True


# ---------------------------------------------------------------------------
# F5 - Rekap progres - Syeikhal Islami
# ---------------------------------------------------------------------------

# Konsep: Perulangan for, dictionary bersarang (nested), nilai balik tuple
# Fungsi: Menghitung total, selesai, terlambat, persentase, dan jumlah per kategori.
def hitung_rekap(daftar, hari_ini=None):
    """Menghitung rekap progres.

    Mengembalikan tuple (total, selesai, terlambat, persen, per_kategori);
    per_kategori berbentuk {nama: {"total": int, "selesai": int}}.
    """
    total = 0
    selesai = 0
    terlambat = 0
    per_kategori = {}
    for kegiatan in daftar:
        total += 1
        nama_kategori = kegiatan.ambil_kategori()
        if nama_kategori not in per_kategori:
            per_kategori[nama_kategori] = {"total": 0, "selesai": 0}
        per_kategori[nama_kategori]["total"] += 1
        if kegiatan.selesai:
            selesai += 1
            per_kategori[nama_kategori]["selesai"] += 1
        elif kegiatan.label_urgensi(hari_ini) == "Terlambat":
            terlambat += 1
    if total > 0:
        persen = round(selesai / total * 100, 1)
    else:
        persen = 0.0
    return total, selesai, terlambat, persen, per_kategori


# Konsep: Perulangan dictionary dengan items(), list of dictionary
# Fungsi: Mengubah rekap per kategori menjadi baris tabel beserta persentasenya.
def ubah_rekap_ke_tabel(per_kategori):
    """Mengubah dict per_kategori menjadi list of dict untuk tabel rekap."""
    baris = []
    for nama_kategori, angka in per_kategori.items():
        persen = round(angka["selesai"] / angka["total"] * 100, 1)
        baris.append({
            "Mata Kuliah/Organisasi": nama_kategori,
            "Total": angka["total"],
            "Selesai": angka["selesai"],
            "Progres": f"{persen}%",
        })
    return baris


# Konsep: Perulangan for, akumulator (jumlah berjalan)
# Fungsi: Menyiapkan titik data grafik garis total dan selesai per tanggal tenggat.
def hitung_progres_kumulatif(daftar):
    """Menghitung progres kumulatif per tanggal tenggat untuk grafik garis.

    Untuk setiap tanggal tenggat (urut), "Total" = jumlah kegiatan yang tenggatnya
    sampai tanggal itu, "Selesai" = berapa di antaranya yang sudah selesai.
    Mengembalikan list of dict {"Tanggal": "DD-MM-YYYY", "Total": int, "Selesai": int}.
    """
    hasil = []
    total = 0
    selesai = 0
    for kegiatan in urutkan_tenggat(daftar):
        total += 1
        if kegiatan.selesai:
            selesai += 1
        tanggal = kegiatan.tenggat.strftime("%d-%m-%Y")
        if len(hasil) > 0 and hasil[-1]["Tanggal"] == tanggal:
            hasil[-1]["Total"] = total             # tanggal sama: perbarui titik terakhir
            hasil[-1]["Selesai"] = selesai
        else:
            hasil.append({"Tanggal": tanggal, "Total": total, "Selesai": selesai})
    return hasil


# Konsep: Perulangan for, pemanggilan method objek
# Fungsi: Mengubah list objek kegiatan menjadi baris tabel untuk pandas.
def ubah_ke_tabel(daftar, hari_ini=None):
    """Mengubah list kegiatan menjadi list of dict untuk pandas DataFrame."""
    tabel = []
    for kegiatan in daftar:
        tabel.append(kegiatan.ke_dict(hari_ini))
    return tabel
