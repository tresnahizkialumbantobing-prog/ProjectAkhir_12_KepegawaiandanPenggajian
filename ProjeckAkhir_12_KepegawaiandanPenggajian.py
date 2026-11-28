pegawai = []

absensi = {}

penggajian = {}

id_terpakai = set()


batas_absen = 3
potongan_sakit = 25000
potongan_izin = 50000
potongan_alpa = 100000
denda_tambahan = 50000


def garis():
    for i in range(55):
        print("=", end="")
    print()


def input_angka(pesan, minimal, maksimal):
    while True:
        try:
            angka = int(input(pesan))

            if angka >= minimal and angka <= maksimal:
                return angka
            else:
                print("Input harus antara", minimal, "sampai", maksimal)

        except ValueError:
            print("Input harus berupa angka!")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks != "":
            return teks
        else:
            print("Input tidak boleh kosong!")


def cari_pegawai(id_cari):
    for i in range(len(pegawai)):
        if pegawai[i]["id"] == id_cari:
            return i

    return -1

def tampilkan_id_pegawai():

    print("DAFTAR ID PEGAWAI")
    garis()

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
    else:
        for p in pegawai:
            print(p["id"], "-", p["nama"], "(", p["status"], ")")

    garis()

def input_periode():
    print("\nPILIH PERIODE")

    bulan = input_angka("Masukkan bulan (1-12): ", 1, 12)
    tahun = input_angka("Masukkan tahun: ", 2000, 2100)

    periode = (bulan, tahun)

    return periode


def nama_bulan(bulan):
    daftar_bulan = (
        "Januari", "Februari", "Maret", "April",
        "Mei", "Juni", "Juli", "Agustus",
        "September", "Oktober", "November", "Desember"
    )

    return daftar_bulan[bulan - 1]



def tambah_pegawai():
    garis()
    print("TAMBAH DATA PEGAWAI")
    garis()
    tampilkan_id_pegawai()
    id_baru = input_teks("ID Pegawai: ")

    if id_baru in id_terpakai:
        print("ID pegawai sudah digunakan!")
        return

    nama = input_teks("Nama Pegawai: ")
    jabatan = input_teks("Jabatan: ")
    departemen = input_teks("Departemen: ")
    gaji = input_angka("Gaji Pokok: Rp", 1, 1000000000)

    data = {
        "id": id_baru,
        "nama": nama,
        "jabatan": jabatan,
        "departemen": departemen,
        "gaji": gaji,
        "status": "Aktif"
    }

    pegawai.append(data)
    id_terpakai.add(id_baru)

    print("\nData pegawai berhasil ditambahkan!")


def tampil_pegawai():
    garis()
    print("DAFTAR DATA PEGAWAI")
   

    tampilkan_id_pegawai()
    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return

    for p in pegawai:
        print("ID         :", p["id"])
        print("Nama       :", p["nama"])
        print("Jabatan    :", p["jabatan"])
        print("Departemen :", p["departemen"])
        print("Gaji Pokok : Rp", format(p["gaji"], ","))
        print("Status     :", p["status"])
        garis()


def cari_data_pegawai():
    garis()
    print("CARI DATA PEGAWAI")


    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
    else:
        p = pegawai[posisi]

        print("ID         :", p["id"])
        print("Nama       :", p["nama"])
        print("Jabatan    :", p["jabatan"])
        print("Departemen :", p["departemen"])
        print("Gaji Pokok : Rp", format(p["gaji"], ","))
        print("Status     :", p["status"])


def ubah_pegawai():
    garis()
    print("UBAH DATA PEGAWAI")
    garis()

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
        return

    print("\nData saat ini:")
    p = pegawai[posisi]

    print("Nama       :", p["nama"])
    print("Jabatan    :", p["jabatan"])
    print("Departemen :", p["departemen"])
    print("Gaji       : Rp", format(p["gaji"], ","))

    print("\nMasukkan data baru:")

    pegawai[posisi]["nama"] = input_teks("Nama baru: ")
    pegawai[posisi]["jabatan"] = input_teks("Jabatan baru: ")
    pegawai[posisi]["departemen"] = input_teks("Departemen baru: ")
    pegawai[posisi]["gaji"] = input_angka(
        "Gaji baru: Rp", 1, 1000000000
    )

    print("\nData berhasil diperbarui!")


