import turtle as tt

scr = tt.Screen()
scr.title("Neoni")
scr.bgcolor("black")
b = tt.Turtle()
b.speed("fastest")
b.hideturtle()
c = ["red", "orange", "yellow", "lightgreen", "lightblue", "indigo", "violet"]

for i in range(80):
    b.color(c[i % len(c)])
    b.width(2)
    b.forward(i * 2)
    b.right(91)

b.penup()
b.goto(0, -60)
b.setheading(90)
b.pendown()
b.color("green", "darkgreen")
b.begin_fill()

for i in range(5):
    b.forward(130)
    b.right(144)
b.end_fill()

b.penup()
b.goto(0, 0)
b.pendown()
pc = ["cyan", "lime", "purple", "orange", "deeppink"]

for i in range(36):
    b.color(pc[i % len(pc)], pc[(i + 2) % len(pc)])
    b.begin_fill()

    for j in range(4):
        b.forward(55)
        b.right(90)
    b.end_fill()
    b.right(10)

tt.done()