# Aarush Pathuri
# Lab 11
# This program reverses a string using iterative and recursive methods

def reverseIterative(text):
    result = ""
    for i in range(len(text) - 1, -1, -1):
        result = result + text[i]
    return result

def reverseRecursive(text):
    if len(text) <= 1:
        return text
    return text[-1] + reverseRecursive(text[:-1])

def main():
    user_input = input("Enter a string: ")
    
    result1 = reverseIterative(user_input)
    print("reverseIterative result:", result1)
    
    result2 = reverseRecursive(user_input)
    print("reverseRecursive result:", result2)

if __name__ == "__main__":
    main()

