import turtle
t = turtle.Turtle()
# Persegi
# for i in range(4):
#     t.forward(100)
#     t.right(90)

# Persegi Panjang
# for i in range(2):
#     t.forward(150)
#     t.right(90)
#     t.forward(80)
#     t.right(90)

# Segitiga
# for i in range(3):
#     t.forward(100)
#     t.left(120)


#segilima
# for i in range(5):
#     t.forward(100)
#     t.left(72)

#segi-n
# n = 8
# for i in range(n):
#     t.forward(50)
#     t.right(360 / n)

#bintang
# for i in range(5):
#     t.forward(150)
#     t.right(144)

# Menggambar Segienam (Hexagon)
for i in range(6):
    t.forward(100)
    t.left(60) # Sudut = 360 / 6 = 60 derajat

for i in range(36): # Menggambar 36 persegi
    for j in range(4): # Inner loop: menggambar 1 buah persegi
        t.forward(100)
        t.right(90)
    t.right(10) # Putar 10 derajat sebelum menggambar persegi berikutnya (360 / 36 = 10)


turtle.done()