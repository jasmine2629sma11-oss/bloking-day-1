import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Fibonacci Tree")

t = turtle.Turtle()
t.left(90)        # Menghadap ke atas
t.speed(0)
t.color("brown")
t.pensize(2)

# Fungsi Fibonacci
def fibonacci(n):
    if n <= 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Fungsi menggambar Fibonacci Tree
def fib_tree(n, length):
    if n == 0:
        return
    
    t.forward(length)
    
    # Cabang kanan
    t.right(30)
    fib_tree(n-1, length * 0.7)
    
    # Cabang kiri
    t.left(60)
    fib_tree(n-2, length * 0.7)
    
    # Kembali ke posisi awal cabang
    t.right(30)
    t.backward(length)

# Posisikan di bawah
t.penup()
t.goto(0, -250)
t.pendown()

# Panggil fungsi
fib_tree(7, 100)

turtle.done()