# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate the Area of a Circle using a function and main()
# URL - https://byjus.com/maths/area-of-circle/
# Author: Byjus | Date Written: Not Listed | Date Accessed: 9-11-2025

def areaOfCircle(radius):
    """
    Calculate the area of a circle using A = pi * r^2.

    Citation: "Area of Circle" by Byjus
    Source: https://byjus.com/maths/area-of-circle/
    Accessed: 9-11-2025
    """
    pi = 3.14
    return pi * radius * radius


def main():
    a = int(input("Enter value of Radius: "))
    answer = areaOfCircle(a)
    print("The Area of Circle is:", answer)


if __name__ == "__main__":
    main()