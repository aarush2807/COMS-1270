# Aarush Pathuri 10-02-2025
# Lab Week 4 - Draw multiple regular tridecagons (13-sided polygons) using turtle graphics
# This script draws multiple tridecagons in a line with specified spacing

import turtle


def tridecagonTurtle(s, x, y, t):

    exterior_angle = 360 / 13
    
    t.penup()
    t.goto(x, y)
    t.pendown()
    
    for i in range(13):
        t.forward(s)
        t.left(exterior_angle)


def drawMultipleTridecagons(s, x, y, nr, sr, t):
   
    for i in range(nr):
        current_x = x + (i * sr)
        tridecagonTurtle(s, current_x, y, t)


def main():
    s = int(input("Enter the length of each side (s): "))
    x = int(input("Enter the x-coordinate of the first tridecagon: "))
    y = int(input("Enter the y-coordinate of the first tridecagon: "))
    nr = int(input("Enter the number of tridecagon repetitions (nr): "))
    sr = int(input("Enter the amount of space between repetitions (sr): "))
    
    screen = turtle.Screen()
    t = turtle.Turtle()
    
    drawMultipleTridecagons(s, x, y, nr, sr, t)
    
    turtle.done()


if __name__ == "__main__":
    main()
