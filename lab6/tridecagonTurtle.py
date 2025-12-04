# Aarush Pathuri 9-21-2025
# Lab Week 3 - Draw a regular tridecagon (13-sided polygon) using turtle graphics
# URL - https://www.mathopenref.com/polygonregular.html
# Author: Math Open Reference
# Date Written: Not Listed
# Date Accessed: 9-25-2025

import turtle

def tridecagonTurtle(s, x, y, t):

    exterior_angle = 360 / 13
    
    t.penup()
    t.goto(x, y)
    t.pendown()
    
    for i in range(13):
        t.forward(s)
        t.left(exterior_angle)

def main():
    s = int(input("Enter the length of each side (s): "))
    x = int(input("Enter the x-coordinate of the starting position: "))
    y = int(input("Enter the y-coordinate of the starting position: "))
    
    t = turtle.Turtle()
    
    tridecagonTurtle(s, x, y, t)
    
    turtle.done()

if __name__ == "__main__":
    main()
