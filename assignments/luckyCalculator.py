#Aarush Pathuri 09/24/2025
# Assignment #2
#
# Calculator can do different math outputs 
# and even has a randon number generator. 

import random

print("Lucky Calculator!")
print("By: Aarush Pathuri")
print("[COM S 127]")

choice = input("What would you like to do? [c]alculator, [l]ucky number, [q]uit: ")

if choice == "c":
    calc = input("Please Choose a Calculation [+], [-], [*], [/], [//], [%], [**]: ")
    
    if calc == "+" or calc == "-" or calc == "*" or calc == "/" or calc == "//" or calc == "%" or calc == "**":
        num1 = int(input("Please Enter An Integer: "))
        num2 = int(input("Please Enter An Integer: "))
        
        if calc == "/" and num2 == 0:
            print("ERROR in / Function: b = 0")
            num2 = 1
        if calc == "//" and num2 == 0:
            print("ERROR in // Function: b = 0")
            num2 = 1
        if calc == "%" and num2 == 0:
            print("ERROR in % Function: b = 0")
            num2 = 1
            
        if calc == "+":
            result = num1 + num2
        if calc == "-":
            result = num1 - num2
        if calc == "*":
            result = num1 * num2
        if calc == "/":
            result = num1 / num2
        if calc == "//":
            result = num1 // num2
        if calc == "%":
            result = num1 % num2
        if calc == "**":
            result = num1 ** num2
            
        print("The result of your calculation was:"+ str(result))
    else:
        print("ERROR: You must enter either [+], [-], [*], [/], [//], [%], [**]: ")

elif choice == "l":
    num1 = int(input("Please Enter An Integer: "))
    num2 = int(input("Please Enter An Integer: "))
    
    if num1 > num2:
        t = num1
        num1 = num2
        num2 = t
    
    lucky = random.randint(num1, num2)
    print("Your lucky number is:" + str(lucky))

elif choice == "q":
    print("Goodbye!")
    
else:
    print("ERROR: I did not understand your input... Please try again...")

    