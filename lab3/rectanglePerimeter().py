# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate the Perimeter of a Rectangle using a function and main()
# URL - https://byjus.com/maths/perimeter-of-rectangle/
# Author: Byjus | Date Written: Not Listed | Date Accessed: 9-11-2025

def rectanglePerimeter(width, height):
    """
    Calculate the perimeter of a rectangle.

    Citation: "Perimeter of Rectangle" by Byjus
    Source: https://byjus.com/maths/perimeter-of-rectangle/
    Accessed: 9-11-2025
    """
    return 2 * (width + height)


def main():
    a = int(input("Enter value of  'Side 1 ': "))
    b = int(input("Enter value of 'Side 2 ': "))
    answer = rectanglePerimeter(a, b)
    print("The perimeter of the Rectangle is:", answer)


if __name__ == "__main__":
    main()