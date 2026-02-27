import turtle
import math

screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Logo SMK Prestasi Prima")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# =========================
# FUNGSI LINGKARAN
# =========================
def draw_circle(radius, color_fill, color_outline="black", pensize=2):
    t.color(color_outline)
    t.pensize(pensize)
    t.begin_fill()
    t.fillcolor(color_fill)
    t.circle(radius)
    t.end_fill()

# =========================
# LINGKARAN LUAR PUTIH
# =========================
t.penup()
t.goto(0, -200)
t.pendown()
draw_circle(200, "white", "black", 5)

# =========================
# LINGKARAN DALAM BIRU
# =========================
t.penup()
t.goto(0, -160)
t.pendown()
draw_circle(160, "#243B6B", "black", 3)

# =========================
# FUNGSI TEKS MELINGKAR
# =========================
def write_circle_text(text, radius, start_angle):
    t.penup()
    t.setheading(0)
    t.goto(0,0)
    t.setheading(start_angle)
    t.forward(radius)
    t.setheading(start_angle + 90)

    for char in text:
        t.write(char, align="center", font=("Arial", 12, "bold"))
        t.penup()
        t.backward(10)
        t.right(8)
        t.forward(10)

# =========================
# TEKS ATAS & BAWAH
# =========================
write_circle_text("SEKOLAH MENENGAH KEJURUAN", 180, 110)
write_circle_text("PRESTASI PRIMA", 180, -70)

# =========================
# BINTANG KIRI & KANAN
# =========================
def draw_star(x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("black")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

draw_star(-150, 0, 20)
draw_star(130, 0, 20)

# =========================
# IKON TANGAN (VERSI SEDERHANA)
# =========================
t.penup()
t.goto(0, -40)
t.pendown()
t.color("white")
t.pensize(6)

# outline tangan
t.begin_fill()
t.fillcolor("red")
t.goto(0, 60)
t.goto(20, 60)
t.goto(20, 10)
t.goto(40, 10)
t.goto(40, -40)
t.goto(-40, -40)
t.goto(-40, 10)
t.goto(-20, 10)
t.goto(-20, 60)
t.goto(0, 60)
t.end_fill()

# lingkaran jari atas
t.penup()
t.goto(0, 80)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(25)
t.end_fill()

turtle.done()