import json
import os
import sqlite3

class Pengguna:

    def __init__(self, username, password, nama):
        self.username = username
        self.password = password
        self.nama = nama

    def login(self):
        print("\nLogin berhasil!")
        print("Selamat datang,", self.nama)

    def logout(self):
        print("\n", self.nama, "berhasil logout.")

    def tampilkan_menu(self):
        pass

class Admin(Pengguna):

    def tampilkan_menu(self):

        while True:

            print("\n========== MENU ADMIN ==========")
            print("1. Tambah Mahasiswa")
            print("2. Tampilkan Mahasiswa")
            print("3. Ubah Mahasiswa")
            print("4. Hapus Mahasiswa")
            print("5. Tambah Mata Kuliah")
            print("6. Tampilkan Mata Kuliah")
            print("7. Tambah Kelas Kuliah")
            print("8. Tampilkan Kelas Kuliah")
            print("9. Tambah Dosen")
            print("10. Tampilkan Dosen")
            print("11. Ubah Dosen")
            print("12. Hapus Dosen")
            print("13. Ubah Mata Kuliah")
            print("14. Hapus Mata Kuliah")
            print("15. Lihat KRS per Mata Kuliah")
            print("16. Laporan Akademik")
            print("0. Logout")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                tambah_mahasiswa()

            elif pilihan == "2":
                tampilkan_mahasiswa()

            elif pilihan == "3":
                ubah_mahasiswa()

            elif pilihan == "4":
                hapus_mahasiswa()

            elif pilihan == "5":
                tambah_matakuliah()

            elif pilihan == "6":
                tampilkan_matakuliah()

            elif pilihan == "7":
                tambah_kelas()

            elif pilihan == "8":
                tampilkan_kelas()

            elif pilihan == "9":
                tambah_dosen()

            elif pilihan == "10":
                tampilkan_dosen()

            elif pilihan == "11":
                ubah_dosen()

            elif pilihan == "12":
                hapus_dosen()

            elif pilihan == "13":
                ubah_matakuliah()

            elif pilihan == "14":
                hapus_matakuliah()

            elif pilihan == "15":
                lihat_krs_per_matakuliah()

            elif pilihan == "16":
                laporan_akademik()

            elif pilihan == "0":
                return

            else:
                print("Pilihan tidak valid!")

class Dosen(Pengguna):

    def __init__(self, username, password, nama, nidn, prodi):
        super().__init__(username, password, nama)

        self.nidn = nidn
        self.prodi = prodi

    def tampilkan_menu(self):
        print("\n========== MENU DOSEN ==========")
        print("1. Profil Dosen")
        print("2. Lihat Jadwal Mengajar")
        print("3. Lihat Daftar Mahasiswa")
        print("4. Input Nilai Mahasiswa")
        print("5. Ubah Nilai Mahasiswa")
        print("6. Rekap Nilai")
        print("0. Logout")

class Mahasiswa(Pengguna):

    def __init__(self, username, password, nama,
                 nim, prodi, angkatan):

        super().__init__(username, password, nama)

        self.nim = nim
        self.prodi = prodi
        self.angkatan = angkatan

    def tampilkan_menu(self):
        print("\n======== MENU MAHASISWA ========")
        print("1. Profil Mahasiswa")
        print("2. Lihat Mata Kuliah")
        print("3. Pengisian KRS")
        print("4. Lihat KRS Saya")
        print("5. Jadwal Perkuliahan")
        print("6. Lihat Nilai")
        print("7. Transkrip Nilai")
        print("0. Logout")

class MataKuliah:

    def __init__(self, kode, nama, sks):
        self.kode = kode
        self.nama = nama
        self.sks = sks

class KelasKuliah:

    def __init__(self, kode_kelas, kode_mk, nidn,
                 hari, waktu, ruangan, kapasitas):

        self.kode_kelas = kode_kelas
        self.kode_mk = kode_mk
        self.nidn = nidn
        self.hari = hari
        self.waktu = waktu
        self.ruangan = ruangan
        self.kapasitas = kapasitas

class KRS:

    def __init__(self, nim, kode_kelas, semester):
        self.nim = nim
        self.kode_kelas = kode_kelas
        self.semester = semester

class Nilai:

    def __init__(self, nim, kode_kelas, kehadiran, tugas, uts, uas):
        self.nim = nim
        self.kode_kelas = kode_kelas
        self.kehadiran = kehadiran
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    def hitung_nilai_akhir(self):
        return (self.kehadiran * 0.10) + (self.tugas * 0.20) + (self.uts * 0.30) + (self.uas * 0.40)

    def konversi_huruf(self):
        na = self.hitung_nilai_akhir()
        if na >= 85:
            return "A"
        elif na >= 75:
            return "B"
        elif na >= 65:
            return "C"
        elif na >= 50:
            return "D"
        else:
            return "E"

