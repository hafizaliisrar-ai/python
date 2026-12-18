import turtle

t=turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

colors =["pink", "yellow", "blue", "green", "orange", "purple"]

for i in range(12):
    t.color(colors[i%6])
    t.begin_fill()
    t.circle(70,60)
    t.left(120)
    t.circle(70,60)
    t.end_fill()
    t.right(30)

t.penup()
t.goto(0,-20)
t.pendown()
t.color("yellow")
t.begin_fill()
t.circle(20)
t.end_fill()

turtle.done()

