class Kamar:
    def __init__(self, nomor):
        self.nomor = nomor
        self.status = "Siap disewakan"
        self.jumlah_tamu = 0

    def check_in(self, jumlah_tamu):
        self.jumlah_tamu = jumlah_tamu
        self.status = "Sedang disewa"

    def check_out(self):
        self.status = "Perlu disiapkan"
        self.jumlah_tamu = 0

    def mulai_disiapkan(self):
        self.status = "Sedang disiapkan"

    def selesai_disiapkan(self):
        self.status = "Siap disewakan"

    def tampilkan_data(self):
        print(
            "Kamar", self.nomor,
            "| Status:", self.status,
            "| Jumlah tamu:", self.jumlah_tamu
        )