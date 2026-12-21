import turtle

screen = turtle.Screen()
t=turtle.Turtle()

t.color("blue")
t.begin_fill()
for i in range(6):
    t.forward(100)
    t.left(60)
t.end_fill()
turtle.done()