def hapus_pegawai():
    garis()
    print("HAPUS DATA PEGAWAI")

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
        return

    print("Nama:", pegawai[posisi]["nama"])

    konfirmasi = input("Yakin ingin menghapus? (y/n): ").lower()

    if konfirmasi == "y":
        id_hapus = pegawai[posisi]["id"]

        pegawai.pop(posisi)
        id_terpakai.discard(id_hapus)

        for kunci in list(absensi.keys()):
            if kunci[0] == id_hapus:
                del absensi[kunci]

        for kunci in list(penggajian.keys()):
            if kunci[0] == id_hapus:
                del penggajian[kunci]

        print("Data pegawai berhasil dihapus!")

    elif konfirmasi == "n":
        print("Penghapusan dibatalkan.")

    else:
        print("Pilihan tidak valid. Penghapusan dibatalkan.")


def ubah_status_pegawai():
    garis()
    print("AKTIFKAN / NONAKTIFKAN PEGAWAI")

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
        return

    print("Nama:", pegawai[posisi]["nama"])
    print("Status:", pegawai[posisi]["status"])

    print("1. Aktifkan")
    print("2. Nonaktifkan")

    pilihan = input_angka("Pilih: ", 1, 2)

    if pilihan == 1:
        pegawai[posisi]["status"] = "Aktif"
        print("Pegawai berhasil diaktifkan!")

    else:
        pegawai[posisi]["status"] = "Nonaktif"
        print("Pegawai berhasil dinonaktifkan!")


def menu_pegawai():
    while True:
        garis()
        print("MENU DATA PEGAWAI")
        garis()

        print("1. Tambah Pegawai")
        print("2. Tampilkan Pegawai")
        print("3. Cari Pegawai")
        print("4. Ubah Pegawai")
        print("5. Hapus Pegawai")
        print("6. Aktifkan / Nonaktifkan Pegawai")
        print("0. Kembali")

        pilihan = input_angka("Pilih menu: ", 0, 6)

        if pilihan == 1:
            tambah_pegawai()
        elif pilihan == 2:
            tampil_pegawai()
        elif pilihan == 3:
            cari_data_pegawai()
        elif pilihan == 4:
            ubah_pegawai()
        elif pilihan == 5:
            hapus_pegawai()
        elif pilihan == 6:
            ubah_status_pegawai()
        else:
            break


def input_absensi():
    garis()
    print("INPUT DATA ABSENSI")

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
        return

    if pegawai[posisi]["status"] != "Aktif":
        print("Pegawai nonaktif tidak dapat diinput absensinya!")
        return

    periode = input_periode()

    kunci = (id_cari, periode[0], periode[1])

    if kunci in absensi:
        print("Data absensi periode ini sudah ada.")
        konfirmasi = input("Ingin memperbarui? (y/n): ").lower()

        if konfirmasi != "y":
            return

    print("\nPegawai:", pegawai[posisi]["nama"])
    print("Periode:", nama_bulan(periode[0]), periode[1])

    hadir = input_angka("Jumlah hadir: ", 0, 31)
    sakit = input_angka("Jumlah sakit: ", 0, 31)
    izin = input_angka("Jumlah izin: ", 0, 31)
    alpa = input_angka("Jumlah alpa: ", 0, 31)

    total = hadir + sakit + izin + alpa

    if total > 31:
        print("Total hari tidak boleh lebih dari 31!")
        return

    if total == 0:
        print("Data absensi tidak boleh kosong!")
        return

    data = {
        "hadir": hadir,
        "sakit": sakit,
        "izin": izin,
        "alpa": alpa
    }

    absensi[kunci] = data

    print("\nData absensi berhasil disimpan!")


