# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate Current using a function and main()
# URL - https://byjus.com/physics/ohms-law/
# Author: Byjus | Date Written: April 2013 | Date Accessed: 9-11-2025

def calculateCurrent(resistance, voltage):
    """
    Calculate current using Ohm's Law: I = V / R.

    Citation: Byjus - Ohm's Law
    Source: https://byjus.com/physics/ohms-law/
    Accessed: 9-11-2025
    """
    return voltage / resistance


def main():
    a = int(input("Enter value of  'Resistance': "))
    b = int(input("Enter value of 'Voltage': "))
    answer = calculateCurrent(a, b)
    print("The current is:", answer)


if __name__ == "__main__":
    main()