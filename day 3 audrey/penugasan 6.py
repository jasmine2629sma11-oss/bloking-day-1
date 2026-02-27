import tkinter as tk
import math

# =========================
# SETUP WINDOW
# =========================
size = 800
root = tk.Tk()
root.title("Logo SMK Prestasi Prima")

canvas = tk.Canvas(root, width=size, height=size, bg="white")
canvas.pack()

center = size // 2

# =========================
# LINGKARAN
# =========================
canvas.create_oval(50, 50, size-50, size-50, width=8)  # ring luar
canvas.create_oval(150, 150, size-150, size-150, fill="#1e3264")  # biru tengah

# =========================
# FUNGSI TEKS MELINGKAR
# =========================
def teks_melingkar(teks, radius, atas=True):
    total_angle = 140
    step = total_angle / (len(teks)-1)

    if atas:
        start_angle = -90 - total_angle/2
    else:
        start_angle = 90 - total_angle/2

    for i, huruf in enumerate(teks):
        angle = start_angle + i * step
        rad = math.radians(angle)

        x = center + radius * math.cos(rad)
        y = center + radius * math.sin(rad)

        canvas.create_text(
            x, y,
            text=huruf,
            angle=angle+90 if atas else angle-90,
            font=("Arial", 18, "bold")
        )

# =========================
# TAMBAH TEKS
# =========================
teks_melingkar("SEKOLAH MENENGAH KEJURUAN", 300, atas=True)
teks_melingkar("PRESTASI PRIMA", 300, atas=False)

# Bintang kiri kanan
canvas.create_text(120, center, text="★", font=("Arial", 30, "bold"))
canvas.create_text(size-120, center, text="★", font=("Arial", 30, "bold"))

# =========================
# ICON TANGAN SEDERHANA
# =========================
# Telapak
canvas.create_rectangle(360, 420, 440, 650, fill="red", outline="white", width=4)

# Jari telunjuk
canvas.create_rectangle(385, 300, 415, 420, fill="red", outline="white", width=4)

# Lingkaran putih atas
canvas.create_oval(360, 250, 440, 330, fill="white", width=3)

# Titik hitam tengah
canvas.create_oval(385, 275, 415, 305, fill="black")

root.mainloop()
























































































































































































