def tampil_absensi():
    garis()
    print("DATA ABSENSI PEGAWAI")
    garis()

    if len(absensi) == 0:
        print("Belum ada data absensi.")
        return

    periode = input_periode()

    ditemukan = False

    for kunci in absensi:
        if kunci[1] == periode[0] and kunci[2] == periode[1]:

            id_cari = kunci[0]
            posisi = cari_pegawai(id_cari)

            if posisi != -1:
                nama = pegawai[posisi]["nama"]
            else:
                nama = "Data pegawai tidak ditemukan"

            data = absensi[kunci]

            print("\nID Pegawai :", id_cari)
            print("Nama       :", nama)
            print("Hadir      :", data["hadir"])
            print("Sakit      :", data["sakit"])
            print("Izin       :", data["izin"])
            print("Alpa       :", data["alpa"])

            garis()
            ditemukan = True

    if ditemukan == False:
        print("Tidak ada absensi pada periode tersebut.")


def menu_absensi():
    while True:
        garis()
        print("MENU ABSENSI")
        garis()

        print("1. Input / Perbarui Absensi")
        print("2. Tampilkan Absensi")
        print("0. Kembali")

        pilihan = input_angka("Pilih menu: ", 0, 2)

        if pilihan == 1:
            input_absensi()
        elif pilihan == 2:
            tampil_absensi()
        else:
            break


def hitung_gaji():
    garis()
    print("PROSES PENGGAJIAN")
    garis()

    periode = input_periode()
    jumlah_diproses = 0

    for p in pegawai:

        if p["status"] == "Aktif":

            id_cari = p["id"]
            kunci = (id_cari, periode[0], periode[1])

            if kunci in absensi:

                data = absensi[kunci]

                total_tidak_hadir = (
                    data["sakit"] + data["izin"] + data["alpa"]
                )

                potongan = (
                    data["sakit"] * potongan_sakit
                    + data["izin"] * potongan_izin
                    + data["alpa"] * potongan_alpa
                )

                if total_tidak_hadir > batas_absen:
                    kelebihan = total_tidak_hadir - batas_absen
                    denda = kelebihan * denda_tambahan
                else:
                    denda = 0

                gaji_bersih = p["gaji"] - potongan - denda

                if gaji_bersih < 0:
                    gaji_bersih = 0

                if kunci in penggajian:
                    print(
                        "\nGaji", p["nama"],
                        "sudah pernah diproses."
                    )
                    continue

                hasil = {
                    "nama": p["nama"],
                    "jabatan": p["jabatan"],
                    "gaji_pokok": p["gaji"],
                    "potongan": potongan,
                    "denda": denda,
                    "gaji_bersih": gaji_bersih,
                    "status": "Belum Dibayar"
                }

                penggajian[kunci] = hasil

                jumlah_diproses += 1

                print("\nNama Pegawai :", p["nama"])
                print("Gaji Pokok   : Rp", format(p["gaji"], ","))
                print("Total Hadir  :", data["hadir"])
                print("Sakit        :", data["sakit"])
                print("Izin         :", data["izin"])
                print("Alpa         :", data["alpa"])
                print("Potongan     : Rp", format(potongan, ","))
                print("Denda        : Rp", format(denda, ","))
                print("Gaji Bersih  : Rp", format(gaji_bersih, ","))
                print("Status       : BELUM DIBAYAR")
                garis()

    if jumlah_diproses == 0:
        print("Tidak ada gaji baru yang dapat diproses.")
        print("Pastikan pegawai aktif dan absensi sudah diinput.")
    else:
        print("Jumlah gaji berhasil diproses:", jumlah_diproses)


def tampil_penggajian():
    garis()
    print("RIWAYAT PENGGAJIAN")
    garis()

    if len(penggajian) == 0:
        print("Belum ada data penggajian.")
        return

    periode = input_periode()
    ditemukan = False

    for kunci in penggajian:

        if kunci[1] == periode[0] and kunci[2] == periode[1]:

            data = penggajian[kunci]

            print("\nID Pegawai  :", kunci[0])
            print("Nama        :", data["nama"])
            print("Jabatan     :", data["jabatan"])
            print("Gaji Pokok  : Rp", format(data["gaji_pokok"], ","))
            print("Potongan    : Rp", format(data["potongan"], ","))
            print("Denda       : Rp", format(data["denda"], ","))
            print("Gaji Bersih : Rp", format(data["gaji_bersih"], ","))
            print("Status      :", data["status"])

            garis()
            ditemukan = True

    if ditemukan == False:
        print("Belum ada penggajian pada periode tersebut.")


