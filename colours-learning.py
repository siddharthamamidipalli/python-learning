import turtle
import random

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

colors = ["red", "blue", "green", "purple", "orange", "yellow"]

for i in range(200):
    t.color(random.choice(colors))
    t.forward(i * 2)
    t.left(59)

turtle.done()