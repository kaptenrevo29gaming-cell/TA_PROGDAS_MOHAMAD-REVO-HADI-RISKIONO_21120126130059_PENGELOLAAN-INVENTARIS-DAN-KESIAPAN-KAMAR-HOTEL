import tkinter as tk
from tkinter import ttk, messagebox

from inventaris import Inventaris


class AplikasiHotel:
    def __init__(self, root):
        self.root = root
        self.root.title("Pengelolaan Inventaris dan Kesiapan Kamar Hotel")
        self.root.geometry("1100x700")
        self.root.minsize(950, 600)

        # Stok awal sementara untuk menjalankan aplikasi.
        # Nantinya dapat diganti dengan form input stok awal.
        stok_awal = [0, 0, 0, 0, 0, 0]
        self.inventaris = Inventaris(stok_awal)

        self.warna_latar = "#eef2f7"
        self.warna_sidebar = "#172554"
        self.warna_utama = "#2563eb"
        self.warna_teks = "#1e293b"

        self.root.configure(bg=self.warna_latar)

        self.buat_tampilan()
        self.tampilkan_dashboard()

    def buat_tampilan(self):
        # Sidebar menu
        self.sidebar = tk.Frame(
            self.root,
            bg=self.warna_sidebar,
            width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        judul = tk.Label(
            self.sidebar,
            text="PENGELOLA\nHOTEL",
            bg=self.warna_sidebar,
            fg="white",
            font=("Arial", 18, "bold"),
            justify="left"
        )
        judul.pack(anchor="w", padx=20, pady=(25, 5))

        subjudul = tk.Label(
            self.sidebar,
            text="Inventaris dan Kesiapan Kamar",
            bg=self.warna_sidebar,
            fg="#cbd5e1",
            font=("Arial", 9)
        )
        subjudul.pack(anchor="w", padx=20, pady=(0, 25))

        menu = [
            ("Dashboard", self.tampilkan_dashboard),
            ("Data Kamar", self.tampilkan_kamar),
            ("Check-in / Check-out", self.tampilkan_checkin),
            ("Inventaris", self.tampilkan_inventaris),
            ("Laundry", self.tampilkan_laundry),
            ("Penyiapan Kamar", self.tampilkan_penyiapan)
        ]

        for nama, perintah in menu:
            tombol = tk.Button(
                self.sidebar,
                text=nama,
                command=perintah,
                bg=self.warna_sidebar,
                fg="white",
                activebackground="#334155",
                activeforeground="white",
                relief="flat",
                anchor="w",
                font=("Arial", 10),
                padx=20,
                pady=12,
                cursor="hand2"
            )
            tombol.pack(fill="x", padx=8, pady=2)

        watermark = tk.Label(
            self.sidebar,
            text="TA Mohamad Revo/21120126130059",
            bg=self.warna_sidebar,
            fg="#94a3b8",
            font=("Arial", 9, "italic")
        )
        watermark.pack(side="bottom", pady=18)

        # Area utama
        self.area_utama = tk.Frame(
            self.root,
            bg=self.warna_latar
        )
        self.area_utama.pack(
            side="right",
            fill="both",
            expand=True
        )

    def bersihkan_area(self):
        for widget in self.area_utama.winfo_children():
            widget.destroy()

    def buat_judul_halaman(self, judul, keterangan=""):
        bagian_judul = tk.Frame(
            self.area_utama,
            bg=self.warna_latar
        )
        bagian_judul.pack(fill="x", padx=25, pady=(25, 15))

        tk.Label(
            bagian_judul,
            text=judul,
            bg=self.warna_latar,
            fg=self.warna_teks,
            font=("Arial", 22, "bold")
        ).pack(anchor="w")

        if keterangan:
            tk.Label(
                bagian_judul,
                text=keterangan,
                bg=self.warna_latar,
                fg="#64748b",
                font=("Arial", 10)
            ).pack(anchor="w", pady=(5, 0))

    def buat_tabel(self, kolom, lebar=None):
        tabel = ttk.Treeview(
            self.area_utama,
            columns=kolom,
            show="headings"
        )

        for nama in kolom:
            tabel.heading(nama, text=nama)
            tabel.column(
                nama,
                width=lebar if lebar else 130,
                anchor="center"
            )

        tabel.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 25)
        )

        return tabel

    def hitung_status_kamar(self):
        siap = 0
        disewa = 0
        perlu = 0
        disiapkan = 0

        for kamar in self.inventaris.kamar:
            if kamar.status == "Siap disewakan":
                siap += 1
            elif kamar.status == "Sedang disewa":
                disewa += 1
            elif kamar.status == "Perlu disiapkan":
                perlu += 1
            elif kamar.status == "Sedang disiapkan":
                disiapkan += 1

        return siap, disewa, perlu, disiapkan

    def tampilkan_dashboard(self):
        self.bersihkan_area()
        self.buat_judul_halaman(
            "Dashboard",
            "Ringkasan kondisi kamar dan inventaris hotel"
        )

        siap, disewa, perlu, disiapkan = self.hitung_status_kamar()

        kartu = tk.Frame(
            self.area_utama,
            bg=self.warna_latar
        )
        kartu.pack(fill="x", padx=25, pady=5)

        data_kartu = [
            ("Kamar Siap", siap, "#16a34a"),
            ("Sedang Disewa", disewa, "#2563eb"),
            ("Perlu Disiapkan", perlu, "#ea580c"),
            ("Sedang Disiapkan", disiapkan, "#7c3aed")
        ]

        for nama, jumlah, warna in data_kartu:
            kotak = tk.Frame(
                kartu,
                bg="white",
                highlightbackground="#dbe3ee",
                highlightthickness=1
            )
            kotak.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5,
                ipady=12
            )

            tk.Label(
                kotak,
                text=nama,
                bg="white",
                fg="#64748b",
                font=("Arial", 10)
            ).pack(pady=(12, 4))

            tk.Label(
                kotak,
                text=str(jumlah),
                bg="white",
                fg=warna,
                font=("Arial", 25, "bold")
            ).pack(pady=(0, 12))

        tk.Label(
            self.area_utama,
            text="Status Kamar",
            bg=self.warna_latar,
            fg=self.warna_teks,
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=30, pady=(25, 10))

        tabel = self.buat_tabel(
            ("Nomor Kamar", "Status", "Jumlah Tamu"),
            180
        )

        for kamar in self.inventaris.kamar:
            tabel.insert(
                "",
                "end",
                values=(
                    kamar.nomor,
                    kamar.status,
                    kamar.jumlah_tamu
                )
            )


    def tampilkan_kamar(self):
        self.bersihkan_area()
        self.buat_judul_halaman(
            "Data Kamar",
            "Tambah atau hapus kamar hotel secara manual"
        )

        # Panel input nomor kamar
        panel = tk.Frame(
            self.area_utama,
            bg="white",
            padx=20,
            pady=15
        )
        panel.pack(
            fill="x",
            padx=25,
            pady=(0, 15)
        )

        tk.Label(
            panel,
            text="Nomor Kamar",
            bg="white",
            fg=self.warna_teks,
            font=("Arial", 10)
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )

        self.input_nomor_kamar_baru = tk.Entry(
            panel,
            width=23,
            font=("Arial", 11)
        )
        self.input_nomor_kamar_baru.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )

        # Tombol tambah kamar
        tombol_tambah = tk.Button(
            panel,
            text="Tambah Kamar",
            command=self.proses_tambah_kamar,
            bg=self.warna_utama,
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        tombol_tambah.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=5,
            pady=(10, 5)
        )

        # Tombol hapus kamar
        tombol_hapus = tk.Button(
            panel,
            text="Hapus Kamar",
            command=self.proses_hapus_kamar,
            bg="#dc2626",
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        tombol_hapus.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=5,
            pady=(10, 5)
        )

        tk.Label(
            panel,
            text=(
                "Kamar hanya dapat dihapus jika statusnya "
                "'Siap disewakan' dan tidak sedang ditempati."
            ),
            bg="white",
            fg="#64748b",
            font=("Arial", 9)
        ).grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=(8, 0)
        )

        # Tabel kamar yang sudah terdaftar
        tabel = self.buat_tabel(
            ("Nomor Kamar", "Status", "Jumlah Tamu"),
            200
        )

        for kamar in self.inventaris.kamar:
            tabel.insert(
                "",
                "end",
                values=(
                    kamar.nomor,
                    kamar.status,
                    kamar.jumlah_tamu
                )
            )

    def proses_tambah_kamar(self):
        teks_nomor = self.input_nomor_kamar_baru.get().strip()

        try:
            nomor = int(teks_nomor)

            if nomor <= 0:
                messagebox.showwarning(
                    "Nomor Tidak Valid",
                    "Nomor kamar harus berupa angka positif."
                )
                return

        except ValueError:
            messagebox.showwarning(
                "Input Tidak Valid",
                "Nomor kamar harus berupa angka."
            )
            return

        berhasil = self.inventaris.tambah_kamar(nomor)

        if berhasil:
            messagebox.showinfo(
                "Kamar Ditambahkan",
                "Kamar {} berhasil ditambahkan.".format(nomor)
            )

            self.tampilkan_kamar()

        else:
            messagebox.showwarning(
                "Kamar Tidak Ditambahkan",
                "Nomor kamar sudah terdaftar atau tidak valid."
            )

    def proses_hapus_kamar(self):
        teks_nomor = self.input_nomor_kamar_baru.get().strip()

        try:
            nomor = int(teks_nomor)

        except ValueError:
            messagebox.showwarning(
                "Input Tidak Valid",
                "Masukkan nomor kamar yang ingin dihapus."
            )
            return

        berhasil = self.inventaris.hapus_kamar(nomor)

        if berhasil:
            messagebox.showinfo(
                "Kamar Dihapus",
                "Kamar {} berhasil dihapus dari data.".format(nomor)
            )

            self.tampilkan_kamar()

        else:
            messagebox.showwarning(
                "Kamar Tidak Dapat Dihapus",
                "Kamar tidak ditemukan atau masih memiliki aktivitas. "
                "Hanya kamar yang siap disewakan yang dapat dihapus."
            )


    def tampilkan_checkin(self):
        self.bersihkan_area()
        self.buat_judul_halaman(
            "Check-in / Check-out",
            "Masukkan nomor kamar dan jumlah tamu"
        )

        panel = tk.Frame(
            self.area_utama,
            bg="white",
            padx=25,
            pady=25
        )
        panel.pack(
            anchor="nw",
            padx=25,
            pady=10
        )

        tk.Label(
            panel,
            text="Nomor Kamar",
            bg="white",
            font=("Arial", 10)
        ).grid(row=0, column=0, sticky="w", pady=8)

        self.input_nomor_kamar = tk.Entry(
            panel,
            font=("Arial", 11),
            width=25
        )
        self.input_nomor_kamar.grid(
            row=0,
            column=1,
            padx=15,
            pady=8
        )

        tk.Label(
            panel,
            text="Jumlah Tamu",
            bg="white",
            font=("Arial", 10)
        ).grid(row=1, column=0, sticky="w", pady=8)

        self.input_jumlah_tamu = tk.Entry(
            panel,
            font=("Arial", 11),
            width=25
        )
        self.input_jumlah_tamu.grid(
            row=1,
            column=1,
            padx=15,
            pady=8
        )

        tombol_checkin = tk.Button(
            panel,
            text="Check-in",
            command=self.proses_checkin,
            bg=self.warna_utama,
            fg="white",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2"
        )
        tombol_checkin.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=(15, 8)
        )

        tombol_checkout = tk.Button(
            panel,
            text="Check-out",
            command=self.proses_checkout,
            bg="#ea580c",
            fg="white",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2"
        )
        tombol_checkout.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=8
        )

        tk.Label(
            self.area_utama,
            text="Check-in hanya dapat dilakukan pada kamar yang siap disewakan.",
            bg=self.warna_latar,
            fg="#64748b",
            font=("Arial", 10)
        ).pack(anchor="w", padx=30, pady=10)

    def proses_checkin(self):
        try:
            nomor = int(self.input_nomor_kamar.get())
            jumlah_tamu = int(self.input_jumlah_tamu.get())

            if jumlah_tamu <= 0:
                messagebox.showwarning(
                    "Input Tidak Valid",
                    "Jumlah tamu harus lebih dari 0."
                )
                return

            berhasil = self.inventaris.check_in(
                nomor,
                jumlah_tamu
            )

            if berhasil:
                messagebox.showinfo(
                    "Check-in Berhasil",
                    "Check-in kamar {} berhasil.".format(nomor)
                )
                self.tampilkan_checkin()
            else:
                messagebox.showwarning(
                    "Check-in Gagal",
                    "Kamar tidak tersedia atau stok perlengkapan tidak cukup."
                )

        except ValueError:
            messagebox.showwarning(
                "Input Tidak Valid",
                "Nomor kamar dan jumlah tamu harus berupa angka."
            )

    def proses_checkout(self):
        try:
            nomor = int(self.input_nomor_kamar.get())

            berhasil = self.inventaris.check_out(nomor)

            if berhasil:
                messagebox.showinfo(
                    "Check-out Berhasil",
                    "Check-out kamar {} berhasil.\nKamar perlu disiapkan.".format(nomor)
                )
                self.tampilkan_checkin()
            else:
                messagebox.showwarning(
                    "Check-out Gagal",
                    "Kamar tersebut tidak sedang disewa."
                )

        except ValueError:
            messagebox.showwarning(
                "Input Tidak Valid",
                "Nomor kamar harus berupa angka."
            )

    def tampilkan_inventaris(self):
        self.bersihkan_area()
        self.buat_judul_halaman(
            "Inventaris",
            "Pantau stok barang bersih, digunakan, kotor, dan sekali pakai"
        )

        # Panel tambah stok barang
        panel = tk.Frame(
            self.area_utama,
            bg="white",
            padx=20,
            pady=15
        )
        panel.pack(
            fill="x",
            padx=25,
            pady=(0, 15)
        )

        tk.Label(
            panel,
            text="Tambah Stok Barang",
            bg="white",
            fg=self.warna_teks,
            font=("Arial", 12, "bold")
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 10)
        )

        tk.Label(
            panel,
            text="Nama Barang",
            bg="white"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )

        self.pilihan_barang = ttk.Combobox(
            panel,
            values=[
                "Handuk",
                "Bedcover",
                "Nampan",
                "Sabun",
                "Air mineral",
                "Roti Aoka"
            ],
            state="readonly",
            width=20
        )
        self.pilihan_barang.grid(
            row=1,
            column=1,
            padx=10,
            pady=5
        )
        self.pilihan_barang.set("Handuk")

        tk.Label(
            panel,
            text="Jumlah",
            bg="white"
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=5,
            pady=5
        )

        self.input_jumlah_stok = tk.Entry(
            panel,
            width=23
        )
        self.input_jumlah_stok.grid(
            row=2,
            column=1,
            padx=10,
            pady=5
        )

        tk.Button(
            panel,
            text="Tambah Stok",
            command=self.proses_tambah_stok,
            bg=self.warna_utama,
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=5,
            pady=(10, 0)
        )

        # Tabel inventaris
        tabel = self.buat_tabel(
            ("Nama Barang", "Bersih", "Digunakan", "Kotor", "Stok"),
            120
        )

        for barang in self.inventaris.barang:
            if barang.bisa_dicuci:
                tabel.insert(
                    "",
                    "end",
                    values=(
                        barang.nama,
                        barang.bersih,
                        barang.digunakan,
                        barang.kotor,
                        "-"
                    )
                )
            else:
                tabel.insert(
                    "",
                    "end",
                    values=(
                        barang.nama,
                        "-",
                        "-",
                        "-",
                        barang.stok
                    )
                )

    def proses_tambah_stok(self):
        nama = self.pilihan_barang.get()

        try:
            jumlah = int(self.input_jumlah_stok.get())

            if jumlah <= 0:
                messagebox.showwarning(
                    "Input Tidak Valid",
                    "Jumlah stok harus lebih dari 0."
                )
                return

        except ValueError:
            messagebox.showwarning(
                "Input Tidak Valid",
                "Jumlah stok harus berupa angka."
            )
            return

        for barang in self.inventaris.barang:
            if barang.nama == nama:
                barang.tambah_stok(jumlah)

                messagebox.showinfo(
                    "Stok Berhasil Ditambahkan",
                    "{} {} berhasil ditambahkan.".format(
                        jumlah,
                        nama
                    )
                )

                self.tampilkan_inventaris()
                return

    def tampilkan_laundry(self):
        self.bersihkan_area()
        self.buat_judul_halaman(
            "Laundry",
            "Proses barang kotor agar kembali menjadi stok bersih"
        )

        panel = tk.Frame(
            self.area_utama,
            bg="white",
            padx=25,
            pady=25
        )
        panel.pack(
            anchor="nw",
            padx=25,
            pady=10
        )

        tk.Label(
            panel,
            text="Barang yang dapat diproses laundry:",
            bg="white",
            fg=self.warna_teks,
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(
            panel,
            text="Handuk, bedcover, dan nampan",
            bg="white",
            fg="#64748b",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 15))

        tk.Button(
            panel,
            text="Proses Laundry",
            command=self.proses_laundry,
            bg=self.warna_utama,
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2"
        ).pack(fill="x")

    def proses_laundry(self):
        self.inventaris.proses_laundry()

        messagebox.showinfo(
            "Laundry Selesai",
            "Barang kotor telah dipindahkan ke stok bersih."
        )

        self.tampilkan_laundry()

    def tampilkan_penyiapan(self):
        self.bersihkan_area()
        self.buat_judul_halaman(
            "Penyiapan Kamar",
            "Pilih kamar yang telah selesai melalui proses housekeeping"
        )

        tabel = self.buat_tabel(
            ("Nomor Kamar", "Status", "Jumlah Tamu"),
            200
        )

        for kamar in self.inventaris.kamar:
            tabel.insert(
                "",
                "end",
                values=(
                    kamar.nomor,
                    kamar.status,
                    kamar.jumlah_tamu
                )
            )

        panel = tk.Frame(
            self.area_utama,
            bg=self.warna_latar
        )
        panel.pack(fill="x", padx=25, pady=(0, 20))

        tk.Label(
            panel,
            text="Nomor kamar:",
            bg=self.warna_latar,
            font=("Arial", 10)
        ).pack(side="left")

        self.input_kamar_disiapkan = tk.Entry(
            panel,
            width=15,
            font=("Arial", 10)
        )
        self.input_kamar_disiapkan.pack(
            side="left",
            padx=10
        )

        tk.Button(
            panel,
            text="Selesaikan Penyiapan",
            command=self.proses_penyiapan,
            bg="#16a34a",
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left")

    def proses_penyiapan(self):
        try:
            nomor = int(self.input_kamar_disiapkan.get())

            berhasil = self.inventaris.siapkan_kamar(nomor)

            if berhasil:
                messagebox.showinfo(
                    "Penyiapan Selesai",
                    "Kunci dikembalikan, coverbed diganti, "
                    "kamar telah dibersihkan, siap dipakai!"
                )
                self.tampilkan_penyiapan()
            else:
                messagebox.showwarning(
                    "Penyiapan Belum Berhasil",
                    "Kamar belum dapat disiapkan. Periksa status kamar dan stok perlengkapan."
                )

        except ValueError:
            messagebox.showwarning(
                "Input Tidak Valid",
                "Nomor kamar harus berupa angka."
            )


if __name__ == "__main__":
    root = tk.Tk()
    aplikasi = AplikasiHotel(root)
    root.mainloop()