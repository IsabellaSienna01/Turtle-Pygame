import turtle

t = turtle.Turtle()

t.pensize(3)
t.color("red")
t.fillcolor("yellow")

t.begin_fill()

for _ in range(4):
    t.forward(120)
    t.right(90)

t.end_fill()

turtle.done()