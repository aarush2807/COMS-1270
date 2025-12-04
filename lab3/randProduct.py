# Aarush Pathuri            9/25/2025
# Lab 3 
# Description: This program calculates the product of a given quantity of random numbers 
# that are generated within a specified range.

import random

def randomProduct(a, b, c):
    total_product = 1
    
    for _ in range(a):
        random_number = random.randrange(b, c + 1)        
        total_product *= random_number
        
    return total_product


def main():
    """
    Main function to get input from the user, call the randomProduct function,
    and print the final calculated result.
    """
    a = int(input("Enter the quantity of random numbers to generate (a): "))
    b = int(input("Enter the start of the range (b): "))
    c = int(input("Enter the end of the range (c): "))

    ans = randomProduct(a, b, c)

    print("The answer is:", ans)


if __name__ == "__main__":
    main()