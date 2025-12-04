# Name: Aarush Pathuri
# Date: 10/15/2025
# Lab: 6
# Description: This program 
#Citation: https://runestone.academy/ns/books/published/iowastateuniversity_thinkcspy_fall25/Strings/TurtlesandStringsandLSystems.html
#This citation provides the code for the program that draws using the L() system. 
import random
import turtle
import tridecagonTurtle
def createLSystem(numIters,axiom):
    startString = axiom
    endString = ""
    for i in range(numIters):
        endString = processString(startString)
        startString = endString

    return endString

def processString(oldStr):
    newstr = ""
    for ch in oldStr:
        newstr = newstr + applyRules(ch)

    return newstr

def applyRules(ch):
    newstr = ""
    if ch == 'F':
        newstr = 'F-F++F-F+T+P+F--F'   # Rule 1
    else:
        newstr = ch    # no rules apply so keep the character

    return newstr

def drawLsystem(aTurtle, instructions, angle, distance):
    for cmd in instructions:
        if cmd == 'F':
            aTurtle.forward(distance)
        elif cmd == 'B':
            aTurtle.backward(distance)
        elif cmd == '+':
            aTurtle.right(angle)
        elif cmd == '-':
            aTurtle.left(angle)
        elif cmd == 'T':
            tridecagonTurtle.tridecagonTurtle(distance, aTurtle.xcor(), aTurtle.ycor(), aTurtle)
        elif cmd == 'P':
            x = random.randint(-300,300)
            y = random.randint(-300,300)
            aTurtle.penup()
            aTurtle.goto(x,y)
            aTurtle.pendown()


def main():
    inst = createLSystem(4, "F")   # create the string
    print(inst)
    t = turtle.Turtle()            # create the turtle
    wn = turtle.Screen()

    t.up()
    t.back(200)
    t.down()
    t.speed(9)
    drawLsystem(t, inst, 60, 5)   # draw the picture
                                  # angle 60, segment length 5
    wn.exitonclick()

main()
