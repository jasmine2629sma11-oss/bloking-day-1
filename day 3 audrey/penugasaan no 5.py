import turtle

screen = turtle.Screen()
screen.bgcolor("skyblue")
screen.title("Pemandangan Sederhana")

t = turtle.Turtle()
t.speed(0)

# ======================
# Matahari
# ======================
t.penup()
t.goto(200, 150)
t.pendown()
t.color("orange")
t.begin_fill()
t.circle(50)
t.end_fill()

# ======================
# Tanah
# ======================
t.penup()
t.goto(-400, -100)
t.pendown()
t.color("green")
t.begin_fill()
for i in range(2):
    t.forward(800)
    t.right(90)
    t.forward(300)
    t.right(90)
t.end_fill()

# ======================
# Rumah (Badan)
# ======================
t.penup()
t.goto(-50, -100)
t.pendown()
t.color("brown")
t.begin_fill()
for i in range(4):
    t.forward(150)
    t.left(90)
t.end_fill()

# ======================
# Atap Rumah
# ======================
t.penup()
t.goto(-50, 50)
t.pendown()
t.color("red")
t.begin_fill()
t.goto(25, 130)
t.goto(100, 50)
t.goto(-50, 50)
t.end_fill()

# ======================
# Pintu
# ======================
t.penup()
t.goto(10, -100)
t.pendown()
t.color("darkred")
t.begin_fill()
for i in range(2):
    t.forward(40)
    t.left(90)
    t.forward(70)
    t.left(90)
t.end_fill()

# ======================
# Pohon
# ======================
# Batang
t.penup()
t.goto(-200, -100)
t.pendown()
t.color("saddlebrown")
t.begin_fill()
for i in range(2):
    t.forward(30)
    t.left(90)
    t.forward(100)
    t.left(90)
t.end_fill()

# Daun
t.penup()
t.goto(-185, 0)
t.pendown()
t.color("darkgreen")
t.begin_fill()
t.circle(50)
t.end_fill()

turtle.done()