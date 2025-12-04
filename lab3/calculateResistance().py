# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate Resistance using a function and main()
# URL - https://byjus.com/physics/ohms-law/
# Author: Byjus | Date Written: April 2013 | Date Accessed: 9-11-2025

def calculateResistance(current, voltage):
    """
    Calculate resistance using Ohm's Law: R = V / I.

    Citation: Byjus - Ohm's Law
    Source: https://byjus.com/physics/ohms-law/
    Accessed: 9-11-2025
    """
    return voltage / current


def main():
    a = int(input("Enter value of  'Current': "))
    b = int(input("Enter value of 'Voltage': "))
    answer = calculateResistance(a, b)
    print("The resistance is:", answer)


if __name__ == "__main__":
    main()