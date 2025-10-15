import turtle
import math
screen = turtle.Screen()
screen.title('Ornament')
screen.setup(1000, 800)
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()

def flower(x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("#ffd1dc")
    t.begin_fill()
    t.circle(size * 0.25)
    t.end_fill()
    for i in range(6):
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.setheading(i * 60)
        t.fillcolor("#ffb7c5")
        t.begin_fill()
        t.forward(size)
        t.left(45)
        t.forward(size * 0.6)
        t.left(90)
        t.forward(size * 0.6)
        t.left(45)
        t.forward(size)
        t.end_fill()

def circle(x, y, radius, color):
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def triangle(x, y, size, color):
    t.penup()
    t.goto(x, y - size / 3)
    t.pendown()
    t.setheading(0)
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()

circle_colors = ["#e8f4f8", "#f0e8ff", "#fff0f5"]
triangle_colors = ["#d4f0f0", "#e8d4f8", "#f8d4e8"]

flower(0, 0, 40)

for i in range(8):
    angle = i * 45
    rad = math.radians(angle)
    x = 120 * math.cos(rad)
    y = 120 * math.sin(rad)
    flower(x, y, 30)

for i in range(12):
    angle = i * 30
    rad = math.radians(angle)
    x = 200 * math.cos(rad)
    y = 200 * math.sin(rad)
    triangle(x, y, 30, triangle_colors[i % len(triangle_colors)])

for i in range(16):
    angle = i * 22.5
    rad = math.radians(angle)
    x = 280 * math.cos(rad)
    y = 280 * math.sin(rad)
    circle(x, y, 15, circle_colors[i % len(circle_colors)])

screen.update()
turtle.done()