def cari_gaji_id():
    garis()
    print("CARI DATA GAJI BERDASARKAN ID")
    garis()

    tampilkan_id_pegawai()

    id_cari = input_teks("Masukkan ID pegawai: ")

    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
        return

    ditemukan = False

    print("\nNama Pegawai:", pegawai[posisi]["nama"])
    garis()

    for kunci in penggajian:

        if kunci[0] == id_cari:

            data = penggajian[kunci]

            print("ID Pegawai  :", id_cari)
            print("Nama        :", data["nama"])
            print("Jabatan     :", data["jabatan"])
            print("Periode     :", nama_bulan(kunci[1]), kunci[2])
            print("Gaji Pokok  : Rp", format(data["gaji_pokok"], ","))
            print("Potongan    : Rp", format(data["potongan"], ","))
            print("Denda       : Rp", format(data["denda"], ","))
            print("Gaji Bersih : Rp", format(data["gaji_bersih"], ","))
            print("Status      :", data["status"])

            garis()
            ditemukan = True

    if ditemukan == False:
        print("Pegawai belum memiliki riwayat penggajian.")


def ubah_status_pembayaran():
    garis()
    print("PEMBAYARAN GAJI")

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    periode = input_periode()

    kunci = (id_cari, periode[0], periode[1])

    if kunci not in penggajian:
        print("Data penggajian tidak ditemukan!")
        return

    data = penggajian[kunci]

    print("\nNama:", data["nama"])
    print("Periode:", nama_bulan(periode[0]), periode[1])
    print("Gaji bersih: Rp", format(data["gaji_bersih"], ","))
    print("Status:", data["status"])

    print("\n1. Tandai Sudah Dibayar")
    print("2. Tandai Belum Dibayar")

    pilihan = input_angka("Pilih: ", 1, 2)

    if pilihan == 1:
        data["status"] = "Sudah Dibayar"
        print("Status pembayaran berhasil diperbarui!")

    else:
        data["status"] = "Belum Dibayar"
        print("Status pembayaran dikembalikan.")



def menu_penggajian():
    while True:
        garis()
        print("MENU PENGGAJIAN")
        garis()

        print("1. Proses Penggajian")
        print("2. Lihat Riwayat Penggajian")
        print("3. Cari Gaji Berdasarkan ID")
        print("4. Ubah Status Pembayaran")
        print("0. Kembali")

        pilihan = input_angka("Pilih menu: ", 0, 4)

        if pilihan == 1:
            hitung_gaji()

        elif pilihan == 2:
            tampil_penggajian()

        elif pilihan == 3:
            cari_gaji_id()

        elif pilihan == 4:
            ubah_status_pembayaran()

        else:
            break


def menu_pengaturan():
    global batas_absen
    global potongan_sakit
    global potongan_izin
    global potongan_alpa
    global denda_tambahan

    while True:
        garis()
        print("PENGATURAN PENGGAJIAN")
        garis()

        print("1. Ubah Batas Ketidakhadiran")
        print("2. Ubah Potongan Sakit")
        print("3. Ubah Potongan Izin")
        print("4. Ubah Potongan Alpa")
        print("5. Ubah Denda Tambahan")
        print("6. Lihat Pengaturan")
        print("0. Kembali")

        pilihan = input_angka("Pilih menu: ", 0, 6)

        if pilihan == 1:
            batas_absen = input_angka(
                "Batas tidak hadir: ", 0, 31
            )

        elif pilihan == 2:
            potongan_sakit = input_angka(
                "Potongan sakit: Rp", 0, 100000000
            )

        elif pilihan == 3:
            potongan_izin = input_angka(
                "Potongan izin: Rp", 0, 100000000
            )

        elif pilihan == 4:
            potongan_alpa = input_angka(
                "Potongan alpa: Rp", 0, 100000000
            )

        elif pilihan == 5:
            denda_tambahan = input_angka(
                "Denda tambahan: Rp", 0, 100000000
            )

        elif pilihan == 6:
            print("\nBATAS ABSEN :", batas_absen, "hari")
            print("SAKIT       : Rp", format(potongan_sakit, ","))
            print("IZIN        : Rp", format(potongan_izin, ","))
            print("ALPA        : Rp", format(potongan_alpa, ","))
            print("DENDA       : Rp", format(denda_tambahan, ","))

        else:
            break

        if pilihan != 0:
            print("Pengaturan berhasil diperbarui!")


