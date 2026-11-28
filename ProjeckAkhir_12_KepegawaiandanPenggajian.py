pegawai = []
absensi = {}
penggajian = {}
id_terpakai = set()

batas_absen = 3
potongan_sakit = 25000
potongan_izin = 50000
potongan_alpa = 100000
denda_tambahan = 50000

daftar_bulan = {
    "Januari": 31,
    "Februari": 28,
    "Maret": 31,
    "April": 30,
    "Mei": 31,
    "Juni": 30,
    "Juli": 31,
    "Agustus": 31,
    "September": 30,
    "Oktober": 31,
    "November": 30,
    "Desember": 31
}


def garis():
    print("=" * 55)


def rupiah(angka):
    return "Rp " + format(angka, ",")


def input_angka(pesan, minimal, maksimal):
    while True:
        try:
            angka = int(input(pesan))

            if minimal <= angka <= maksimal:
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


def nama_bulan(bulan):
    daftar_nama = list(daftar_bulan.keys())
    return daftar_nama[bulan - 1]


def jumlah_hari(bulan, tahun):
    daftar_hari = list(daftar_bulan.values())
    hari = daftar_hari[bulan - 1]

    kabisat = (tahun % 4 == 0 and tahun % 100 != 0) or tahun % 400 == 0

    if bulan == 2 and kabisat:
        hari = 29

    return hari


def input_periode():
    print("\nPILIH PERIODE")

    bulan = input_angka("Masukkan bulan (1-12): ", 1, 12)
    tahun = input_angka("Masukkan tahun: ", 2000, 2100)

    return (bulan, tahun)


def departemen_pegawai():
    garis()
    print("PILIH DEPARTEMEN")
    garis()

    print("1. HRD")
    print("2. Direksi")
    print("3. Komisaris")

    pilihan = input_angka("Pilih departemen: ", 1, 3)

    if pilihan == 1:
        return "HRD"
    elif pilihan == 2:
        return "Direksi"
    else:
        return "Komisaris"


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


def tampilkan_detail_pegawai(p):
    print("ID         :", p["id"])
    print("Nama       :", p["nama"])
    print("Jabatan    :", p["jabatan"])
    print("Departemen :", p["departemen"])
    print("Gaji Pokok :", rupiah(p["gaji"]))
    print("Status     :", p["status"])


def tampilkan_detail_gaji(key, data):
    print("\nID Pegawai  :", key[0])
    print("Nama        :", data["nama"])
    print("Jabatan     :", data["jabatan"])
    print("Periode     :", nama_bulan(key[1]), key[2])
    print("Gaji Pokok  :", rupiah(data["gaji_pokok"]))
    print("Potongan    :", rupiah(data["potongan"]))
    print("Denda       :", rupiah(data["denda"]))
    print("Gaji Bersih :", rupiah(data["gaji_bersih"]))
    print("Status      :", data["status"])
    garis()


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
    departemen = departemen_pegawai()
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
    garis()

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
        return

    for p in pegawai:
        tampilkan_detail_pegawai(p)
        garis()


def cari_data_pegawai():
    garis()
    print("CARI DATA PEGAWAI")
    garis()

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
    else:
        print()
        tampilkan_detail_pegawai(pegawai[posisi])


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

    p = pegawai[posisi]

    print("\nData saat ini:")
    print("Nama       :", p["nama"])
    print("Jabatan    :", p["jabatan"])
    print("Departemen :", p["departemen"])
    print("Gaji       :", rupiah(p["gaji"]))

    print("\nMasukkan data baru:")

    p["nama"] = input_teks("Nama baru: ")
    p["jabatan"] = input_teks("Jabatan baru: ")
    p["departemen"] = departemen_pegawai()
    p["gaji"] = input_angka("Gaji baru: Rp", 1, 1000000000)

    print("\nData berhasil diperbarui!")


