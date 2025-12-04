# Name: Aarush Pathuri
# Date: 10/15/2025
# Lab: 6
# Description: This program demonstrates 5 different ways to reverse a string

def reverseStringV1(text):
   #Reverse string using string slices
    return text[::-1]

def reverseStringV2(text):
    #Reverse string using built-in reversed() function
    reversed_chars = reversed(text)
    result = ""
    for char in reversed_chars:
        result = result + char
    return result

def reverseStringV3(text):
    #Reverse string using for loop with range()
    result = ""
    for i in range(len(text) - 1, -1, -1):
        result = result + text[i]
    return result

def reverseStringV4(text):
    #Reverse string using for loop without range()
    result = ""
    for char in text:
        result = char + result
    return result

def reverseStringV5(text):
    #Reverse string using while loop
    result = ""
    i = len(text) - 1
    while i >= 0:
        result = result + text[i]
        i = i - 1
    return result

def main():
    # Get input from user
    user_input = input("Enter a string to reverse: ")
    
    # Version 1 - String slices
    reversed_v1 = reverseStringV1(user_input)
    print("Version 1 (slices): " + reversed_v1)
    
    # Version 2 - Built-in reversed()
    reversed_v2 = reverseStringV2(user_input)
    print("Version 2 (reversed()): " + reversed_v2)
    
    # Version 3 - For loop with range()
    reversed_v3 = reverseStringV3(user_input)
    print("Version 3 (for with range): " + reversed_v3)
    
    # Version 4 - For loop without range()
    reversed_v4 = reverseStringV4(user_input)
    print("Version 4 (for without range): " + reversed_v4)
    
    # Version 5 - While loop
    reversed_v5 = reverseStringV5(user_input)
    print("Version 5 (while loop): " + reversed_v5)

if __name__ == "__main__":
    main()
