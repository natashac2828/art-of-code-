#myfunctions.py

import turtle

bob = turtle.Turtle()

def polygon(c, sides, distance):
    bob.color(c)
    angle = 360/sides
    bob.begin_fill()
    for times in range(sides):
        bob.forward(distance)
        bob.left(angle)
    bob.end_fill()

def jump(x,  y):
    bob.penup()
    bob.goto(x, y)
    bob.pendown()

def pinksquare():
    jump(-200, 200)
    c = (250, 0, 100)
    polygon(c, 4, 200)

