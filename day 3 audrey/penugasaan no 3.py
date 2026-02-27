import turtle

# Setup layar
screen = turtle.Screen()
screen.title("Bendera Indonesia")
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)
t.pensize(2)

# Ukuran bendera
panjang = 300
tinggi = 200

# Pindah ke posisi awal
t.penup()
t.goto(-150, 100)
t.pendown()

# =====================
# Bagian Merah (atas)
# =====================
t.fillcolor("red")
t.begin_fill()

for i in range(2):
    t.forward(panjang)
    t.right(90)
    t.forward(tinggi / 2)
    t.right(90)

t.end_fill()

# =====================
# Bagian Putih (bawah)
# =====================
t.right(90)
t.forward(tinggi / 2)
t.left(90)

t.fillcolor("white")
t.begin_fill()

for i in range(2):
    t.forward(panjang)
    t.right(90)
    t.forward(tinggi / 2)
    t.right(90)

t.end_fill()

# =====================
# Tiang Bendera
# =====================
t.penup()
t.goto(-170, 120)
t.pendown()
t.color("brown")
t.pensize(5)
t.right(90)
t.forward(260)

turtle.done()