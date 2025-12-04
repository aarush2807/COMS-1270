# Aarush Pathuri 10-02-2025
# Lab Week 4 - Test module for calculation functions
# This script provides a menu interface to test various calculation functions

import myShapes
import myPhysics
import myOhmsLaw
import myFinances


def getTwoInputs():
    a = int(input("Enter first integer: "))
    b = int(input("Enter second integer: "))
    return a, b


def getOneInput():
    a = int(input("Enter integer: "))
    return a


def getFourInputs():
    a = float(input("Enter periodic interest rate (%): "))
    b = int(input("Enter number of periods per year: "))
    c = float(input("Enter principal amount: "))
    d = int(input("Enter number of years: "))
    return a, b, c, d


def main():
    running = True
    
    while running:
        print("\n=== Calculation Test Menu ===")
        print("Shape Functions:")
        print("  [1] Area of Rectangle")
        print("  [2] Rectangle Perimeter")
        print("  [3] Area of Circle")
        print("  [4] Circle Circumference")
        print("Physics Functions:")
        print("  [5] Distance (Speed * Time)")
        print("  [6] Velocity (Acceleration * Time)")
        print("Ohm's Law Functions:")
        print("  [7] Calculate Voltage")
        print("  [8] Calculate Resistance")
        print("  [9] Calculate Current")
        print("Finance Functions:")
        print("  [10] Annual Percentage Rate")
        print("  [11] Compound Amount")
        print("  [q] Quit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            width, height = getTwoInputs()
            answer = myShapes.areaOfRectangle(width, height)
            print("The area of the Rectangle is:", answer)
            
        elif choice == "2":
            width, height = getTwoInputs()
            answer = myShapes.rectanglePerimeter(width, height)
            print("The perimeter of the Rectangle is:", answer)
            
        elif choice == "3":
            radius = getOneInput()
            answer = myShapes.areaOfCircle(radius)
            print("The Area of Circle is:", answer)
            
        elif choice == "4":
            radius = getOneInput()
            answer = myShapes.circleCircumference(radius)
            print("The Circumfrence of Circle is:", answer)
            
        elif choice == "5":
            speed, time = getTwoInputs()
            answer = myPhysics.distanceSpeedTime(speed, time)
            print("The Distance traveled is:", answer, "miles.")
            
        elif choice == "6":
            acceleration, time = getTwoInputs()
            answer = myPhysics.velocityAccelerationTime(acceleration, time)
            print("The final Velocity is:", answer, "m/s.")
            
        elif choice == "7":
            current, resistance = getTwoInputs()
            answer = myOhmsLaw.calculateVoltage(current, resistance)
            print("The voltage is:", answer)
            
        elif choice == "8":
            current, voltage = getTwoInputs()
            answer = myOhmsLaw.calculateResistance(current, voltage)
            print("The resistance is:", answer)
            
        elif choice == "9":
            resistance, voltage = getTwoInputs()
            answer = myOhmsLaw.calculateCurrent(resistance, voltage)
            print("The current is:", answer)
            
        elif choice == "10":
            rate, periods = getTwoInputs()
            answer = myFinances.annualPercentageRate(rate, periods)
            print("The Annual Percentage Rate is:", answer, "%.")
            
        elif choice == "11":
            rate, periods, principal, years = getFourInputs()
            answer = myFinances.compoundAmount(rate, periods, principal, years)
            print("The final Compound Amount is:", "$" + str(answer))
            
        elif choice == "q":
            print("Goodbye!")
            running = False
            
        else:
            print("ERROR: Please enter a valid choice")


if __name__ == "__main__":
    main()
