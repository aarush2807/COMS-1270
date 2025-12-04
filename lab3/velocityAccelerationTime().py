# Aarush Pathuri 9-17-2025
# Lab Week 3 - Calculate Velocity using a function and main()
# URL - https://byjus.com/velocity-formula/
# Author: Byjus | Date Written: N/A | Date Accessed: 9-17-2025

def velocityAccelerationTime(acceleration, time_seconds):
    """
    Calculate final velocity using v = a * t (starting from rest).

    Citation: Byjus - Velocity Formula
    Source: https://byjus.com/velocity-formula/
    Accessed: 9-17-2025
    """
    return acceleration * time_seconds


def main():
    a = int(input("Enter value of 'Acceleration in m/s^2': "))
    b = int(input("Enter value of 'Time in seconds': "))
    answer = velocityAccelerationTime(a, b)
    print("The final Velocity is:", answer, "m/s.")


if __name__ == "__main__":
    main()