import turtle

# Membuat turtle
t = turtle.Turtle()

# Posisi awal
print("Posisi awal :", t.pos())
print("X awal      :", t.xcor())
print("Y awal      :", t.ycor())
print("Heading awal:", t.heading())

# Pindah ke koordinat tertentu
t.setpos(100, 50)
print("\nSetelah setpos(100, 50)")
print("Posisi :", t.pos())

# Mengubah koordinat X saja
t.setx(200)
print("\nSetelah setx(200)")
print("Posisi :", t.pos())
print("X      :", t.xcor())

# Mengubah koordinat Y saja
t.sety(150)
print("\nSetelah sety(150)")
print("Posisi :", t.pos())
print("Y      :", t.ycor())

# Mengubah arah
t.left(90)
print("\nSetelah left(90)")
print("Heading:", t.heading())

# Menghitung jarak ke titik asal
jarak = t.distance(0, 0)
print("\nJarak ke (0,0):", jarak)

# Kembali ke home
t.home()
print("\nSetelah home()")
print("Posisi :", t.pos())
print("X      :", t.xcor())
print("Y      :", t.ycor())
print("Heading:", t.heading())

turtle.done()