# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate Voltage using a function and main()
# URL - https://byjus.com/physics/ohms-law/
# Author: Byjus | Date Written: April 2013 | Date Accessed: 9-11-2025

def calculateVoltage(current, resistance):
    """
    Calculate voltage using Ohm's Law: V = I * R.

    Citation: Byjus - Ohm's Law
    Source: https://byjus.com/physics/ohms-law/
    Accessed: 9-11-2025
    """
    return current * resistance


def main():
    a = int(input("Enter value of  'Current': "))
    b = int(input("Enter value of 'Resistance': "))
    answer = calculateVoltage(a, b)
    print("The voltage is:", answer)


if __name__ == "__main__":
    main()