import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime

TARIF_PER_JAM = 2000

def hitung_biaya():
    try:
        masuk = datetime.strptime(entry_masuk.get(), "%H:%M")
        keluar = datetime.strptime(entry_keluar.get(), "%H:%M")

        selisih = keluar - masuk
        jam = selisih.total_seconds() / 3600

        if jam <= 0:
            messagebox.showerror("Error", "Waktu keluar harus lebih besar!")
            return

        biaya = int(jam * TARIF_PER_JAM)
        entry_biaya.delete(0, tk.END)
        entry_biaya.insert(0, str(biaya))

    except ValueError:
        messagebox.showerror("Error", "Format waktu harus HH:MM")

def tambah_data():
    nopol = entry_nopol.get()
    masuk = entry_masuk.get()
    keluar = entry_keluar.get()
    biaya = entry_biaya.get()

    if not nopol or not biaya:
        messagebox.showwarning("Warning", "Data belum lengkap!")
        return

    # Tambah ke list terakhir keluar
    tree_terakhir.insert("", tk.END, values=(nopol, masuk, keluar, biaya))

    # Tambah ke list bayar terbesar (jika biaya > 10000 misalnya)
    if int(biaya) >= 10000:
        tree_terbanyak.insert("", tk.END, values=(nopol, masuk, keluar, biaya))

    # Reset input
    entry_nopol.delete(0, tk.END)
    entry_masuk.delete(0, tk.END)
    entry_keluar.delete(0, tk.END)
    entry_biaya.delete(0, tk.END)

# Window
window = tk.Tk()
window.title("Aplikasi Parkir Kelompok 6")
window.geometry("800x500")

# ====== FRAME INPUT ======
frame_input = ttk.Frame(window, padding=10)
frame_input.pack(side=tk.LEFT, fill=tk.Y)

ttk.Label(frame_input, text="Cari Nopol").grid(row=0, column=0, sticky="w")
entry_cari = ttk.Entry(frame_input, width=15)
entry_cari.grid(row=0, column=1)

ttk.Label(frame_input, text="No Plat Polisi").grid(row=1, column=0, sticky="w")
entry_nopol = ttk.Entry(frame_input)
entry_nopol.grid(row=1, column=1)

ttk.Label(frame_input, text="Waktu Masuk (HH:MM)").grid(row=2, column=0, sticky="w")
entry_masuk = ttk.Entry(frame_input)
entry_masuk.grid(row=2, column=1)

ttk.Label(frame_input, text="Waktu Keluar (HH:MM)").grid(row=3, column=0, sticky="w")
entry_keluar = ttk.Entry(frame_input)
entry_keluar.grid(row=3, column=1)

ttk.Label(frame_input, text="Biaya").grid(row=4, column=0, sticky="w")
entry_biaya = ttk.Entry(frame_input)
entry_biaya.grid(row=4, column=1)

ttk.Button(frame_input, text="Hitung", command=hitung_biaya).grid(row=5, column=0, pady=5)
ttk.Button(frame_input, text="Simpan", command=tambah_data).grid(row=5, column=1, pady=5)

# ====== FRAME TARIF ======
frame_tarif = ttk.Frame(window, padding=10)
frame_tarif.pack(side=tk.TOP, fill=tk.X)

label_tarif = tk.Label(frame_tarif, text="Biaya Per Jam\nRp. 2.000",
                       font=("Arial", 20, "bold"), fg="red")
label_tarif.pack()

# ====== FRAME LIST ======
frame_list = ttk.Frame(window, padding=10)
frame_list.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)

# List terakhir keluar
ttk.Label(frame_list, text="List Pelanggan Urut Terakhir Keluar").grid(row=0, column=0)
tree_terakhir = ttk.Treeview(frame_list, columns=("nopol", "masuk", "keluar", "biaya"),
                             show="headings", height=6)
for col in ("nopol", "masuk", "keluar", "biaya"):
    tree_terakhir.heading(col, text=col.capitalize())
tree_terakhir.grid(row=1, column=0, padx=10)

# List bayar terbesar
ttk.Label(frame_list, text="List Pelanggan Banyak Bayar").grid(row=0, column=1)
tree_terbanyak = ttk.Treeview(frame_list, columns=("nopol", "masuk", "keluar", "biaya"),
                              show="headings", height=6)
for col in ("nopol", "masuk", "keluar", "biaya"):
    tree_terbanyak.heading(col, text=col.capitalize())
tree_terbanyak.grid(row=1, column=1, padx=10)

window.mainloop()