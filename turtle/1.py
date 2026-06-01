import turtle
import time

t = turtle.Turtle()

t.forward(100)    # maju 100 piksel
t.right(90)       # putar kanan 90°
t.forward(50)     # maju 50 piksel

t.penup()         # angkat pena
t.goto(-100, 100) # pindah tanpa menggambar

t.pendown()       # turunkan pena
t.left(90)        # putar kiri 90°
t.forward(80)     # gambar garis sepanjang 80 piksel

turtle.done()