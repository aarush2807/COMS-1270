# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate the Circumference of a Circle using a function and main()
# URL - https://byjus.com/maths/circumfrence-of-circle/
# Author: Byjus | Date Written: Not Listed | Date Accessed: 9-11-2025

def circleCircumference(radius):
    """
    Calculate the circumference of a circle using C = 2 * pi * r.

    Citation: "Circumference of Circle" by Byjus
    Source: https://byjus.com/maths/circumfrence-of-circle/
    Accessed: 9-11-2025
    """
    pi = 3.14
    return 2 * pi * radius


def main():
    a = int(input("Enter value of Radius: "))
    answer = circleCircumference(a)
    print("The Circumfrence of Circle is:", answer)


if __name__ == "__main__":
    main()