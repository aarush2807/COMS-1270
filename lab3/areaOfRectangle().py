# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate the Area of a Rectangle using a function and main()
# URL - https://math.stackexchange.com/questions/350383/formal-proof-that-area-of-a-rectangle-is-ab
# Author: Americo Taverez | Date Written: April 2013 | Date Accessed: 9-11-2025

def areaOfRectangle(width, height):
    """
    Calculate the area of a rectangle.

    Citation: "Formal proof that area of a rectangle is a*b" by Americo Taverez
    Source: https://math.stackexchange.com/questions/350383/formal-proof-that-area-of-a-rectangle-is-ab
    Accessed: 9-11-2025
    """
    return width * height


def main():
    a = int(input("Enter value of  'Side 1 ': "))
    b = int(input("Enter value of 'Side 2 ': "))
    answer = areaOfRectangle(a, b)
    print("The area of the Rectangle is:", answer)


if __name__ == "__main__":
    main()