def hapus_pegawai():
    garis()
    print("HAPUS DATA PEGAWAI")
    garis()

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
        return

    print("Nama:", pegawai[posisi]["nama"])

    konfirmasi = input("Yakin ingin menghapus? (y/n): ").strip().lower()

    if konfirmasi == "y":
        id_hapus = pegawai[posisi]["id"]

        pegawai.pop(posisi)
        id_terpakai.discard(id_hapus)

        for key in list(absensi.keys()):
            if key[0] == id_hapus:
                del absensi[key]

        for key in list(penggajian.keys()):
            if key[0] == id_hapus:
                del penggajian[key]

        print("Data pegawai berhasil dihapus!")

    elif konfirmasi == "n":
        print("Penghapusan dibatalkan.")

    else:
        print("Pilihan tidak valid. Penghapusan dibatalkan.")


def ubah_status_pegawai():
    garis()
    print("AKTIFKAN / NONAKTIFKAN PEGAWAI")
    garis()

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")
    posisi = cari_pegawai(id_cari)

    if posisi == -1:
        print("Pegawai tidak ditemukan!")
        return

    print("Nama   :", pegawai[posisi]["nama"])
    print("Status :", pegawai[posisi]["status"])

    print("\n1. Aktifkan")
    print("2. Nonaktifkan")

    pilihan = input_angka("Pilih: ", 1, 2)

    if pilihan == 1:
        if pegawai[posisi]["status"] == "Aktif":
            print("Pegawai sudah aktif!")
        else:
            pegawai[posisi]["status"] = "Aktif"
            print("Pegawai berhasil diaktifkan!")
    else:
        if pegawai[posisi]["status"] == "Nonaktif":
            print("Pegawai sudah nonaktif!")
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
    garis()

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
    key = (id_cari, periode[0], periode[1])

    if key in absensi:
        print("Data absensi periode ini sudah ada.")
        konfirmasi = input("Ingin memperbarui? (y/n): ").strip().lower()

        if konfirmasi != "y":
            return

    hari_bulan = jumlah_hari(periode[0], periode[1])

    print("\nPegawai:", pegawai[posisi]["nama"])
    print("Periode:", nama_bulan(periode[0]), periode[1])
    print("Jumlah hari pada bulan ini:", hari_bulan)

    hadir = input_angka("Jumlah hadir: ", 0, hari_bulan)
    sakit = input_angka("Jumlah sakit: ", 0, hari_bulan)
    izin = input_angka("Jumlah izin: ", 0, hari_bulan)
    alpa = input_angka("Jumlah alpa: ", 0, hari_bulan)

    total = hadir + sakit + izin + alpa

    if total > hari_bulan:
        print("Total hari tidak boleh lebih dari", hari_bulan, "hari!")
        return

    if total == 0:
        print("Data absensi tidak boleh kosong!")
        return

    absensi[key] = {
        "hadir": hadir,
        "sakit": sakit,
        "izin": izin,
        "alpa": alpa
    }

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

    print("\nPeriode:", nama_bulan(periode[0]), periode[1])

    for key in absensi:
        if key[1] == periode[0] and key[2] == periode[1]:

            id_cari = key[0]
            posisi = cari_pegawai(id_cari)

            if posisi != -1:
                nama = pegawai[posisi]["nama"]
            else:
                nama = "Data pegawai tidak ditemukan"

            data = absensi[key]

            print("\nID Pegawai :", id_cari)
            print("Nama       :", nama)
            print("Hadir      :", data["hadir"])
            print("Sakit      :", data["sakit"])
            print("Izin       :", data["izin"])
            print("Alpa       :", data["alpa"])
            garis()

            ditemukan = True

    if not ditemukan:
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

    print("\nPeriode:", nama_bulan(periode[0]), periode[1])

    for p in pegawai:

        if p["status"] != "Aktif":
            continue

        key = (p["id"], periode[0], periode[1])

        if key not in absensi:
            continue

        if key in penggajian:
            print("\nGaji", p["nama"], "sudah pernah diproses.")
            continue

        data = absensi[key]

        total_tidak_hadir = data["sakit"] + data["izin"] + data["alpa"]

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

        penggajian[key] = {
            "nama": p["nama"],
            "jabatan": p["jabatan"],
            "gaji_pokok": p["gaji"],
            "potongan": potongan,
            "denda": denda,
            "gaji_bersih": gaji_bersih,
            "status": "Belum Dibayar"
        }

        jumlah_diproses += 1

        print("\nNama Pegawai :", p["nama"])
        print("Gaji Pokok   :", rupiah(p["gaji"]))
        print("Hadir        :", data["hadir"])
        print("Sakit        :", data["sakit"])
        print("Izin         :", data["izin"])
        print("Alpa         :", data["alpa"])
        print("Potongan     :", rupiah(potongan))
        print("Denda        :", rupiah(denda))
        print("Gaji Bersih  :", rupiah(gaji_bersih))
        print("Status       : BELUM DIBAYAR")
        garis()

    if jumlah_diproses == 0:
        print("\nTidak ada gaji baru yang dapat diproses.")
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

    for key in penggajian:
        if key[1] == periode[0] and key[2] == periode[1]:
            tampilkan_detail_gaji(key, penggajian[key])
            ditemukan = True

    if not ditemukan:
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

    for key in penggajian:
        if key[0] == id_cari:
            tampilkan_detail_gaji(key, penggajian[key])
            ditemukan = True

    if not ditemukan:
        print("Pegawai belum memiliki riwayat penggajian.")