def laporan_pegawai():
    garis()
    print("LAPORAN PEGAWAI")
    garis()

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return

    aktif = 0
    nonaktif = 0

    for p in pegawai:
        if p["status"] == "Aktif":
            aktif += 1
        else:
            nonaktif += 1

    print("Total Pegawai  :", len(pegawai))
    print("Pegawai Aktif  :", aktif)
    print("Pegawai Nonaktif:", nonaktif)

    print("\nDAFTAR PEGAWAI")

    for p in pegawai:
        print(p["id"], "-", p["nama"], "-", p["status"])


def laporan_absensi():
    garis()
    print("LAPORAN ABSENSI BULANAN")
    garis()

    periode = input_periode()

    total_hadir = 0
    total_sakit = 0
    total_izin = 0
    total_alpa = 0

    for kunci in absensi:
        if kunci[1] == periode[0] and kunci[2] == periode[1]:

            data = absensi[kunci]

            total_hadir += data["hadir"]
            total_sakit += data["sakit"]
            total_izin += data["izin"]
            total_alpa += data["alpa"]

    print("\nPeriode:", nama_bulan(periode[0]), periode[1])
    print("Total Hadir :", total_hadir)
    print("Total Sakit :", total_sakit)
    print("Total Izin  :", total_izin)
    print("Total Alpa  :", total_alpa)


def laporan_pembayaran():
    garis()
    print("LAPORAN STATUS PEMBAYARAN")
    garis()

    periode = input_periode()

    sudah = 0
    belum = 0

    for kunci in penggajian:

        if kunci[1] == periode[0] and kunci[2] == periode[1]:

            data = penggajian[kunci]

            if data["status"] == "Sudah Dibayar":
                sudah += 1
            else:
                belum += 1

            print(
                kunci[0], "-", data["nama"],
                "-", data["status"]
            )

    print("\nTotal Sudah Dibayar :", sudah)
    print("Total Belum Dibayar :", belum)


def menu_laporan():
    while True:
        garis()
        print("MENU LAPORAN")
        garis()

        print("1. Laporan Pegawai")
        print("2. Laporan Absensi")
        print("3. Laporan Status Pembayaran")
        print("0. Kembali")

        pilihan = input_angka("Pilih menu: ", 0, 3)

        if pilihan == 1:
            laporan_pegawai()
        elif pilihan == 2:
            laporan_absensi()
        elif pilihan == 3:
            laporan_pembayaran()
        else:
            break


def program_utama():
    while True:
        garis()
        print("SISTEM INFORMASI KEPEGAWAIAN")
        print("DAN PENGGAJIAN")
        garis()

        print("1. Data Pegawai")
        print("2. Data Absensi")
        print("3. Penggajian")
        print("4. Pengaturan Penggajian")
        print("5. Laporan")
        print("0. Keluar")

        pilihan = input_angka("Pilih menu utama: ", 0, 5)

        if pilihan == 1:
            menu_pegawai()

        elif pilihan == 2:
            menu_absensi()

        elif pilihan == 3:
            menu_penggajian()

        elif pilihan == 4:
            menu_pengaturan()

        elif pilihan == 5:
            menu_laporan()

        elif pilihan == 0:
            print("\nTerima kasih telah menggunakan!")
            break


program_utama()
