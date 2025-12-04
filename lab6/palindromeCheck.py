# Name: Aarush Pathuri
# Date: 10/15/2025
# Lab: 6
# Description: This program checks if a string is a palindrome using 2 different methods

import reverseString

def palindromeCheckV1(text):
    #Check palindrome using reverseString module
    reversed_text = reverseString.reverseStringV1(text)
    if text == reversed_text:
        return True
    else:
        return False

def palindromeCheckV2(text):
    #Check palindrome by comparing characters iteratively
    length = len(text)
    for i in range(length):
        if text[i] != text[length - 1 - i]:
            return False
    return True

def main():
    # Get input from user
    user_input = input("Enter a string to check if it's a palindrome: ")
    
    # Version 1 - Using reverseString module
    is_palindrome_v1 = palindromeCheckV1(user_input)
    if is_palindrome_v1:
        print("Version 1: " + user_input + " is a palindrome")
    else:
        print("Version 1: " + user_input + " is not a palindrome")
    
    # Version 2 - Iterative comparison
    is_palindrome_v2 = palindromeCheckV2(user_input)
    if is_palindrome_v2:
        print("Version 2: " + user_input + " is a palindrome")
    else:
        print("Version 2: " + user_input + " is not a palindrome")

if __name__ == "__main__":
    main()
