import json
import os
import sqlite3

FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

def baca_json(nama_file, data_bawaan):
    nama_file = os.path.join(FOLDER_DATA, nama_file)

    if not os.path.exists(nama_file):
        return data_bawaan

    with open(nama_file, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def input_wajib(label):
    while True:
        isi = input(label).strip()

        if isi:
            return isi

        print("Isian tidak boleh kosong!")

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

class Pengguna:

    def __init__(self, username, password, nama, siakad):
        self.username = username
        self.password = password
        self.nama = nama
        self.siakad = siakad

    def login(self):
        print("\nLogin berhasil!")
        print("Selamat datang,", self.nama)

    def logout(self):
        print("\n", self.nama, "berhasil logout.")

    def tampilkan_menu(self):
        pass

    def daftar_aksi(self):
        return {}

    def jalankan(self):
        while True:
            self.tampilkan_menu()
            pilihan = input("Pilih menu: ")

            if pilihan == "0":
                return

            aksi = self.daftar_aksi().get(pilihan)

            if aksi is None:
                print("Pilihan tidak valid!")
            elif aksi() is False:
                return

    def ganti_password(self):
        print("\n=== GANTI PASSWORD ===")

        for percobaan in range(1, 4):
            lama = input("Password lama : ")

            if lama == self.password:
                break

            if percobaan == 3:
                print("Sudah 3x salah. Kamu otomatis logout.")
                return False

            print(f"Password lama salah! Sisa percobaan: {3 - percobaan}")

        baru = input("Password baru : ")

        if len(baru) < 6:
            print("Password baru minimal 6 karakter!")
            return True

        if input("Ulangi password baru : ") != baru:
            print("Konfirmasi password tidak sama!")
            return True

        self.siakad.database.ubah("pengguna", {"password": baru}, {"username": self.username})
        self.password = baru
        print("Password berhasil diubah!")
        return True

class Admin(Pengguna):

    def tampilkan_menu(self):
        print("\n========== MENU ADMIN ==========")
        print("1. Kelola Data Mahasiswa")
        print("2. Kelola Data Dosen")
        print("3. Kelola Mata Kuliah")
        print("4. Kelola Kelas Perkuliahan")
        print("5. Kelola Jadwal Perkuliahan")
        print("6. Lihat Data KRS Mahasiswa")
        print("7. Laporan Akademik")
        print("0. Logout")

    def daftar_aksi(self):
        return {
            "1": self.kelola_mahasiswa,
            "2": self.kelola_dosen,
            "3": self.kelola_matakuliah,
            "4": self.kelola_kelas,
            "5": self.ubah_jadwal,
            "6": self.lihat_krs_per_matakuliah,
            "7": self.buat_laporan_akademik
        }

    def submenu(self, judul, daftar):
        while True:
            print(f"\n====== {judul} ======")

            for nomor, (label, _) in enumerate(daftar, 1):
                print(f"{nomor}. {label}")

            print("0. Kembali")
            pilihan = input("Pilih menu: ")

            if pilihan == "0":
                return

            aksi = {str(nomor): fungsi for nomor, (_, fungsi) in enumerate(daftar, 1)}.get(pilihan)

            if aksi is None:
                print("Pilihan tidak valid!")
            else:
                aksi()

    def kelola_mahasiswa(self):
        self.submenu("KELOLA DATA MAHASISWA", [
            ("Tambah", self.tambah_mahasiswa),
            ("Tampilkan", self.tampilkan_mahasiswa),
            ("Ubah", self.ubah_mahasiswa),
            ("Hapus", self.hapus_mahasiswa)
        ])

    def kelola_dosen(self):
        self.submenu("KELOLA DATA DOSEN", [
            ("Tambah", self.tambah_dosen),
            ("Tampilkan", self.tampilkan_dosen),
            ("Ubah", self.ubah_dosen),
            ("Hapus", self.hapus_dosen)
        ])

    def kelola_matakuliah(self):
        self.submenu("KELOLA MATA KULIAH", [
            ("Tambah", self.tambah_matakuliah),
            ("Tampilkan", self.tampilkan_matakuliah),
            ("Ubah", self.ubah_matakuliah),
            ("Hapus", self.hapus_matakuliah)
        ])

    def kelola_kelas(self):
        self.submenu("KELOLA KELAS PERKULIAHAN", [
            ("Tambah", self.tambah_kelas),
            ("Tampilkan", self.tampilkan_kelas),
            ("Hapus", self.hapus_kelas)
        ])

    def tambah_mahasiswa(self):

        print("\n=== TAMBAH MAHASISWA ===")

        nim = input_wajib("Masukkan NIM: ")

        for mhs in self.siakad.daftar_mahasiswa:
            if mhs["nim"] == nim:
                print("NIM sudah terdaftar!")
                return

        if self.siakad.database.cari("pengguna", {"username": nim}):
            print("NIM sudah dipakai sebagai username akun lain!")
            return

        nama = input_wajib("Masukkan nama: ")
        prodi = input_wajib("Masukkan prodi: ")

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

        self.siakad.database.tambah("mahasiswa", mahasiswa)
        self.siakad.daftar_mahasiswa.append(mahasiswa)
        print("Data berhasil disimpan!")
        self.siakad.database.tambah("pengguna", {"username": nim, "password": "mhs123", "peran": "mahasiswa", "nomor": nim})
        print("Mahasiswa berhasil ditambahkan!")
        print(f"Akun: username {nim} | password mhs123")

    def tampilkan_mahasiswa(self):

        print("\n=== DATA MAHASISWA ===")

        if len(self.siakad.daftar_mahasiswa) == 0:
            print("Belum ada data mahasiswa.")
            return

        for mhs in self.siakad.daftar_mahasiswa:

            print("----------------------")
            print("NIM      :", mhs["nim"])
            print("Nama     :", mhs["nama"])
            print("Prodi    :", mhs["prodi"])
            print("Angkatan :", mhs["angkatan"])

    def ubah_mahasiswa(self):

        print("\n=== UBAH DATA MAHASISWA ===")

        nim = input("Masukkan NIM yang ingin diubah: ")

        for mhs in self.siakad.daftar_mahasiswa:

            if mhs["nim"] == nim:

                print("Data ditemukan!")

                nama = input_wajib("Nama baru: ")
                prodi = input_wajib("Prodi baru: ")

                try:
                    angkatan = int(
                        input("Angkatan baru: ")
                    )
                except ValueError:
                    print("Angkatan harus berupa angka!")
                    return

                data = {"nama": nama, "prodi": prodi, "angkatan": angkatan}
                self.siakad.database.ubah("mahasiswa", data, {"nim": nim})
                mhs.update(data)
                print("Data berhasil disimpan!")
                print("Data berhasil diubah!")
                return

        print("Mahasiswa tidak ditemukan!")

    def hapus_mahasiswa(self):

        print("\n=== HAPUS MAHASISWA ===")

        nim = input("Masukkan NIM yang ingin dihapus: ")

        for mhs in self.siakad.daftar_mahasiswa:

            if mhs["nim"] == nim:

                self.siakad.database.hapus("mahasiswa", {"nim": nim})
                self.siakad.database.hapus("pengguna", {"peran": "mahasiswa", "nomor": nim})
                self.siakad.daftar_mahasiswa.remove(mhs)
                self.siakad.database.hapus("krs", {"nim": nim})
                self.siakad.database.hapus("nilai", {"nim": nim})
                self.siakad.muat_krs()
                self.siakad.muat_nilai()
                print("Data berhasil disimpan!")
                print("Data berhasil dihapus!")
                return

        print("Mahasiswa tidak ditemukan!")

    def tambah_dosen(self):
        print("\n=== TAMBAH DOSEN ===")
        nidn = input_wajib("Masukkan NIDN: ")

        for dsn in self.siakad.daftar_dosen:
            if dsn["nidn"] == nidn:
                print("NIDN sudah terdaftar!")
                return

        if self.siakad.database.cari("pengguna", {"username": nidn}):
            print("NIDN sudah dipakai sebagai username akun lain!")
            return

        nama = input_wajib("Masukkan nama dosen: ")
        prodi = input_wajib("Masukkan prodi: ")

        dosen = {
            "nidn": nidn,
            "nama": nama,
            "prodi": prodi
        }

        self.siakad.database.tambah("dosen", dosen)
        self.siakad.daftar_dosen.append(dosen)
        print("Data dosen berhasil disimpan!")
        self.siakad.database.tambah("pengguna", {"username": nidn, "password": "dosen123", "peran": "dosen", "nomor": nidn})
        print("Dosen berhasil ditambahkan!")
        print(f"Akun: username {nidn} | password dosen123")

    def tampilkan_dosen(self):
        print("\n=== DATA DOSEN ===")
        if len(self.siakad.daftar_dosen) == 0:
            print("Belum ada data dosen.")
            return

        for dsn in self.siakad.daftar_dosen:
            print("----------------------")
            print("NIDN  :", dsn["nidn"])
            print("Nama  :", dsn["nama"])
            print("Prodi :", dsn["prodi"])

    def ubah_dosen(self):
        print("\n=== UBAH DATA DOSEN ===")
        nidn = input("Masukkan NIDN yang ingin diubah: ")

        for dsn in self.siakad.daftar_dosen:
            if dsn["nidn"] == nidn:
                print("Data ditemukan!")
                nama = input_wajib("Nama baru: ")
                prodi = input_wajib("Prodi baru: ")
                data = {"nama": nama, "prodi": prodi}
                self.siakad.database.ubah("dosen", data, {"nidn": nidn})
                dsn.update(data)
                print("Data dosen berhasil disimpan!")
                print("Data dosen berhasil diubah!")
                return

        print("Dosen tidak ditemukan!")

    def hapus_dosen(self):
        print("\n=== HAPUS DOSEN ===")
        nidn = input("Masukkan NIDN yang ingin dihapus: ")

        for dsn in self.siakad.daftar_dosen:
            if dsn["nidn"] == nidn:
                if any(kelas.nidn == nidn for kelas in self.siakad.daftar_kelas):
                    print("Dosen masih mengampu kelas, tidak bisa dihapus!")
                    return

                self.siakad.database.hapus("dosen", {"nidn": nidn})
                self.siakad.database.hapus("pengguna", {"peran": "dosen", "nomor": nidn})
                self.siakad.daftar_dosen.remove(dsn)
                print("Data dosen berhasil disimpan!")
                print("Data dosen berhasil dihapus!")
                return

        print("Dosen tidak ditemukan!")

    def tambah_matakuliah(self):

        print("\n=== TAMBAH MATA KULIAH ===")

        kode = input_wajib("Kode mata kuliah: ")

        for mk in self.siakad.daftar_matakuliah:
            if mk.kode == kode:
                print("Kode mata kuliah sudah terdaftar!")
                return

        nama = input_wajib("Nama mata kuliah: ")

        try:
            sks = int(input("Jumlah SKS: "))
        except ValueError:
            print("SKS harus berupa angka!")
            return

        if sks <= 0:
            print("SKS harus lebih dari 0!")
            return

        matakuliah = MataKuliah(kode, nama, sks)

        self.siakad.database.tambah("mata_kuliah", vars(matakuliah))
        self.siakad.daftar_matakuliah.append(matakuliah)
        print("Data mata kuliah berhasil disimpan!")
        print("Mata kuliah berhasil ditambahkan!")

    def tampilkan_matakuliah(self):
        self.siakad.tampilkan_matakuliah()

    def ubah_matakuliah(self):
        print("\n=== UBAH MATA KULIAH ===")
        kode = input("Masukkan kode mata kuliah yang ingin diubah: ")

        for mk in self.siakad.daftar_matakuliah:
            if mk.kode == kode:
                print("Data ditemukan!")
                nama = input_wajib("Nama mata kuliah baru: ")
                try:
                    sks = int(input("Jumlah SKS baru: "))
                except ValueError:
                    print("SKS harus berupa angka!")
                    return

                if sks <= 0:
                    print("SKS harus lebih dari 0!")
                    return

                data = {"nama": nama, "sks": sks}
                self.siakad.database.ubah("mata_kuliah", data, {"kode": kode})
                mk.nama = nama
                mk.sks = sks
                print("Data mata kuliah berhasil disimpan!")
                print("Mata kuliah berhasil diubah!")
                return

        print("Mata kuliah tidak ditemukan!")

    def hapus_matakuliah(self):
        print("\n=== HAPUS MATA KULIAH ===")
        kode = input("Masukkan kode mata kuliah yang ingin dihapus: ")

        for mk in self.siakad.daftar_matakuliah:
            if mk.kode == kode:
                if any(kelas.kode_mk == kode for kelas in self.siakad.daftar_kelas):
                    print("Mata kuliah masih dipakai kelas, tidak bisa dihapus!")
                    return

                self.siakad.database.hapus("mata_kuliah", {"kode": kode})
                self.siakad.daftar_matakuliah.remove(mk)
                print("Data mata kuliah berhasil disimpan!")
                print("Mata kuliah berhasil dihapus!")
                return

        print("Mata kuliah tidak ditemukan!")

    def tambah_kelas(self):

        print("\n=== TAMBAH KELAS KULIAH ===")

        kode_kelas = input_wajib("Kode kelas: ")

        for kelas in self.siakad.daftar_kelas:
            if kelas.kode_kelas == kode_kelas:
                print("Kode kelas sudah terdaftar!")
                return

        kode_mk = input("Kode mata kuliah: ")

        mata_kuliah_ada = False

        for mk in self.siakad.daftar_matakuliah:
            if mk.kode == kode_mk:
                mata_kuliah_ada = True
                break

        if not mata_kuliah_ada:
            print("Mata kuliah tidak ditemukan!")
            return

        nidn = input("NIDN dosen: ")

        dosen_ada = False

        for dsn in self.siakad.daftar_dosen:
            if dsn["nidn"] == nidn:
                dosen_ada = True
                break

        if not dosen_ada:
            print("Dosen tidak ditemukan!")
            return

        hari = input_wajib("Hari: ")
        waktu = input_wajib("Waktu: ")
        ruangan = input_wajib("Ruangan: ")

        try:
            kapasitas = int(input("Kapasitas kelas: "))
        except ValueError:
            print("Kapasitas harus berupa angka!")
            return

        if kapasitas <= 0:
            print("Kapasitas harus lebih dari 0!")
            return

        bentrok = self.cari_bentrok(hari, waktu, ruangan)

        if bentrok:
            print(f"Jadwal bentrok dengan kelas {bentrok}!")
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

        self.siakad.database.tambah("kelas_kuliah", vars(kelas))
        self.siakad.daftar_kelas.append(kelas)
        print("Data kelas berhasil disimpan!")

        print("Kelas berhasil ditambahkan!")

    def tampilkan_kelas(self):
        self.siakad.tampilkan_kelas()

    def hapus_kelas(self):
        print("\n=== HAPUS KELAS KULIAH ===")
        kode_kelas = input_wajib("Masukkan kode kelas yang ingin dihapus: ")

        for kelas in self.siakad.daftar_kelas:
            if kelas.kode_kelas == kode_kelas:
                jawab = input("KRS dan nilai di kelas ini ikut terhapus. Lanjut? (y/n): ")

                if jawab.strip().lower() != "y":
                    print("Penghapusan dibatalkan.")
                    return

                for tabel in ("kelas_kuliah", "krs", "nilai"):
                    self.siakad.database.hapus(tabel, {"kode_kelas": kode_kelas})

                self.siakad.daftar_kelas.remove(kelas)
                self.siakad.muat_krs()
                self.siakad.muat_nilai()
                print("Kelas berhasil dihapus!")
                return

        print("Kelas tidak ditemukan!")

    def cari_bentrok(self, hari, waktu, ruangan, kecuali=None):
        for kelas in self.siakad.daftar_kelas:
            if kelas.kode_kelas != kecuali and kelas.bentrok_dengan(hari, waktu, ruangan):
                return kelas.kode_kelas

        return None

    def ubah_jadwal(self):

        print("\n=== UBAH JADWAL KELAS ===")

        kode_kelas = input_wajib("Kode kelas : ")

        for kelas in self.siakad.daftar_kelas:

            if kelas.kode_kelas == kode_kelas:

                hari = input_wajib("Hari baru : ")
                waktu = input_wajib("Waktu baru : ")
                ruangan = input_wajib("Ruangan baru : ")

                bentrok = self.cari_bentrok(hari, waktu, ruangan, kode_kelas)

                if bentrok:
                    print(f"Jadwal bentrok dengan kelas {bentrok}!")
                    return

                data = {"hari": hari, "waktu": waktu, "ruangan": ruangan}
                self.siakad.database.ubah("kelas_kuliah", data, {"kode_kelas": kode_kelas})
                kelas.hari = hari
                kelas.waktu = waktu
                kelas.ruangan = ruangan
                print("Jadwal berhasil diubah!")
                return

        print("Kelas tidak ditemukan!")

    def lihat_krs_per_matakuliah(self):
        print("\n=== DATA KRS BERDASARKAN MATA KULIAH ===")
        self.siakad.tampilkan_matakuliah()
        kode_mk = input("\nMasukkan kode mata kuliah: ")

        kelas_terkait = [k.kode_kelas for k in self.siakad.daftar_kelas if k.kode_mk == kode_mk]

        if len(kelas_terkait) == 0:
            print("Belum ada kelas untuk mata kuliah tersebut.")
            return

        ada_data = False
        for krs in self.siakad.daftar_krs:
            if krs.kode_kelas in kelas_terkait:
                ada_data = True
                nama_mhs = "Tidak ditemukan"
                for mhs in self.siakad.daftar_mahasiswa:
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

    def buat_laporan_akademik(self):
        print("\n========== LAPORAN AKADEMIK ==========")
        print(f"Total Mahasiswa   : {len(self.siakad.daftar_mahasiswa)}")
        print(f"Total Dosen       : {len(self.siakad.daftar_dosen)}")
        print(f"Total Mata Kuliah : {len(self.siakad.daftar_matakuliah)}")
        print(f"Total Kelas       : {len(self.siakad.daftar_kelas)}")
        print(f"Total KRS Tercatat: {len(self.siakad.daftar_krs)}")
        print(f"Total Data Nilai  : {len(self.siakad.daftar_nilai)}")

        if len(self.siakad.daftar_nilai) > 0:
            rata_rata = sum(n.hitung_nilai_akhir() for n in self.siakad.daftar_nilai) / len(self.siakad.daftar_nilai)
            print(f"Rata-rata Nilai   : {rata_rata:.2f}")
        else:
            print("Rata-rata Nilai   : Belum ada data nilai")

        self.tampilkan_rincian_kelas()
        print("======================================")

    def tampilkan_rincian_kelas(self):
        print("\n---------- Rincian per Kelas ----------")

        if len(self.siakad.daftar_kelas) == 0:
            print("Belum ada kelas kuliah.")
            return

        for kelas in self.siakad.daftar_kelas:
            nama_mk = next((mk.nama for mk in self.siakad.daftar_matakuliah if mk.kode == kelas.kode_mk), "Tidak ditemukan")
            nama_dosen = next((dsn["nama"] for dsn in self.siakad.daftar_dosen if dsn["nidn"] == kelas.nidn), "Tidak ditemukan")
            peserta = sum(1 for krs in self.siakad.daftar_krs if krs.kode_kelas == kelas.kode_kelas)
            nilai = [n.hitung_nilai_akhir() for n in self.siakad.daftar_nilai if n.kode_kelas == kelas.kode_kelas]
            rata_rata = f"{sum(nilai) / len(nilai):.2f}" if nilai else "Belum ada nilai"

            print(f"{kelas.kode_kelas} | {nama_mk} | {nama_dosen}")
            print(f"  Peserta : {peserta}/{kelas.kapasitas}")
            print(f"  Rata-rata Nilai : {rata_rata}")

class Dosen(Pengguna):

    def __init__(self, username, password, nama, siakad, nidn, prodi):
        super().__init__(username, password, nama, siakad)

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
        print("7. Ganti Password")
        print("0. Logout")

    def daftar_aksi(self):
        return {
            "1": self.profil,
            "2": self.jadwal_mengajar,
            "3": self.lihat_mahasiswa,
            "4": self.input_nilai,
            "5": self.ubah_nilai,
            "6": self.rekap_nilai,
            "7": self.ganti_password
        }

    def profil(self):
        print("\n=== PROFIL DOSEN ===")
        print("Nama  :", self.nama)
        print("NIDN  :", self.nidn)
        print("Prodi :", self.prodi)

    def jadwal_mengajar(self):
        print("\n=== JADWAL MENGAJAR ===")
        ada = False
        for kelas in self.siakad.daftar_kelas:
            if kelas.nidn == self.nidn:
                ada = True
                nama_mk = kelas.kode_mk
                for mk in self.siakad.daftar_matakuliah:
                    if mk.kode == kelas.kode_mk:
                        nama_mk = mk.nama
                        break
                print("----------------------")
                print("Kode Kelas  :", kelas.kode_kelas)
                print("Mata Kuliah :", nama_mk)
                print("Hari        :", kelas.hari)
                print("Waktu       :", kelas.waktu)
                print("Ruangan     :", kelas.ruangan)
        if not ada:
            print("Belum ada jadwal mengajar.")

    def lihat_mahasiswa(self):
        print("\n=== DAFTAR MAHASISWA PADA KELAS YANG DIAMPU ===")
        kelas_diampu = [k.kode_kelas for k in self.siakad.daftar_kelas if k.nidn == self.nidn]
        if not kelas_diampu:
            print("Anda belum mengampu kelas apa pun.")
            return

        ada = False
        for krs in self.siakad.daftar_krs:
            if krs.kode_kelas in kelas_diampu:
                ada = True
                nama_mhs = "Tidak ditemukan"
                for mhs in self.siakad.daftar_mahasiswa:
                    if mhs["nim"] == krs.nim:
                        nama_mhs = mhs["nama"]
                        break
                print("----------------------")
                print("Kode Kelas :", krs.kode_kelas)
                print("NIM        :", krs.nim)
                print("Nama       :", nama_mhs)
        if not ada:
            print("Belum ada mahasiswa yang mengambil kelas Anda.")

    def input_nilai(self):
        print("\n=== INPUT NILAI MAHASISWA ===")
        kode_kelas = input("Masukkan kode kelas yang diampu: ")

        kelas_valid = any(k.kode_kelas == kode_kelas and k.nidn == self.nidn for k in self.siakad.daftar_kelas)
        if not kelas_valid:
            print("Kelas tidak ditemukan atau bukan kelas yang Anda ampu!")
            return

        nim = input("Masukkan NIM mahasiswa: ")
        krs_valid = any(krs.nim == nim and krs.kode_kelas == kode_kelas for krs in self.siakad.daftar_krs)
        if not krs_valid:
            print("Mahasiswa tidak terdaftar di kelas ini!")
            return

        for n in self.siakad.daftar_nilai:
            if n.nim == nim and n.kode_kelas == kode_kelas:
                print("Nilai mahasiswa ini sudah ada! Silakan gunakan menu Ubah Nilai.")
                return

        kehadiran = input_angka_nilai("Nilai Kehadiran")
        tugas = input_angka_nilai("Nilai Tugas")
        uts = input_angka_nilai("Nilai UTS")
        uas = input_angka_nilai("Nilai UAS")

        nilai_baru = Nilai(nim, kode_kelas, kehadiran, tugas, uts, uas)
        self.siakad.database.tambah("nilai", vars(nilai_baru))
        self.siakad.daftar_nilai.append(nilai_baru)
        print("Data nilai berhasil disimpan!")
        print(f"Nilai berhasil disimpan! Nilai Akhir: {nilai_baru.hitung_nilai_akhir():.2f} ({nilai_baru.konversi_huruf()})")

    def ubah_nilai(self):
        print("\n=== UBAH NILAI MAHASISWA ===")
        kode_kelas = input("Masukkan kode kelas yang diampu: ")

        kelas_valid = any(k.kode_kelas == kode_kelas and k.nidn == self.nidn for k in self.siakad.daftar_kelas)
        if not kelas_valid:
            print("Kelas tidak ditemukan atau bukan kelas yang Anda ampu!")
            return

        nim = input("Masukkan NIM mahasiswa: ")
        for n in self.siakad.daftar_nilai:
            if n.nim == nim and n.kode_kelas == kode_kelas:
                print("Data nilai ditemukan! Masukkan nilai baru:")
                n.kehadiran = input_angka_nilai("Nilai Kehadiran")
                n.tugas = input_angka_nilai("Nilai Tugas")
                n.uts = input_angka_nilai("Nilai UTS")
                n.uas = input_angka_nilai("Nilai UAS")
                self.siakad.database.ubah("nilai", vars(n), {"nim": nim, "kode_kelas": kode_kelas})
                print("Data nilai berhasil disimpan!")
                print(f"Nilai berhasil diubah! Nilai Akhir: {n.hitung_nilai_akhir():.2f} ({n.konversi_huruf()})")
                return

        print("Data nilai belum ditemukan untuk mahasiswa tersebut.")

    def rekap_nilai(self):
        print("\n=== REKAP NILAI PERKULIAHAN ===")
        kelas_diampu = [k.kode_kelas for k in self.siakad.daftar_kelas if k.nidn == self.nidn]
        ada = False
        for n in self.siakad.daftar_nilai:
            if n.kode_kelas in kelas_diampu:
                ada = True
                nama_mhs = "Tidak ditemukan"
                for mhs in self.siakad.daftar_mahasiswa:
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

class Mahasiswa(Pengguna):

    def __init__(self, username, password, nama,
                 siakad, nim, prodi, angkatan):

        super().__init__(username, password, nama, siakad)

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
        print("8. Ganti Password")
        print("0. Logout")

    def daftar_aksi(self):
        return {
            "1": self.profil,
            "2": self.lihat_mata_kuliah,
            "3": self.isi_krs,
            "4": self.lihat_krs,
            "5": self.jadwal,
            "6": self.lihat_nilai,
            "7": self.transkrip,
            "8": self.ganti_password
        }

    def profil(self):
        print("\n=== PROFIL MAHASISWA ===")
        print("NIM      :", self.nim)
        print("Nama     :", self.nama)
        print("Prodi    :", self.prodi)
        print("Angkatan :", self.angkatan)

    def lihat_mata_kuliah(self):
        self.siakad.tampilkan_matakuliah()
        self.siakad.tampilkan_kelas()

    def isi_krs(self):

        print("\n=== PENGISIAN KRS ===")

        self.siakad.tampilkan_kelas()

        kode_kelas = input("\nMasukkan kode kelas: ")

        kelas_ditemukan = None

        for kelas in self.siakad.daftar_kelas:
            if kelas.kode_kelas == kode_kelas:
                kelas_ditemukan = kelas
                break

        if kelas_ditemukan is None:
            print("Kelas tidak ditemukan!")
            return

        pesan = KRS.validasi(self.nim, kelas_ditemukan, self.siakad.daftar_krs, self.siakad.daftar_kelas)

        if pesan:
            print(pesan)
            return

        semester = input_wajib("Masukkan semester: ")

        data_krs = KRS(
            self.nim,
            kode_kelas,
            semester
        )

        self.siakad.database.tambah("krs", vars(data_krs))
        self.siakad.daftar_krs.append(data_krs)
        print("Data KRS berhasil disimpan!")
        print("KRS berhasil ditambahkan!")

    def lihat_krs(self):

        print("\n=== KRS SAYA ===")

        total_sks = 0
        ada_krs = False

        for krs in self.siakad.daftar_krs:

            if krs.nim == self.nim:

                ada_krs = True

                for kelas in self.siakad.daftar_kelas:

                    if kelas.kode_kelas == krs.kode_kelas:

                        for mk in self.siakad.daftar_matakuliah:

                            if mk.kode == kelas.kode_mk:

                                print("--------------------")
                                print("Mata Kuliah :", mk.nama)
                                print("Kode Kelas  :", kelas.kode_kelas)
                                print("SKS         :", mk.sks)
                                print("Semester    :", krs.semester)

                                total_sks += mk.sks

        if not ada_krs:
            print("Kamu belum mengambil mata kuliah.")

        print("--------------------")
        print("Total SKS:", total_sks)

    def jadwal(self):

        print("\n=== JADWAL PERKULIAHAN ===")

        ada_jadwal = False

        for krs in self.siakad.daftar_krs:

            if krs.nim == self.nim:

                for kelas in self.siakad.daftar_kelas:

                    if kelas.kode_kelas == krs.kode_kelas:

                        ada_jadwal = True

                        nama_mk = "Tidak ditemukan"

                        for mk in self.siakad.daftar_matakuliah:

                            if mk.kode == kelas.kode_mk:
                                nama_mk = mk.nama

                        print("----------------------")
                        print("Mata Kuliah :", nama_mk)
                        print("Hari        :", kelas.hari)
                        print("Waktu       :", kelas.waktu)
                        print("Ruangan     :", kelas.ruangan)

        if not ada_jadwal:
            print("Belum ada jadwal perkuliahan.")

    def lihat_nilai(self):
        print("\n=== NILAI MATA KULIAH ===")
        ada_nilai = False

        for n in self.siakad.daftar_nilai:
            if n.nim == self.nim:
                ada_nilai = True
                nama_mk = "Tidak ditemukan"
                for kelas in self.siakad.daftar_kelas:
                    if kelas.kode_kelas == n.kode_kelas:
                        for mk in self.siakad.daftar_matakuliah:
                            if mk.kode == kelas.kode_mk:
                                nama_mk = mk.nama
                                break
                        break

                print("----------------------")
                print("Mata Kuliah :", nama_mk)
                print("Kode Kelas  :", n.kode_kelas)
                print(f"Nilai Akhir : {n.hitung_nilai_akhir():.2f}")
                print("Huruf       :", n.konversi_huruf())

        if not ada_nilai:
            print("Belum ada nilai yang diinput oleh dosen.")

    def transkrip(self):
        print("\n=== TRANSKRIP NILAI & IPK ===")
        total_sks = 0
        total_bobot = 0.0
        ada_nilai = False

        for n in self.siakad.daftar_nilai:
            if n.nim == self.nim:
                ada_nilai = True
                nama_mk = "Tidak ditemukan"
                sks = 0
                for kelas in self.siakad.daftar_kelas:
                    if kelas.kode_kelas == n.kode_kelas:
                        for mk in self.siakad.daftar_matakuliah:
                            if mk.kode == kelas.kode_mk:
                                nama_mk = mk.nama
                                sks = mk.sks
                                break
                        break

                huruf = n.konversi_huruf()
                bobot = Nilai.konversi_bobot(huruf)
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

    def bentrok_dengan(self, hari, waktu, ruangan):
        lama = (self.hari.lower(), self.waktu.lower(), self.ruangan.lower())
        return lama == (hari.lower(), waktu.lower(), ruangan.lower())

class KRS:

    def __init__(self, nim, kode_kelas, semester):
        self.nim = nim
        self.kode_kelas = kode_kelas
        self.semester = semester

    @staticmethod
    def validasi(nim, kelas_dipilih, daftar_krs, daftar_kelas):
        peserta = [krs for krs in daftar_krs if krs.kode_kelas == kelas_dipilih.kode_kelas]

        if len(peserta) >= kelas_dipilih.kapasitas:
            return "Kelas sudah penuh!"

        if any(krs.nim == nim for krs in peserta):
            return "Kelas sudah masuk KRS!"

        kelas_diambil = [krs.kode_kelas for krs in daftar_krs if krs.nim == nim]

        for kelas in daftar_kelas:
            if kelas.kode_kelas in kelas_diambil and kelas.kode_mk == kelas_dipilih.kode_mk:
                return "Mata kuliah ini sudah kamu ambil di kelas lain!"

        return None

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

    @staticmethod
    def konversi_bobot(huruf):
        bobot = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "E": 0.0}
        return bobot.get(huruf, 0.0)