class PenyimpananDatabase:

    SKEMA = [
        "CREATE TABLE IF NOT EXISTS mahasiswa (nim TEXT PRIMARY KEY, nama TEXT, prodi TEXT, angkatan INTEGER)",
        "CREATE TABLE IF NOT EXISTS dosen (nidn TEXT PRIMARY KEY, nama TEXT, prodi TEXT)",
        "CREATE TABLE IF NOT EXISTS mata_kuliah (kode TEXT PRIMARY KEY, nama TEXT, sks INTEGER)",
        "CREATE TABLE IF NOT EXISTS kelas_kuliah (kode_kelas TEXT PRIMARY KEY, kode_mk TEXT, nidn TEXT, hari TEXT, waktu TEXT, ruangan TEXT, kapasitas INTEGER)",
        "CREATE TABLE IF NOT EXISTS krs (nim TEXT, kode_kelas TEXT, semester TEXT, PRIMARY KEY (nim, kode_kelas))",
        "CREATE TABLE IF NOT EXISTS nilai (nim TEXT, kode_kelas TEXT, kehadiran REAL, tugas REAL, uts REAL, uas REAL, PRIMARY KEY (nim, kode_kelas))"
    ]

    def __init__(self, nama_file):
        self.nama_file = nama_file

    def jalankan(self, perintah, nilai=()):
        koneksi = sqlite3.connect(self.nama_file)
        koneksi.row_factory = sqlite3.Row
        try:
            with koneksi:
                return [dict(baris) for baris in koneksi.execute(perintah, nilai)]
        finally:
            koneksi.close()

    def siapkan(self, data_awal):
        koneksi = sqlite3.connect(self.nama_file)
        try:
            with koneksi:
                for perintah in self.SKEMA:
                    koneksi.execute(perintah)

                if koneksi.execute("PRAGMA user_version").fetchone()[0] == 0:
                    for tabel, daftar in data_awal.items():
                        for data in daftar:
                            kolom = ", ".join(data)
                            tanda = ", ".join("?" for _ in data)
                            koneksi.execute(
                                f"INSERT OR IGNORE INTO {tabel} ({kolom}) VALUES ({tanda})",
                                list(data.values())
                            )
                    koneksi.execute("PRAGMA user_version = 1")
        finally:
            koneksi.close()

    def baca(self, tabel):
        return self.jalankan(f"SELECT * FROM {tabel} ORDER BY rowid")

    def tambah(self, tabel, data):
        kolom = ", ".join(data)
        tanda = ", ".join("?" for _ in data)
        self.jalankan(
            f"INSERT INTO {tabel} ({kolom}) VALUES ({tanda})",
            list(data.values())
        )

    def ubah(self, tabel, data, kunci):
        isi = ", ".join(f"{kolom} = ?" for kolom in data)
        syarat = " AND ".join(f"{kolom} = ?" for kolom in kunci)
        self.jalankan(
            f"UPDATE {tabel} SET {isi} WHERE {syarat}",
            list(data.values()) + list(kunci.values())
        )

    def hapus(self, tabel, kunci):
        syarat = " AND ".join(f"{kolom} = ?" for kolom in kunci)
        self.jalankan(
            f"DELETE FROM {tabel} WHERE {syarat}",
            list(kunci.values())
        )

database = PenyimpananDatabase("siakad.db")

class SIAKAD:

    def __init__(self, pengguna_aktif=None):
        self.pengguna_aktif = pengguna_aktif

    def cek_akses(self, role_kelas):
        return isinstance(self.pengguna_aktif, role_kelas)

    def buat_laporan_akademik(self):
        if not self.cek_akses(Admin):
            print("Akses ditolak! Hanya Admin yang dapat membuat laporan akademik.")
            return

        print("\n========== LAPORAN AKADEMIK ==========")
        print(f"Total Mahasiswa   : {len(daftar_mahasiswa)}")
        print(f"Total Dosen       : {len(daftar_dosen)}")
        print(f"Total Mata Kuliah : {len(daftar_matakuliah)}")
        print(f"Total Kelas       : {len(daftar_kelas)}")
        print(f"Total KRS Tercatat: {len(daftar_krs)}")
        print(f"Total Data Nilai  : {len(daftar_nilai)}")

        if len(daftar_nilai) > 0:
            rata_rata = sum(n.hitung_nilai_akhir() for n in daftar_nilai) / len(daftar_nilai)
            print(f"Rata-rata Nilai   : {rata_rata:.2f}")
        else:
            print("Rata-rata Nilai   : Belum ada data nilai")
        print("======================================")       

