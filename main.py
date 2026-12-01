from inventaris import Inventaris


def input_angka(pesan):
    angka = int(input(pesan))

    while angka < 0:
        print("Angka tidak boleh negatif.")
        angka = int(input(pesan))

    return angka


def input_stok_awal():
    print("===== INPUT STOK AWAL HOTEL =====")
    print("Masukkan jumlah barang yang dimiliki hotel.")

    handuk = input_angka("Jumlah handuk: ")
    bedcover = input_angka("Jumlah bedcover: ")
    nampan = input_angka("Jumlah nampan: ")
    sabun = input_angka("Jumlah sabun: ")
    air = input_angka("Jumlah air mineral: ")
    roti = input_angka("Jumlah roti Aoka: ")

    return [handuk, bedcover, nampan, sabun, air, roti]


def tampilkan_menu():
    print("\n===== SISTEM INVENTARIS HOTEL =====")
    print("1. Check-in")
    print("2. Check-out")
    print("3. Proses laundry")
    print("4. Siapkan kamar")
    print("5. Tambah stok barang")
    print("6. Tampilkan stok inventaris")
    print("7. Tampilkan data kamar")
    print("0. Keluar")


def main():
    stok_awal = input_stok_awal()
    hotel = Inventaris(stok_awal)

    pilihan = -1

    while pilihan != 0:
        tampilkan_menu()
        pilihan = int(input("Pilih menu: "))

        if pilihan == 1:
            nomor = int(input("Nomor kamar (101-120): "))
            jumlah_tamu = input_angka("Jumlah tamu: ")

            if jumlah_tamu > 0:
                hotel.check_in(nomor, jumlah_tamu)
            else:
                print("Jumlah tamu harus lebih dari 0.")

        elif pilihan == 2:
            nomor = int(input("Nomor kamar (101-120): "))
            hotel.check_out(nomor)

        elif pilihan == 3:
            hotel.proses_laundry()

        elif pilihan == 4:
            nomor = int(input("Nomor kamar (101-120): "))
            hotel.siapkan_kamar(nomor)

        elif pilihan == 5:
            print("Nama barang: Handuk, Bedcover, Nampan,")
            print("             Sabun, Air mineral, Roti Aoka")

            nama = input("Nama barang: ")
            jumlah = input_angka("Jumlah stok tambahan: ")

            if jumlah > 0:
                hotel.tambah_stok(nama, jumlah)
            else:
                print("Jumlah tambahan harus lebih dari 0.")

        elif pilihan == 6:
            hotel.tampilkan_stok()

        elif pilihan == 7:
            hotel.tampilkan_kamar()

        elif pilihan == 0:
            print("Program selesai.")

        else:
            print("Pilihan menu tidak tersedia.")


main()