
from barang import Barang
from kamar import Kamar


class Inventaris:
    def __init__(self, jumlah_awal):
        self.barang = []
        self.kamar = []

        self.barang.append(
            Barang("Handuk", True, jumlah_awal[0])
        )
        self.barang.append(
            Barang("Bedcover", True, jumlah_awal[1])
        )
        self.barang.append(
            Barang("Nampan", True, jumlah_awal[2])
        )

        self.barang.append(
            Barang("Sabun", False, jumlah_awal[3])
        )
        self.barang.append(
            Barang("Air mineral", False, jumlah_awal[4])
        )
        self.barang.append(
            Barang("Roti Aoka", False, jumlah_awal[5])
        )

        # Kamar tidak dibuat otomatis.
        # Kamar ditambahkan melalui halaman Data Kamar.

    def cari_barang(self, nama):
        for barang in self.barang:
            if barang.nama.lower() == nama.lower():
                return barang
        return None

    def cari_kamar(self, nomor):
        for kamar in self.kamar:
            if kamar.nomor == nomor:
                return kamar
        return None

    def tambah_kamar(self, nomor):
        if nomor <= 0:
            return False

        # Memastikan nomor kamar belum terdaftar.
        if self.cari_kamar(nomor) is not None:
            return False

        kamar_baru = Kamar(nomor)
        self.kamar.append(kamar_baru)

        return True

    def hapus_kamar(self, nomor):
        kamar = self.cari_kamar(nomor)

        if kamar is None:
            return False

        # Kamar hanya boleh dihapus jika siap disewakan.
        if kamar.status != "Siap disewakan":
            return False

        if kamar.jumlah_tamu != 0:
            return False

        self.kamar.remove(kamar)

        return True

    def check_in(self, nomor, jumlah_tamu):
        kamar = self.cari_kamar(nomor)

        if kamar is None:
            print("Nomor kamar tidak ditemukan.")
            return False

        if kamar.status != "Siap disewakan":
            print("Kamar belum siap disewakan.")
            return False

        handuk = self.cari_barang("Handuk")
        bedcover = self.cari_barang("Bedcover")
        nampan = self.cari_barang("Nampan")
        sabun = self.cari_barang("Sabun")
        air = self.cari_barang("Air mineral")
        roti = self.cari_barang("Roti Aoka")

        if handuk.jumlah_tersedia() < jumlah_tamu:
            print("Stok handuk bersih tidak mencukupi.")
            return False

        if bedcover.jumlah_tersedia() < 1:
            print("Stok bedcover bersih tidak mencukupi.")
            return False

        if nampan.jumlah_tersedia() < 1:
            print("Stok nampan bersih tidak mencukupi.")
            return False

        if sabun.jumlah_tersedia() < jumlah_tamu:
            print("Stok sabun tidak mencukupi.")
            return False

        if air.jumlah_tersedia() < jumlah_tamu:
            print("Stok air mineral tidak mencukupi.")
            return False

        if roti.jumlah_tersedia() < jumlah_tamu:
            print("Stok roti Aoka tidak mencukupi.")
            return False

        # Semua stok sudah diperiksa, baru digunakan.
        handuk.gunakan(jumlah_tamu)
        bedcover.gunakan(1)
        nampan.gunakan(1)

        sabun.gunakan(jumlah_tamu)
        air.gunakan(jumlah_tamu)
        roti.gunakan(jumlah_tamu)

        kamar.check_in(jumlah_tamu)

        print("Check-in berhasil.")
        print(
            "Kamar", nomor,
            "sedang disewa oleh", jumlah_tamu, "tamu."
        )

        return True

    def check_out(self, nomor):
        kamar = self.cari_kamar(nomor)

        if kamar is None:
            print("Nomor kamar tidak ditemukan.")
            return False

        if kamar.status != "Sedang disewa":
            print("Kamar ini tidak sedang disewa.")
            return False

        handuk = self.cari_barang("Handuk")
        bedcover = self.cari_barang("Bedcover")
        nampan = self.cari_barang("Nampan")

        handuk.kembalikan_kotor(kamar.jumlah_tamu)
        bedcover.kembalikan_kotor(1)
        nampan.kembalikan_kotor(1)

        kamar.check_out()

        print("Check-out berhasil.")
        print("Kamar", nomor, "sekarang perlu disiapkan.")
        print("Handuk, bedcover, dan nampan masuk kategori kotor.")

        return True

    def proses_laundry(self):
        for barang in self.barang:
            barang.cuci()

        print("Proses pencucian selesai.")
        print("Barang yang kotor telah dikembalikan ke stok bersih.")

    def siapkan_kamar(self, nomor):
        kamar = self.cari_kamar(nomor)

        if kamar is None:
            print("Nomor kamar tidak ditemukan.")
            return False

        if kamar.status != "Perlu disiapkan":
            print("Kamar tidak sedang menunggu penyiapan.")
            return False

        bedcover = self.cari_barang("Bedcover")

        if bedcover.jumlah_tersedia() < 1:
            print("Stok bedcover bersih tidak mencukupi.")
            return False

        # Lobby mengonfirmasi kunci telah dikembalikan.
        # OB telah membersihkan kamar dan mengganti coverbed.
        # Bedcover digunakan saat check-in, bukan saat penyiapan.

        kamar.selesai_disiapkan()

        print("Kunci kamar", nomor, "telah dikembalikan.")
        print("Coverbed telah diganti dan kamar telah dibersihkan.")
        print("Kamar", nomor, "siap disewakan.")

        return True

    def tambah_stok(self, nama, jumlah):
        barang = self.cari_barang(nama)

        if barang is None:
            print("Nama barang tidak ditemukan.")
            return False

        barang.tambah_stok(jumlah)

        print("Stok", barang.nama, "berhasil ditambahkan.")

        return True

    def tampilkan_stok(self):
        print("\n===== DATA INVENTARIS =====")

        for barang in self.barang:
            barang.tampilkan_stok()

    def tampilkan_kamar(self):
        print("\n===== DATA KAMAR =====")

        for kamar in self.kamar:
            kamar.tampilkan_data()
