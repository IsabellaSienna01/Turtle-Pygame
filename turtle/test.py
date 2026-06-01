import turtle

# Membuat layar (opsional tapi disarankan)
screen = turtle.Screen()
screen.title("Belajar Turtle")
screen.bgcolor("white")

# Membuat objek kura-kura
t = turtle.Turtle()
t.shape("turtle")  # Bentuk cursor: "arrow", "turtle", "circle", "square", "triangle", "classic"
t.speed(3)         # Kecepatan animasi (1 paling lambat, 10 cepat, 0 instan)

# Pergerakan Dasar
t.forward(100)     # Maju sejauh 100 pixel
t.backward(50)     # Mundur sejauh 50 pixel
t.right(90)        # Berputar ke kanan sebesar 90 derajat
t.left(45)         # Berputar ke kiri sebesar 45 derajat

turtle.done()      # Agar jendela tidak langsung tertutup saat selesai