def ubah_status_pembayaran():
    garis()
    print("PEMBAYARAN GAJI")
    garis()

    tampilkan_id_pegawai()
    id_cari = input_teks("Masukkan ID pegawai: ")

    if cari_pegawai(id_cari) == -1:
        print("Pegawai tidak ditemukan!")
        return

    periode = input_periode()
    key = (id_cari, periode[0], periode[1])

    if key not in penggajian:
        print("Data penggajian pegawai pada periode ini belum ada!")
        return

    data = penggajian[key]

    print("\nNama        :", data["nama"])
    print("Periode     :", nama_bulan(periode[0]), periode[1])
    print("Gaji bersih :", rupiah(data["gaji_bersih"]))
    print("Status      :", data["status"])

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
            batas_absen = input_angka("Batas tidak hadir: ", 0, 31)

        elif pilihan == 2:
            potongan_sakit = input_angka("Potongan sakit: Rp", 0, 100000000)

        elif pilihan == 3:
            potongan_izin = input_angka("Potongan izin: Rp", 0, 100000000)

        elif pilihan == 4:
            potongan_alpa = input_angka("Potongan alpa: Rp", 0, 100000000)

        elif pilihan == 5:
            denda_tambahan = input_angka("Denda tambahan: Rp", 0, 100000000)

        elif pilihan == 6:
            print("\nBATAS ABSEN :", batas_absen, "hari")
            print("SAKIT       :", rupiah(potongan_sakit))
            print("IZIN        :", rupiah(potongan_izin))
            print("ALPA        :", rupiah(potongan_alpa))
            print("DENDA       :", rupiah(denda_tambahan))

        else:
            break

        if 1 <= pilihan <= 5:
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

    print("Total Pegawai    :", len(pegawai))
    print("Pegawai Aktif    :", aktif)
    print("Pegawai Nonaktif :", nonaktif)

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
    jumlah_data = 0

    for key in absensi:
        if key[1] == periode[0] and key[2] == periode[1]:

            data = absensi[key]

            total_hadir += data["hadir"]
            total_sakit += data["sakit"]
            total_izin += data["izin"]
            total_alpa += data["alpa"]
            jumlah_data += 1

    print("\nPeriode:", nama_bulan(periode[0]), periode[1])

    if jumlah_data == 0:
        print("Tidak ada absensi pada periode tersebut.")
        return

    print("Jumlah Pegawai :", jumlah_data)
    print("Total Hadir    :", total_hadir)
    print("Total Sakit    :", total_sakit)
    print("Total Izin     :", total_izin)
    print("Total Alpa     :", total_alpa)


def laporan_pembayaran():
    garis()
    print("LAPORAN STATUS PEMBAYARAN")
    garis()

    periode = input_periode()

    sudah = 0
    belum = 0

    print("\nPeriode:", nama_bulan(periode[0]), periode[1])

    for key in penggajian:
        if key[1] == periode[0] and key[2] == periode[1]:

            data = penggajian[key]

            if data["status"] == "Sudah Dibayar":
                sudah += 1
            else:
                belum += 1

            print(key[0], "-", data["nama"], "-", data["status"])

    if sudah + belum == 0:
        print("Belum ada penggajian pada periode tersebut.")
        return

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
        else:
            print("\nTerima kasih telah menggunakan!")
            break


program_utama()