admin1 = Admin(
    "admin01",
    "admin123",
    "Admin Akademik"
)

dosen1 = Dosen(
    "dosen01",
    "dosen123",
    "Pak Budi",
    "123456",
    "Teknik Informatika"
)

mahasiswa1 = Mahasiswa(
    "mhs01",
    "mhs123",
    "Mirai",
    "251001",
    "Teknik Informatika",
    2025
)

daftar_pengguna = [
    admin1,
    dosen1,
    mahasiswa1
]

daftar_mahasiswa = [
    {
        "nim": "251001",
        "nama": "Mirai",
        "prodi": "Teknik Informatika",
        "angkatan": 2025
    }
]

daftar_dosen = [
    {
        "nidn": "123456",
        "nama": "Pak Budi",
        "prodi": "Teknik Informatika"
    }
]


daftar_matakuliah = []
daftar_kelas = []
daftar_krs = []
daftar_nilai = []

def baca_json(nama_file, data_bawaan):
    if not os.path.exists(nama_file):
        return data_bawaan

    with open(nama_file, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def siapkan_database():
    database.siapkan({
        "mahasiswa": baca_json("mahasiswa.json", daftar_mahasiswa),
        "dosen": baca_json("dosen.json", daftar_dosen),
        "mata_kuliah": baca_json("matakuliah.json", []),
        "kelas_kuliah": baca_json("kelas.json", []),
        "krs": baca_json("krs.json", []),
        "nilai": baca_json("nilai.json", [])
    })

def baca_mahasiswa():
    global daftar_mahasiswa
    daftar_mahasiswa = database.baca("mahasiswa")

def tambah_mahasiswa():

    print("\n=== TAMBAH MAHASISWA ===")

    nim = input("Masukkan NIM: ")

    for mhs in daftar_mahasiswa:
        if mhs["nim"] == nim:
            print("NIM sudah terdaftar!")
            return

    nama = input("Masukkan nama: ")
    prodi = input("Masukkan prodi: ")

    try:
        angkatan = int(input("Masukkan angkatan: "))
    except ValueError:
        print("Angkatan harus berupa angka!")
        return

    mahasiswa = {
        "nim": nim,
        "nama": nama,
        "prodi": prodi,
        "angkatan": angkatan
    }

    database.tambah("mahasiswa", mahasiswa)
    daftar_mahasiswa.append(mahasiswa)
    print("Data berhasil disimpan!")
    print("Mahasiswa berhasil ditambahkan!")

def tampilkan_mahasiswa():

    print("\n=== DATA MAHASISWA ===")

    if len(daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    for mhs in daftar_mahasiswa:

        print("----------------------")
        print("NIM      :", mhs["nim"])
        print("Nama     :", mhs["nama"])
        print("Prodi    :", mhs["prodi"])
        print("Angkatan :", mhs["angkatan"])

def ubah_mahasiswa():

    print("\n=== UBAH DATA MAHASISWA ===")

    nim = input("Masukkan NIM yang ingin diubah: ")

    for mhs in daftar_mahasiswa:

        if mhs["nim"] == nim:

            print("Data ditemukan!")

            nama = input("Nama baru: ")
            prodi = input("Prodi baru: ")

            try:
                angkatan = int(
                    input("Angkatan baru: ")
                )
            except ValueError:
                print("Angkatan harus berupa angka!")
                return

            data = {"nama": nama, "prodi": prodi, "angkatan": angkatan}
            database.ubah("mahasiswa", data, {"nim": nim})
            mhs.update(data)
            print("Data berhasil disimpan!")
            print("Data berhasil diubah!")
            return

    print("Mahasiswa tidak ditemukan!")

def hapus_mahasiswa():

    print("\n=== HAPUS MAHASISWA ===")

    nim = input("Masukkan NIM yang ingin dihapus: ")

    for mhs in daftar_mahasiswa:

        if mhs["nim"] == nim:

            database.hapus("mahasiswa", {"nim": nim})
            daftar_mahasiswa.remove(mhs)
            print("Data berhasil disimpan!")
            print("Data berhasil dihapus!")
            return

    print("Mahasiswa tidak ditemukan!")

def baca_dosen():
    global daftar_dosen
    daftar_dosen = database.baca("dosen")

def tambah_dosen():
    print("\n=== TAMBAH DOSEN ===")
    nidn = input("Masukkan NIDN: ")

    for dsn in daftar_dosen:
        if dsn["nidn"] == nidn:
            print("NIDN sudah terdaftar!")
            return

    nama = input("Masukkan nama dosen: ")
    prodi = input("Masukkan prodi: ")

    dosen = {
        "nidn": nidn,
        "nama": nama,
        "prodi": prodi
    }

    database.tambah("dosen", dosen)
    daftar_dosen.append(dosen)
    print("Data dosen berhasil disimpan!")
    print("Dosen berhasil ditambahkan!")

def tampilkan_dosen():
    print("\n=== DATA DOSEN ===")
    if len(daftar_dosen) == 0:
        print("Belum ada data dosen.")
        return

    for dsn in daftar_dosen:
        print("----------------------")
        print("NIDN  :", dsn["nidn"])
        print("Nama  :", dsn["nama"])
        print("Prodi :", dsn["prodi"])

def ubah_dosen():
    print("\n=== UBAH DATA DOSEN ===")
    nidn = input("Masukkan NIDN yang ingin diubah: ")

    for dsn in daftar_dosen:
        if dsn["nidn"] == nidn:
            print("Data ditemukan!")
            nama = input("Nama baru: ")
            prodi = input("Prodi baru: ")
            data = {"nama": nama, "prodi": prodi}
            database.ubah("dosen", data, {"nidn": nidn})
            dsn.update(data)
            print("Data dosen berhasil disimpan!")
            print("Data dosen berhasil diubah!")
            return

    print("Dosen tidak ditemukan!")

def hapus_dosen():
    print("\n=== HAPUS DOSEN ===")
    nidn = input("Masukkan NIDN yang ingin dihapus: ")

    for dsn in daftar_dosen:
        if dsn["nidn"] == nidn:
            database.hapus("dosen", {"nidn": nidn})
            daftar_dosen.remove(dsn)
            print("Data dosen berhasil disimpan!")
            print("Data dosen berhasil dihapus!")
            return

    print("Dosen tidak ditemukan!")


def tambah_matakuliah():

    print("\n=== TAMBAH MATA KULIAH ===")

    kode = input("Kode mata kuliah: ")

    for mk in daftar_matakuliah:
        if mk["kode"] == kode:
            print("Kode mata kuliah sudah terdaftar!")
            return

    nama = input("Nama mata kuliah: ")

    try:
        sks = int(input("Jumlah SKS: "))
    except ValueError:
        print("SKS harus berupa angka!")
        return

    matakuliah = {
        "kode": kode,
        "nama": nama,
        "sks": sks
    }

    database.tambah("mata_kuliah", matakuliah)
    daftar_matakuliah.append(matakuliah)
    print("Data mata kuliah berhasil disimpan!")
    print("Mata kuliah berhasil ditambahkan!")

def tampilkan_matakuliah():

    print("\n=== DAFTAR MATA KULIAH ===")

    if len(daftar_matakuliah) == 0:
        print("Belum ada mata kuliah.")
        return

    for mk in daftar_matakuliah:

        print("----------------------")
        print("Kode :", mk["kode"])
        print("Nama :", mk["nama"])
        print("SKS  :", mk["sks"])

def ubah_matakuliah():
    print("\n=== UBAH MATA KULIAH ===")
    kode = input("Masukkan kode mata kuliah yang ingin diubah: ")

    for mk in daftar_matakuliah:
        if mk["kode"] == kode:
            print("Data ditemukan!")
            nama = input("Nama mata kuliah baru: ")
            try:
                sks = int(input("Jumlah SKS baru: "))
            except ValueError:
                print("SKS harus berupa angka!")
                return

            data = {"nama": nama, "sks": sks}
            database.ubah("mata_kuliah", data, {"kode": kode})
            mk.update(data)
            print("Data mata kuliah berhasil disimpan!")
            print("Mata kuliah berhasil diubah!")
            return

    print("Mata kuliah tidak ditemukan!")

def hapus_matakuliah():
    print("\n=== HAPUS MATA KULIAH ===")
    kode = input("Masukkan kode mata kuliah yang ingin dihapus: ")

    for mk in daftar_matakuliah:
        if mk["kode"] == kode:
            database.hapus("mata_kuliah", {"kode": kode})
            daftar_matakuliah.remove(mk)
            print("Data mata kuliah berhasil disimpan!")
            print("Mata kuliah berhasil dihapus!")
            return

    print("Mata kuliah tidak ditemukan!")

def lihat_krs_per_matakuliah():
    print("\n=== DATA KRS BERDASARKAN MATA KULIAH ===")
    tampilkan_matakuliah()
    kode_mk = input("\nMasukkan kode mata kuliah: ")

    kelas_terkait = [k.kode_kelas for k in daftar_kelas if k.kode_mk == kode_mk]

    if len(kelas_terkait) == 0:
        print("Belum ada kelas untuk mata kuliah tersebut.")
        return

    ada_data = False
    for krs in daftar_krs:
        if krs.kode_kelas in kelas_terkait:
            ada_data = True
            nama_mhs = "Tidak ditemukan"
            for mhs in daftar_mahasiswa:
                if mhs["nim"] == krs.nim:
                    nama_mhs = mhs["nama"]
                    break
            print("----------------------")
            print("NIM        :", krs.nim)
            print("Nama       :", nama_mhs)
            print("Kode Kelas :", krs.kode_kelas)
            print("Semester   :", krs.semester)

    if not ada_data:
        print("Belum ada mahasiswa yang mengambil mata kuliah ini.")


def baca_matakuliah():
    global daftar_matakuliah
    daftar_matakuliah = database.baca("mata_kuliah")

def baca_kelas():
    global daftar_kelas
    daftar_kelas = [KelasKuliah(**data) for data in database.baca("kelas_kuliah")]

def tambah_kelas():

    print("\n=== TAMBAH KELAS KULIAH ===")

    kode_kelas = input("Kode kelas: ")

    for kelas in daftar_kelas:
        if kelas.kode_kelas == kode_kelas:
            print("Kode kelas sudah terdaftar!")
            return

    kode_mk = input("Kode mata kuliah: ")

    mata_kuliah_ada = False

    for mk in daftar_matakuliah:
        if mk["kode"] == kode_mk:
            mata_kuliah_ada = True
            break

    if not mata_kuliah_ada:
        print("Mata kuliah tidak ditemukan!")
        return

    nidn = input("NIDN dosen: ")

    dosen_ada = False

    for dsn in daftar_dosen:
        if dsn["nidn"] == nidn:
            dosen_ada = True
            break

    if not dosen_ada:
        print("Dosen tidak ditemukan!")
        return

    hari = input("Hari: ")
    waktu = input("Waktu: ")
    ruangan = input("Ruangan: ")

    try:
        kapasitas = int(input("Kapasitas kelas: "))
    except ValueError:
        print("Kapasitas harus berupa angka!")
        return

    if kapasitas <= 0:
        print("Kapasitas harus lebih dari 0!")
        return

    kelas = KelasKuliah(
        kode_kelas,
        kode_mk,
        nidn,
        hari,
        waktu,
        ruangan,
        kapasitas
    )

    database.tambah("kelas_kuliah", vars(kelas))
    daftar_kelas.append(kelas)
    print("Data kelas berhasil disimpan!")

    print("Kelas berhasil ditambahkan!")

def tampilkan_kelas():

    print("\n=== DAFTAR KELAS KULIAH ===")

    if len(daftar_kelas) == 0:
        print("Belum ada kelas kuliah.")
        return

    for kelas in daftar_kelas:

        print("----------------------")
        print("Kode kelas :", kelas.kode_kelas)
        print("Kode MK    :", kelas.kode_mk)
        print("NIDN dosen :", kelas.nidn)
        print("Hari       :", kelas.hari)
        print("Waktu      :", kelas.waktu)
        print("Ruangan    :", kelas.ruangan)
        print("Kapasitas  :", kelas.kapasitas)

def isi_krs(pengguna):

    print("\n=== PENGISIAN KRS ===")

    tampilkan_kelas()

    kode_kelas = input("\nMasukkan kode kelas: ")

    kelas_ditemukan = None

    for kelas in daftar_kelas:
        if kelas.kode_kelas == kode_kelas:
            kelas_ditemukan = kelas
            break

    if kelas_ditemukan is None:
        print("Kelas tidak ditemukan!")
        return

    jumlah_peserta = 0

    for krs in daftar_krs:
        if krs.kode_kelas == kode_kelas:
            jumlah_peserta += 1

    if jumlah_peserta >= kelas_ditemukan.kapasitas:
        print("Kelas sudah penuh!")
        return

    for krs in daftar_krs:
        if krs.nim == pengguna.nim and krs.kode_kelas == kode_kelas:
            print("Kelas sudah masuk KRS!")
            return

    semester = input("Masukkan semester: ")

    data_krs = KRS(
        pengguna.nim,
        kode_kelas,
        semester
    )

    database.tambah("krs", vars(data_krs))
    daftar_krs.append(data_krs)
    print("Data KRS berhasil disimpan!")
    print("KRS berhasil ditambahkan!")

def baca_krs():
    global daftar_krs
    daftar_krs = [KRS(**data) for data in database.baca("krs")]

def baca_nilai():
    global daftar_nilai
    daftar_nilai = [Nilai(**data) for data in database.baca("nilai")]

def input_angka_nilai(label):
    while True:
        try:
            angka = float(input(f"{label} (0-100): "))
            if 0 <= angka <= 100:
                return angka
            else:
                print("Nilai harus di antara 0 sampai 100!")
        except ValueError:
            print("Input harus berupa angka!")

def profil_dosen(pengguna):
    print("\n=== PROFIL DOSEN ===")
    print("Nama  :", pengguna.nama)
    print("NIDN  :", pengguna.nidn)
    print("Prodi :", pengguna.prodi)

def jadwal_mengajar(pengguna):
    print("\n=== JADWAL MENGAJAR ===")
    ada = False
    for kelas in daftar_kelas:
        if kelas.nidn == pengguna.nidn:
            ada = True
            nama_mk = kelas.kode_mk
            for mk in daftar_matakuliah:
                if mk["kode"] == kelas.kode_mk:
                    nama_mk = mk["nama"]
                    break
            print("----------------------")
            print("Kode Kelas  :", kelas.kode_kelas)
            print("Mata Kuliah :", nama_mk)
            print("Hari        :", kelas.hari)
            print("Waktu       :", kelas.waktu)
            print("Ruangan     :", kelas.ruangan)
    if not ada:
        print("Belum ada jadwal mengajar.")

def daftar_mahasiswa_dosen(pengguna):
    print("\n=== DAFTAR MAHASISWA PADA KELAS YANG DIAMPU ===")
    kelas_diampu = [k.kode_kelas for k in daftar_kelas if k.nidn == pengguna.nidn]
    if not kelas_diampu:
        print("Anda belum mengampu kelas apa pun.")
        return

    ada = False
    for krs in daftar_krs:
        if krs.kode_kelas in kelas_diampu:
            ada = True
            nama_mhs = "Tidak ditemukan"
            for mhs in daftar_mahasiswa:
                if mhs["nim"] == krs.nim:
                    nama_mhs = mhs["nama"]
                    break
            print("----------------------")
            print("Kode Kelas :", krs.kode_kelas)
            print("NIM        :", krs.nim)
            print("Nama       :", nama_mhs)
    if not ada:
        print("Belum ada mahasiswa yang mengambil kelas Anda.")

def input_nilai(pengguna):
    print("\n=== INPUT NILAI MAHASISWA ===")
    kode_kelas = input("Masukkan kode kelas yang diampu: ")

    kelas_valid = any(k.kode_kelas == kode_kelas and k.nidn == pengguna.nidn for k in daftar_kelas)
    if not kelas_valid:
        print("Kelas tidak ditemukan atau bukan kelas yang Anda ampu!")
        return

    nim = input("Masukkan NIM mahasiswa: ")
    krs_valid = any(krs.nim == nim and krs.kode_kelas == kode_kelas for krs in daftar_krs)
    if not krs_valid:
        print("Mahasiswa tidak terdaftar di kelas ini!")
        return

    for n in daftar_nilai:
        if n.nim == nim and n.kode_kelas == kode_kelas:
            print("Nilai mahasiswa ini sudah ada! Silakan gunakan menu Ubah Nilai.")
            return

    kehadiran = input_angka_nilai("Nilai Kehadiran")
    tugas = input_angka_nilai("Nilai Tugas")
    uts = input_angka_nilai("Nilai UTS")
    uas = input_angka_nilai("Nilai UAS")

    nilai_baru = Nilai(nim, kode_kelas, kehadiran, tugas, uts, uas)
    database.tambah("nilai", vars(nilai_baru))
    daftar_nilai.append(nilai_baru)
    print("Data nilai berhasil disimpan!")
    print(f"Nilai berhasil disimpan! Nilai Akhir: {nilai_baru.hitung_nilai_akhir():.2f} ({nilai_baru.konversi_huruf()})")

def ubah_nilai(pengguna):
    print("\n=== UBAH NILAI MAHASISWA ===")
    kode_kelas = input("Masukkan kode kelas yang diampu: ")

    kelas_valid = any(k.kode_kelas == kode_kelas and k.nidn == pengguna.nidn for k in daftar_kelas)
    if not kelas_valid:
        print("Kelas tidak ditemukan atau bukan kelas yang Anda ampu!")
        return

    nim = input("Masukkan NIM mahasiswa: ")
    for n in daftar_nilai:
        if n.nim == nim and n.kode_kelas == kode_kelas:
            print("Data nilai ditemukan! Masukkan nilai baru:")
            n.kehadiran = input_angka_nilai("Nilai Kehadiran")
            n.tugas = input_angka_nilai("Nilai Tugas")
            n.uts = input_angka_nilai("Nilai UTS")
            n.uas = input_angka_nilai("Nilai UAS")
            database.ubah("nilai", vars(n), {"nim": nim, "kode_kelas": kode_kelas})
            print("Data nilai berhasil disimpan!")
            print(f"Nilai berhasil diubah! Nilai Akhir: {n.hitung_nilai_akhir():.2f} ({n.konversi_huruf()})")
            return

    print("Data nilai belum ditemukan untuk mahasiswa tersebut.")

def rekap_nilai_dosen(pengguna):
    print("\n=== REKAP NILAI PERKULIAHAN ===")
    kelas_diampu = [k.kode_kelas for k in daftar_kelas if k.nidn == pengguna.nidn]
    ada = False
    for n in daftar_nilai:
        if n.kode_kelas in kelas_diampu:
            ada = True
            nama_mhs = "Tidak ditemukan"
            for mhs in daftar_mahasiswa:
                if mhs["nim"] == n.nim:
                    nama_mhs = mhs["nama"]
                    break
            print("----------------------")
            print(f"Kelas      : {n.kode_kelas}")
            print(f"Mahasiswa  : {n.nim} - {nama_mhs}")
            print(f"Kehadiran  : {n.kehadiran} | Tugas: {n.tugas} | UTS: {n.uts} | UAS: {n.uas}")
            print(f"Nilai Akhir: {n.hitung_nilai_akhir():.2f} | Huruf: {n.konversi_huruf()}")
    if not ada:
        print("Belum ada data nilai untuk kelas yang Anda ampu.")

def menu_dosen(pengguna):
    while True:
        pengguna.tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            profil_dosen(pengguna)
        elif pilihan == "2":
            jadwal_mengajar(pengguna)
        elif pilihan == "3":
            daftar_mahasiswa_dosen(pengguna)
        elif pilihan == "4":
            input_nilai(pengguna)
        elif pilihan == "5":
            ubah_nilai(pengguna)
        elif pilihan == "6":
            rekap_nilai_dosen(pengguna)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid!")

def menu_mahasiswa(pengguna):

    while True:

        pengguna.tampilkan_menu()

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            profil_mahasiswa(pengguna)

        elif pilihan == "2":
            tampilkan_matakuliah()
            tampilkan_kelas()

        elif pilihan == "3":
            isi_krs(pengguna)

        elif pilihan == "4":
            lihat_krs_mahasiswa(pengguna)

        elif pilihan == "5":
            jadwal_mahasiswa(pengguna)

        elif pilihan == "6":
            lihat_nilai_mahasiswa(pengguna)

        elif pilihan == "7":
            transkrip_nilai_mahasiswa(pengguna)

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid!")

def lihat_krs_mahasiswa(pengguna):

    print("\n=== KRS SAYA ===")

    total_sks = 0
    ada_krs = False

    for krs in daftar_krs:

        if krs.nim == pengguna.nim:

            ada_krs = True

            for kelas in daftar_kelas:

                if kelas.kode_kelas == krs.kode_kelas:

                    for mk in daftar_matakuliah:

                        if mk["kode"] == kelas.kode_mk:

                            print("--------------------")
                            print("Mata Kuliah :", mk["nama"])
                            print("Kode Kelas  :", kelas.kode_kelas)
                            print("SKS         :", mk["sks"])
                            print("Semester    :", krs.semester)

                            total_sks += mk["sks"]

    if not ada_krs:
        print("Kamu belum mengambil mata kuliah.")

    print("--------------------")
    print("Total SKS:", total_sks)

def laporan_akademik():
    sistem = SIAKAD(pengguna_aktif=admin1)
    sistem.buat_laporan_akademik()

def jadwal_mahasiswa(pengguna):

    print("\n=== JADWAL PERKULIAHAN ===")

    ada_jadwal = False

    for krs in daftar_krs:

        if krs.nim == pengguna.nim:

            for kelas in daftar_kelas:

                if kelas.kode_kelas == krs.kode_kelas:

                    ada_jadwal = True

                    nama_mk = "Tidak ditemukan"

                    for mk in daftar_matakuliah:

                        if mk["kode"] == kelas.kode_mk:
                            nama_mk = mk["nama"]

                    print("----------------------")
                    print("Mata Kuliah :", nama_mk)
                    print("Hari        :", kelas.hari)
                    print("Waktu       :", kelas.waktu)
                    print("Ruangan     :", kelas.ruangan)

    if not ada_jadwal:
        print("Belum ada jadwal perkuliahan.")

def profil_mahasiswa(pengguna):
    print("\n=== PROFIL MAHASISWA ===")
    print("NIM      :", pengguna.nim)
    print("Nama     :", pengguna.nama)
    print("Prodi    :", pengguna.prodi)
    print("Angkatan :", pengguna.angkatan)

def konversi_bobot_ipk(huruf):
    bobot = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "E": 0.0}
    return bobot.get(huruf, 0.0)

def lihat_nilai_mahasiswa(pengguna):
    print("\n=== NILAI MATA KULIAH ===")
    ada_nilai = False

    for n in daftar_nilai:
        if n.nim == pengguna.nim:
            ada_nilai = True
            nama_mk = "Tidak ditemukan"
            for kelas in daftar_kelas:
                if kelas.kode_kelas == n.kode_kelas:
                    for mk in daftar_matakuliah:
                        if mk["kode"] == kelas.kode_mk:
                            nama_mk = mk["nama"]
                            break
                    break

            print("----------------------")
            print("Mata Kuliah :", nama_mk)
            print("Kode Kelas  :", n.kode_kelas)
            print(f"Nilai Akhir : {n.hitung_nilai_akhir():.2f}")
            print("Huruf       :", n.konversi_huruf())

    if not ada_nilai:
        print("Belum ada nilai yang diinput oleh dosen.")

def transkrip_nilai_mahasiswa(pengguna):
    print("\n=== TRANSKRIP NILAI & IPK ===")
    total_sks = 0
    total_bobot = 0.0
    ada_nilai = False

    for n in daftar_nilai:
        if n.nim == pengguna.nim:
            ada_nilai = True
            nama_mk = "Tidak ditemukan"
            sks = 0
            for kelas in daftar_kelas:
                if kelas.kode_kelas == n.kode_kelas:
                    for mk in daftar_matakuliah:
                        if mk["kode"] == kelas.kode_mk:
                            nama_mk = mk["nama"]
                            sks = mk["sks"]
                            break
                    break

            huruf = n.konversi_huruf()
            bobot = konversi_bobot_ipk(huruf)
            total_sks += sks
            total_bobot += bobot * sks

            print("----------------------")
            print(f"Mata Kuliah : {nama_mk} ({sks} SKS)")
            print(f"Nilai Akhir : {n.hitung_nilai_akhir():.2f} | Huruf: {huruf} | Bobot: {bobot}")

    if not ada_nilai:
        print("Belum ada data nilai untuk transkrip.")
    else:
        ipk = total_bobot / total_sks if total_sks > 0 else 0.0
        print("----------------------")
        print(f"Total SKS Dinilai : {total_sks}")
        print(f"IPK               : {ipk:.2f}")

def proses_login():

    print("\n================================")
    print("       LOGIN MINI SIAKAD")
    print("================================")

    username = input("Username : ")
    password = input("Password : ")

    for pengguna in daftar_pengguna:

        if (pengguna.username == username and
                pengguna.password == password):

            pengguna.login()

            return pengguna

    print("\nUsername atau password salah!")

    return None

def jalankan_menu(pengguna):

    if isinstance(pengguna, Admin):
        pengguna.tampilkan_menu()

    elif isinstance(pengguna, Mahasiswa):
        menu_mahasiswa(pengguna)

    elif isinstance(pengguna, Dosen):
        menu_dosen(pengguna)

    pengguna.logout()

def main():
    while True:
        try:
            pengguna = proses_login()
            if pengguna is not None:
                jalankan_menu(pengguna)
            else:
                print("Silakan coba login kembali.")
        except KeyboardInterrupt:
            print("\nProgram dihentikan oleh pengguna.")
            break
        except Exception as e:
            print(f"\nTerjadi kesalahan: {e}. Program kembali ke menu login.")

if __name__ == "__main__":
    siapkan_database()
    baca_mahasiswa()
    baca_dosen()
    baca_matakuliah()
    baca_kelas()
    baca_krs()
    baca_nilai()
    main()

