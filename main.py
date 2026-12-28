import json
import os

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

daftar_matakuliah = []
daftar_kelas = []
daftar_krs = []

def simpan_mahasiswa():

    with open("mahasiswa.json", "w") as file:

        json.dump(
            daftar_mahasiswa,
            file,
            indent=4
        )

    print("Data berhasil disimpan!")

def baca_mahasiswa():

    global daftar_mahasiswa

    if os.path.exists("mahasiswa.json"):

        with open("mahasiswa.json", "r") as file:

            try:
                daftar_mahasiswa = json.load(file)

            except json.JSONDecodeError:
                daftar_mahasiswa = []

    else:
        simpan_mahasiswa()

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

    daftar_mahasiswa.append(mahasiswa)
    simpan_mahasiswa()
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

            mhs["nama"] = input("Nama baru: ")
            mhs["prodi"] = input("Prodi baru: ")

            try:
                mhs["angkatan"] = int(
                    input("Angkatan baru: ")
                )
            except ValueError:
                print("Angkatan harus berupa angka!")
                return

            simpan_mahasiswa()
            print("Data berhasil diubah!")
            return

    print("Mahasiswa tidak ditemukan!")

def hapus_mahasiswa():

    print("\n=== HAPUS MAHASISWA ===")

    nim = input("Masukkan NIM yang ingin dihapus: ")

    for mhs in daftar_mahasiswa:

        if mhs["nim"] == nim:

            daftar_mahasiswa.remove(mhs)

            simpan_mahasiswa()
            print("Data berhasil dihapus!")
            return

    print("Mahasiswa tidak ditemukan!")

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

    daftar_matakuliah.append(matakuliah)
    simpan_matakuliah()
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

def simpan_matakuliah():

    with open("matakuliah.json", "w") as file:

        json.dump(
            daftar_matakuliah,
            file,
            indent=4
        )

    print("Data mata kuliah berhasil disimpan!")

def baca_matakuliah():

    global daftar_matakuliah

    if os.path.exists("matakuliah.json"):

        with open("matakuliah.json", "r") as file:

            try:
                daftar_matakuliah = json.load(file)

            except json.JSONDecodeError:
                daftar_matakuliah = []

    else:
        simpan_matakuliah()

def simpan_kelas():

    data_kelas = []

    for kelas in daftar_kelas:

        data = {
            "kode_kelas": kelas.kode_kelas,
            "kode_mk": kelas.kode_mk,
            "nidn": kelas.nidn,
            "hari": kelas.hari,
            "waktu": kelas.waktu,
            "ruangan": kelas.ruangan,
            "kapasitas": kelas.kapasitas
        }

        data_kelas.append(data)

    with open("kelas.json", "w") as file:

        json.dump(data_kelas, file, indent=4)

    print("Data kelas berhasil disimpan!")

def baca_kelas():

    global daftar_kelas

    daftar_kelas = []

    if os.path.exists("kelas.json"):

        with open("kelas.json", "r") as file:

            try:
                data_kelas = json.load(file)

                for data in data_kelas:

                    kelas = KelasKuliah(
                        data["kode_kelas"],
                        data["kode_mk"],
                        data["nidn"],
                        data["hari"],
                        data["waktu"],
                        data["ruangan"],
                        data["kapasitas"]
                    )

                    daftar_kelas.append(kelas)

            except json.JSONDecodeError:
                daftar_kelas = []

def tambah_kelas():

    print("\n=== TAMBAH KELAS KULIAH ===")

    kode_kelas = input("Kode kelas: ")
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

    for pengguna in daftar_pengguna:
        if isinstance(pengguna, Dosen):
            if pengguna.nidn == nidn:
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

    daftar_kelas.append(kelas)

    simpan_kelas()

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

    daftar_krs.append(data_krs)
    simpan_krs()
    print("KRS berhasil ditambahkan!")

def simpan_krs():

    data_krs = []

    for krs in daftar_krs:

        data = {
            "nim": krs.nim,
            "kode_kelas": krs.kode_kelas,
            "semester": krs.semester
        }

        data_krs.append(data)

    with open("krs.json", "w") as file:

        json.dump(data_krs, file, indent=4)

    print("Data KRS berhasil disimpan!")

def baca_krs():

    global daftar_krs

    daftar_krs = []

    if os.path.exists("krs.json"):

        with open("krs.json", "r") as file:

            try:
                data_krs = json.load(file)

                for data in data_krs:

                    krs = KRS(
                        data["nim"],
                        data["kode_kelas"],
                        data["semester"]
                    )

                    daftar_krs.append(krs)

            except json.JSONDecodeError:
                daftar_krs = []

def menu_mahasiswa(pengguna):

    while True:

        pengguna.tampilkan_menu()

        pilihan = input("Pilih menu: ")

        if pilihan == "3":
            isi_krs(pengguna)

        elif pilihan == "4":
            lihat_krs_mahasiswa(pengguna)
    
        elif pilihan == "5":
            jadwal_mahasiswa(pengguna)

        elif pilihan == "0":
            break

        else:
            print("Fitur belum tersedia!")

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
        pengguna.tampilkan_menu()

    pengguna.logout()

def main():

    while True:

        pengguna = proses_login()

        if pengguna is not None:

            jalankan_menu(pengguna)

        else:

            print("Silakan coba login kembali.")

if __name__ == "__main__":
    baca_mahasiswa()
    baca_matakuliah()
    baca_kelas()
    baca_krs()
    main()

