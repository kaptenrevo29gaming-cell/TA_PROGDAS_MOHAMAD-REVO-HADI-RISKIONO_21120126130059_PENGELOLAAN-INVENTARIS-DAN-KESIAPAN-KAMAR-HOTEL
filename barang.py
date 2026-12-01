class Barang:
    def __init__(self, nama, bisa_dicuci, jumlah_awal):
        self.nama = nama
        self.bisa_dicuci = bisa_dicuci

        if bisa_dicuci:
            self.bersih = jumlah_awal
            self.digunakan = 0
            self.kotor = 0
        else:
            self.stok = jumlah_awal

    def jumlah_tersedia(self):
        if self.bisa_dicuci:
            return self.bersih
        return self.stok

    def tambah_stok(self, jumlah):
        if self.bisa_dicuci:
            self.bersih += jumlah
        else:
            self.stok += jumlah

    def gunakan(self, jumlah):
        if self.bisa_dicuci:
            if self.bersih >= jumlah:
                self.bersih -= jumlah
                self.digunakan += jumlah
                return True
            return False

        if self.stok >= jumlah:
            self.stok -= jumlah
            return True

        return False

    def kembalikan_kotor(self, jumlah):
        if self.bisa_dicuci:
            self.digunakan -= jumlah
            self.kotor += jumlah

    def cuci(self):
        if self.bisa_dicuci:
            self.bersih += self.kotor
            self.kotor = 0

    def tampilkan_stok(self):
        if self.bisa_dicuci:
            print(
                self.nama,
                "| Bersih:", self.bersih,
                "| Digunakan:", self.digunakan,
                "| Kotor:", self.kotor
            )
        else:
            print(self.nama, "| Stok tersedia:", self.stok)