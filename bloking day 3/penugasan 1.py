import turtle

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)

# 1. Persegi Panjang
def persegi_panjang(panjang, lebar):
    for i in range(2):
        t.forward(panjang)
        t.right(90)
        t.forward(lebar)
        t.right(90)

# 2. Segitiga (sama sisi)
def segitiga(sisi):
    for i in range(3):
        t.forward(sisi)
        t.left(120)

# 3. Trapesium (sederhana)
def trapesium(atas, bawah, tinggi):
    t.forward(bawah)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(atas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)

# 4. Jajar Genjang
def jajar_genjang(panjang, sisi_miring, sudut):
    t.forward(panjang)
    t.left(sudut)
    t.forward(sisi_miring)
    t.left(180 - sudut)
    t.forward(panjang)
    t.left(sudut)
    t.forward(sisi_miring)
    t.left(180 - sudut)

# 5. Belah Ketupat
def belah_ketupat(sisi, sudut):
    for i in range(2):
        t.forward(sisi)
        t.left(sudut)
        t.forward(sisi)
        t.left(180 - sudut)

# ====== Pemanggilan Function ======

# Geser posisi agar tidak bertumpuk
t.penup()
t.goto(-200, 100)
t.pendown()
persegi_panjang(100, 50)

t.penup()
t.goto(0, 100)
t.pendown()
segitiga(80)

t.penup()
t.goto(-200, -50)
t.pendown()
trapesium(80, 120, 60)

t.penup()
t.goto(0, -50)
t.pendown()
jajar_genjang(100, 60, 60)

t.penup()
t.goto(200, 0)
t.pendown()
belah_ketupat(70, 60)

turtle.done()