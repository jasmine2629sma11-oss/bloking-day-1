import turtle
import math

screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.pensize(2)

# =========================
# FUNCTION BANGUN DATAR
# =========================

def persegi_panjang(x, y, p, l, warna):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(2):
        t.forward(p)
        t.right(90)
        t.forward(l)
        t.right(90)
    t.end_fill()

def segitiga(x, y, sisi, warna):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(3):
        t.forward(sisi)
        t.left(120)
    t.end_fill()

def trapesium(x, y, a, b, tinggi, warna):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(warna)
    t.begin_fill()
    t.forward(a)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(b)
    t.left(60)
    t.forward(tinggi)
    t.end_fill()

def jajar_genjang(x, y, p, l, warna):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(warna)
    t.begin_fill()
    t.forward(p)
    t.left(60)
    t.forward(l)
    t.left(120)
    t.forward(p)
    t.left(60)
    t.forward(l)
    t.end_fill()

def segilima(x, y, sisi, warna):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(5):
        t.forward(sisi)
        t.left(72)
    t.end_fill()

# =========================
# 2. BANGUN DATAR BERWARNA
# =========================

persegi_panjang(-350, 200, 120, 60, "red")
segitiga(-150, 200, 100, "yellow")
trapesium
