# Aarush Pathuri
# Lab 11
# This program checks if a string is a palindrome using iterative and recursive methods

def isPalindromeIterative(text):
    left = 0
    right = len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left = left + 1
        right = right - 1
    return True

def isPalindromeRecursive(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return isPalindromeRecursive(text[1:-1])

def main():
    user_input = input("Enter a string: ")
    
    result1 = isPalindromeIterative(user_input)
    print("isPalindromeIterative result:", result1)
    
    result2 = isPalindromeRecursive(user_input)
    print("isPalindromeRecursive result:", result2)

if __name__ == "__main__":
    main()