class PenyimpananDatabase:

    SKEMA = [
        "CREATE TABLE IF NOT EXISTS mahasiswa (nim TEXT PRIMARY KEY, nama TEXT, prodi TEXT, angkatan INTEGER)",
        "CREATE TABLE IF NOT EXISTS dosen (nidn TEXT PRIMARY KEY, nama TEXT, prodi TEXT)",
        "CREATE TABLE IF NOT EXISTS mata_kuliah (kode TEXT PRIMARY KEY, nama TEXT, sks INTEGER)",
        "CREATE TABLE IF NOT EXISTS kelas_kuliah (kode_kelas TEXT PRIMARY KEY, kode_mk TEXT, nidn TEXT, hari TEXT, waktu TEXT, ruangan TEXT, kapasitas INTEGER)",
        "CREATE TABLE IF NOT EXISTS krs (nim TEXT, kode_kelas TEXT, semester TEXT, PRIMARY KEY (nim, kode_kelas))",
        "CREATE TABLE IF NOT EXISTS nilai (nim TEXT, kode_kelas TEXT, kehadiran REAL, tugas REAL, uts REAL, uas REAL, PRIMARY KEY (nim, kode_kelas))",
        "CREATE TABLE IF NOT EXISTS pengguna (username TEXT PRIMARY KEY, password TEXT, peran TEXT, nomor TEXT)"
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

    def cari(self, tabel, kunci):
        syarat = " AND ".join(f"{kolom} = ?" for kolom in kunci)
        return self.jalankan(
            f"SELECT * FROM {tabel} WHERE {syarat}",
            list(kunci.values())
        )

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

class SIAKAD:

    DATA_AWAL_MAHASISWA = [
        {
            "nim": "251001",
            "nama": "Mirai",
            "prodi": "Teknik Informatika",
            "angkatan": 2025
        }
    ]

    DATA_AWAL_DOSEN = [
        {
            "nidn": "123456",
            "nama": "Pak Budi",
            "prodi": "Teknik Informatika"
        }
    ]

    def __init__(self, database):
        self.database = database
        self.daftar_mahasiswa = []
        self.daftar_dosen = []
        self.daftar_matakuliah = []
        self.daftar_kelas = []
        self.daftar_krs = []
        self.daftar_nilai = []

    def siapkan(self):
        self.database.siapkan({
            "mahasiswa": baca_json("mahasiswa.json", self.DATA_AWAL_MAHASISWA),
            "dosen": baca_json("dosen.json", self.DATA_AWAL_DOSEN),
            "mata_kuliah": baca_json("matakuliah.json", []),
            "kelas_kuliah": baca_json("kelas.json", []),
            "krs": baca_json("krs.json", []),
            "nilai": baca_json("nilai.json", [])
        })

    def siapkan_akun(self):
        self.database.jalankan("INSERT OR IGNORE INTO pengguna VALUES ('admin01', 'admin123', 'admin', NULL)")
        self.database.jalankan("INSERT OR IGNORE INTO pengguna SELECT 'dosen01', 'dosen123', 'dosen', nidn FROM dosen WHERE nidn = '123456'")
        self.database.jalankan("INSERT OR IGNORE INTO pengguna SELECT 'mhs01', 'mhs123', 'mahasiswa', nim FROM mahasiswa WHERE nim = '251001'")
        self.database.jalankan("INSERT OR IGNORE INTO pengguna SELECT nidn, 'dosen123', 'dosen', nidn FROM dosen")
        self.database.jalankan("INSERT OR IGNORE INTO pengguna SELECT nim, 'mhs123', 'mahasiswa', nim FROM mahasiswa")

    def muat_data(self):
        self.daftar_mahasiswa = self.database.baca("mahasiswa")
        self.daftar_dosen = self.database.baca("dosen")
        self.daftar_matakuliah = [MataKuliah(**data) for data in self.database.baca("mata_kuliah")]
        self.daftar_kelas = [KelasKuliah(**data) for data in self.database.baca("kelas_kuliah")]
        self.muat_krs()
        self.muat_nilai()

    def muat_krs(self):
        self.daftar_krs = [KRS(**data) for data in self.database.baca("krs")]

    def muat_nilai(self):
        self.daftar_nilai = [Nilai(**data) for data in self.database.baca("nilai")]

    def tampilkan_matakuliah(self):

        print("\n=== DAFTAR MATA KULIAH ===")

        if len(self.daftar_matakuliah) == 0:
            print("Belum ada mata kuliah.")
            return

        for mk in self.daftar_matakuliah:

            print("----------------------")
            print("Kode :", mk.kode)
            print("Nama :", mk.nama)
            print("SKS  :", mk.sks)

    def tampilkan_kelas(self):

        print("\n=== DAFTAR KELAS KULIAH ===")

        if len(self.daftar_kelas) == 0:
            print("Belum ada kelas kuliah.")
            return

        for kelas in self.daftar_kelas:

            print("----------------------")
            print("Kode kelas :", kelas.kode_kelas)
            print("Kode MK    :", kelas.kode_mk)
            print("NIDN dosen :", kelas.nidn)
            print("Hari       :", kelas.hari)
            print("Waktu      :", kelas.waktu)
            print("Ruangan    :", kelas.ruangan)
            print("Kapasitas  :", kelas.kapasitas)

    def buat_pengguna(self, akun):
        username = akun["username"]
        password = akun["password"]

        if akun["peran"] == "admin":
            return Admin(username, password, "Admin Akademik", self)

        if akun["peran"] == "dosen":
            for dsn in self.daftar_dosen:
                if dsn["nidn"] == akun["nomor"]:
                    return Dosen(username, password, dsn["nama"], self, dsn["nidn"], dsn["prodi"])

        if akun["peran"] == "mahasiswa":
            for mhs in self.daftar_mahasiswa:
                if mhs["nim"] == akun["nomor"]:
                    return Mahasiswa(username, password, mhs["nama"], self, mhs["nim"], mhs["prodi"], mhs["angkatan"])

        return None

    def tampilkan_menu_awal(self):
        print("\n================================")
        print("       LOGIN MINI SIAKAD")
        print("================================")
        print("1. Login")
        print("0. Keluar")

    def proses_login(self):

        username = input("Username : ")
        password = input("Password : ")

        for akun in self.database.cari("pengguna", {"username": username, "password": password}):

            pengguna = self.buat_pengguna(akun)

            if pengguna is not None:

                pengguna.login()

                return pengguna

        print("\nUsername atau password salah!")

        return None

    def jalankan(self):
        self.siapkan()
        self.siapkan_akun()
        self.muat_data()
        gagal = 0

        while True:
            try:
                self.tampilkan_menu_awal()
                pilihan = input("Pilih menu: ")

                if pilihan == "0":
                    print("Terima kasih sudah menggunakan Mini SIAKAD.")
                    break

                if pilihan != "1":
                    print("Pilihan tidak valid!")
                    continue

                pengguna = self.proses_login()
                if pengguna is not None:
                    gagal = 0
                    pengguna.jalankan()
                    pengguna.logout()
                else:
                    gagal += 1

                    if gagal >= 3:
                        print("Sudah 3x salah. Program ditutup.")
                        break

                    print(f"Silakan coba login kembali. Sisa percobaan: {3 - gagal}")
            except KeyboardInterrupt:
                print("\nProgram dihentikan oleh pengguna.")
                break
            except Exception as e:
                print(f"\nTerjadi kesalahan: {e}. Program kembali ke menu login.")

if __name__ == "__main__":
    os.makedirs(FOLDER_DATA, exist_ok=True)
    SIAKAD(PenyimpananDatabase(os.path.join(FOLDER_DATA, "siakad.db"))).jalankan()
