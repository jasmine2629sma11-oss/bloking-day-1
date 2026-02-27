import turtle

# Setup layar
wn = turtle.Screen()
wn.bgcolor("white")

t = turtle.Turtle()
t.speed(3)
t.pensize(2)

# =========================
# 1. Persegi Panjang
# =========================
t.penup()
t.goto(-300, 100)
t.pendown()

for i in range(2):
    t.forward(120)
    t.right(90)
    t.forward(60)
    t.right(90)

t.write("Persegi Panjang", align="center", font=("Arial", 10, "normal"))


# =========================
# 2. Segitiga
# =========================
t.penup()
t.goto(-100, 100)
t.pendown()

for i in range(3):
    t.forward(100)
    t.left(120)

t.write("Segitiga", align="center", font=("Arial", 10, "normal"))


# =========================
# 3. Trapesium
# =========================
t.penup()
t.goto(100, 100)
t.pendown()

t.forward(120)
t.left(120)
t.forward(60)
t.left(60)
t.forward(80)
t.left(60)
t.forward(60)
t.left(120)

t.write("Trapesium", align="center", font=("Arial", 10, "normal"))


# =========================
# 4. Jajar Genjang
# =========================
t.penup()
t.goto(-200, -100)
t.pendown()

t.forward(120)
t.left(60)
t.forward(80)
t.left(120)
t.forward(120)
t.left(60)
t.forward(80)

t.write("Jajar Genjang", align="center", font=("Arial", 10, "normal"))


# =========================
# 5. Belah Ketupat
# =========================
t.penup()
t.goto(100, -100)
t.pendown()

for i in range(2):
    t.forward(80)
    t.left(60)
    t.forward(80)
    t.left(120)

t.write("Belah Ketupat", align="center", font=("Arial", 10, "normal"))

turtle.done()