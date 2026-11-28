import tkinter as tk
from tkinter import messagebox


# ==============================
# OOP I: CLASS WISATA
# ==============================
class Wisata:
    def __init__(self, nama, jumlah, tiket, parkir, makan, tambahan):
        self.nama = nama
        self.jumlah = jumlah
        self.tiket = tiket
        self.parkir = parkir
        self.makan = makan
        self.tambahan = tambahan

    def hitung_total(self):
        biaya = [
            self.tiket * self.jumlah,
            self.parkir,
            self.makan * self.jumlah,
            self.tambahan
        ]

        total = 0
        for item in biaya:
            total += item

        return total


# ==============================
# OOP II: INHERITANCE
# ==============================
class Estimasi(Wisata):
    def hitung_per_orang(self):
        return self.hitung_total() / self.jumlah


# ==============================
# DATA STACK DAN QUEUE
# ==============================
stack = []
queue = []


# ==============================
# GUI UTAMA
# ==============================
root = tk.Tk()
root.title("Wayplan - Estimasi Biaya Wisata")
root.geometry("1100x720")
root.minsize(900, 600)
root.configure(bg="#EAF4FF")


# ==============================
# HEADER
# ==============================
header = tk.Frame(root, bg="#205987", height=75)
header.pack(fill="x")

tk.Label(
    header, text="✈ WAYPLAN",
    font=("Arial", 22, "bold"),
    bg="#205987", fg="white"
).pack(side="left", padx=25, pady=15)

tk.Label(
    header, text="Rencanakan wisata, hitung biayanya!",
    font=("Arial", 12),
    bg="#205987", fg="white"
).pack(side="right", padx=25)


# ==============================
# BANNER
# ==============================
banner = tk.Frame(root, bg="#C6E6FF", height=100)
banner.pack(fill="x", padx=20, pady=15)

tk.Label(
    banner, text="Rencanakan Perjalananmu!",
    font=("Arial", 20, "bold"),
    bg="#C6E6FF", fg="#174E80"
).pack(pady=(15, 5))

tk.Label(
    banner, text="Masukkan biaya wisata dan ketahui estimasi per orang.",
    font=("Arial", 11),
    bg="#C6E6FF", fg="#275B86"
).pack(pady=(0, 15))


# ==============================
# PANEL UTAMA
# ==============================
main = tk.Frame(root, bg="#EAF4FF")
main.pack(fill="both", expand=True, padx=20)


# ==============================
# PANEL INPUT
# ==============================
input_frame = tk.LabelFrame(
    main, text="Input Data Perjalanan",
    font=("Arial", 12, "bold"),
    bg="white", padx=15, pady=10
)
input_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))


fields = [
    "Destinasi Wisata",
    "Jumlah Pengunjung",
    "Harga Tiket / Orang",
    "Biaya Parkir",
    "Biaya Makan / Orang",
    "Biaya Tambahan"
]

entries = {}

for field in fields:
    tk.Label(
        input_frame, text=field,
        font=("Arial", 10, "bold"),
        bg="white", fg="#274D70"
    ).pack(anchor="w", pady=(7, 2))

    entry = tk.Entry(input_frame, font=("Arial", 11))
    entry.pack(fill="x", pady=2)

    entries[field] = entry


# ==============================
# PANEL HASIL
# ==============================
result_frame = tk.LabelFrame(
    main, text="Hasil Estimasi",
    font=("Arial", 12, "bold"),
    bg="white", padx=15, pady=15
)
result_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))


total_label = tk.Label(
    result_frame, text="Total Biaya\nRp0",
    font=("Arial", 20, "bold"),
    bg="#DCEEFF", fg="#205987",
    pady=25
)
total_label.pack(fill="x", pady=10)


person_label = tk.Label(
    result_frame, text="Estimasi per Orang\nRp0",
    font=("Arial", 20, "bold"),
    bg="#E1F5E9", fg="#166534",
    pady=25
)
person_label.pack(fill="x", pady=10)


tk.Label(
    result_frame,
    text="Yuk, rencanakan perjalananmu\nbersama Wayplan!",
    font=("Arial", 12),
    bg="white", fg="#205987"
).pack(pady=25)


# ==============================
# FUNCTION HITUNG
# ==============================
def hitung():
    try:
        nama = entries["Destinasi Wisata"].get().strip()
        jumlah = int(entries["Jumlah Pengunjung"].get())
        tiket = int(entries["Harga Tiket / Orang"].get())
        parkir = int(entries["Biaya Parkir"].get())
        makan = int(entries["Biaya Makan / Orang"].get())
        tambahan = int(entries["Biaya Tambahan"].get())

        # Pengkondisian
        if nama == "" or jumlah <= 0:
            messagebox.showerror(
                "Kesalahan", "Nama wisata dan jumlah orang harus valid!"
            )
            return

        if min(tiket, parkir, makan, tambahan) < 0:
            messagebox.showerror(
                "Kesalahan", "Biaya tidak boleh bernilai negatif!"
            )
            return

        # Membuat objek
        data = Estimasi(
            nama, jumlah, tiket, parkir, makan, tambahan
        )

        total = data.hitung_total()
        per_orang = data.hitung_per_orang()

        # Stack dan Queue
        stack.append(total)
        queue.append(nama)

        # Menampilkan hasil
        total_label.config(
            text=f"Total Biaya\nRp{total:,.0f}"
        )

        person_label.config(
            text=f"Estimasi per Orang\nRp{per_orang:,.0f}"
        )

        # Riwayat perhitungan
        history.insert(
            tk.END,
            f"{nama} | {jumlah} orang | Total Rp{total:,.0f} | Per orang Rp{per_orang:,.0f}"
        )

    except ValueError:
        messagebox.showerror(
            "Kesalahan", "Pastikan semua kolom diisi dengan angka yang benar!"
        )


# ==============================
# FUNCTION RESET
# ==============================
def reset():
    for entry in entries.values():
        entry.delete(0, tk.END)

    total_label.config(text="Total Biaya\nRp0")
    person_label.config(text="Estimasi per Orang\nRp0")


# ==============================
# TOMBOL
# ==============================
tk.Button(
    input_frame, text="Hitung Estimasi",
    command=hitung,
    bg="#205987", fg="white",
    font=("Arial", 11, "bold"),
    pady=8
).pack(fill="x", pady=(15, 5))

tk.Button(
    input_frame, text="Reset",
    command=reset,
    bg="#DCEEFF", fg="#205987",
    font=("Arial", 10, "bold"),
    pady=6
).pack(fill="x", pady=5)


# ==============================
# RIWAYAT
# ==============================
history_frame = tk.LabelFrame(
    root, text="Riwayat Perhitungan",
    font=("Arial", 11, "bold"),
    bg="white", padx=10, pady=10
)
history_frame.pack(fill="x", padx=20, pady=15)

history = tk.Listbox(
    history_frame, height=4,
    font=("Arial", 10)
)
history.pack(fill="x")


# ==============================
# FOOTER
# ==============================
tk.Label(
    root, text="Wayplan | Plan your trip, know your budget.",
    bg="#EAF4FF", fg="#65809A",
    font=("Arial", 9)
).pack(pady=(0, 10))


# ==============================
# MENJALANKAN APLIKASI
# ==============================
root.mainloop()