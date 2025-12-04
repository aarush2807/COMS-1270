# Aarush Pathuri 9-17-2025
# Lab 3 - Approximate a Square Root using the Babylonian Method
# URL: https://www.cuemath.com/algebra/square-root-of-2/
# Author: Cuemath 
# Date Accessed: 9-17-2025

def approximate_sqrt(number, iterations):
    guess = (number+1)/2  
    
    for i in range(iterations):
        guess = ((number / guess) + guess) / 2        
    return guess

def main():
    target_number = int(input("Enter the value you want to square root: "))
    iteration_count = int(input("How many iterations?: "))
    sqrt_approximation = approximate_sqrt(target_number, iteration_count)    
    print("The approximate square root is:", sqrt_approximation)


if __name__ == "__main__":
    main()