import json
import os

FILE_DATA = "data_pangan.json"

def muat_data():
    if os.path.exists(FILE_DATA):
        with open(FILE_DATA, "r") as file:
            return json.load(file)
    else:
        return {}


def simpan_data():
    with open(FILE_DATA, "w") as file:
        json.dump(data_pangan, file, indent=4)


data_pangan = muat_data()

def tambah_pangan():
    print("\n=== TAMBAH DATA PANGAN ===")

    kode = input("Masukkan kode pangan: ").upper()

    if kode in data_pangan:
        print("Kode pangan sudah tersedia!")
        return

    nama = input("Nama pangan: ").capitalize()
    stok = int(input("Jumlah stok: "))
    satuan = input("Satuan (kg/liter/buah): ").lower()
    minimum = int(input("Batas minimum stok: "))

    if stok < 0 or minimum < 0:
        print("Jumlah stok tidak boleh negatif!")
        return

    data_pangan[kode] = {
        "nama": nama,
        "stok": stok,
        "satuan": satuan,
        "minimum": minimum
    }

    simpan_data()
    print("Data pangan berhasil ditambahkan!")

def tampilkan_pangan():
    print("\n=== DAFTAR KETERSEDIAAN PANGAN ===")

    if not data_pangan:
        print("Belum ada data pangan.")
        return

    print("-" * 75)
    print(f"{'Kode':<10} {'Nama':<20} {'Stok':<12} {'Satuan':<12} {'Status':<15}")
    print("-" * 75)

    for kode, item in data_pangan.items():

        if item["stok"] <= item["minimum"]:
            status = "Menipis"
        else:
            status = "Tersedia"

        print(f"{kode:<10} {item['nama']:<20} "
              f"{item['stok']:<12} {item['satuan']:<12} {status:<15}")

    print("-" * 75)

def cari_pangan():
    print("\n=== CARI DATA PANGAN ===")

    kata_kunci = input("Masukkan nama atau kode pangan: ").lower()

    ditemukan = False

    for kode, item in data_pangan.items():

        if (kata_kunci in item["nama"].lower()
                or kata_kunci == kode.lower()):

            print("\nData ditemukan!")
            print("Kode  :", kode)
            print("Nama  :", item["nama"])
            print("Stok  :", item["stok"], item["satuan"])
            print("Minimum:", item["minimum"], item["satuan"])

            ditemukan = True

    if not ditemukan:
        print("Data pangan tidak ditemukan.")

def perbarui_stok():
    print("\n=== PERBARUI STOK PANGAN ===")

    kode = input("Masukkan kode pangan: ").upper()

    if kode not in data_pangan:
        print("Data pangan tidak ditemukan!")
        return

    print("Nama pangan :", data_pangan[kode]["nama"])
    print("Stok saat ini:", data_pangan[kode]["stok"])

    print("\n1. Tambah stok")
    print("2. Kurangi stok")

    pilihan = input("Pilih menu: ")

    jumlah = int(input("Masukkan jumlah: "))

    if jumlah <= 0:
        print("Jumlah harus lebih dari 0!")
        return

    if pilihan == "1":
        data_pangan[kode]["stok"] += jumlah
        print("Stok berhasil ditambahkan!")

    elif pilihan == "2":

        if jumlah > data_pangan[kode]["stok"]:
            print("Stok tidak mencukupi!")
            return

        data_pangan[kode]["stok"] -= jumlah
        print("Stok berhasil dikurangi!")

    else:
        print("Pilihan tidak valid!")
        return

    simpan_data()

def hapus_pangan():
    print("\n=== HAPUS DATA PANGAN ===")

    kode = input("Masukkan kode pangan: ").upper()

    if kode in data_pangan:
        del data_pangan[kode]
        simpan_data()
        print("Data pangan berhasil dihapus!")
    else:
        print("Data pangan tidak ditemukan!")

def laporan_pangan():
    print("\n=== LAPORAN KETERSEDIAAN PANGAN ===")

    if not data_pangan:
        print("Belum ada data untuk dilaporkan.")
        return

    total_jenis = len(data_pangan)
    total_stok = 0
    pangan_menipis = []

    for kode, item in data_pangan.items():

        total_stok += item["stok"]

        if item["stok"] <= item["minimum"]:
            pangan_menipis.append(item["nama"])

    print("Total jenis pangan :", total_jenis)
    print("Total seluruh stok :", total_stok)

    print("\nPangan dengan stok menipis:")

    if pangan_menipis:
        for nama in pangan_menipis:
            print("-", nama)
    else:
        print("Semua stok pangan dalam kondisi aman.")

def menu_utama():

    while True:

        print("\n======================================")
        print(" SISTEM MANAJEMEN KETERSEDIAAN PANGAN")
        print("======================================")

        print("1. Tambah Data Pangan")
        print("2. Tampilkan Data Pangan")
        print("3. Cari Data Pangan")
        print("4. Perbarui Stok Pangan")
        print("5. Hapus Data Pangan")
        print("6. Laporan Ketersediaan Pangan")
        print("7. Keluar")

        pilihan = input("\nPilih menu (1-7): ")

        if pilihan == "1":
            tambah_pangan()

        elif pilihan == "2":
            tampilkan_pangan()

        elif pilihan == "3":
            cari_pangan()

        elif pilihan == "4":
            perbarui_stok()

        elif pilihan == "5":
            hapus_pangan()

        elif pilihan == "6":
            laporan_pangan()

        elif pilihan == "7":
            print("\nTerima kasih telah menggunakan SIMKP!")
            break

        else:
            print("Pilihan tidak valid! Silakan coba lagi.")

menu_utama()