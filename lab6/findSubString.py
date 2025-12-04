# Name: Aarush Pathuri
# Date: 10/15/2025
# Lab: 6
# Description: This program finds substrings in a string using 3 different methods

def findSubStringV1(text, substring):
    #Find substring using built-in .find() method
    return text.find(substring)

def findSubStringV2(text, substring):
    #Find substring using built-in .index() method 
    if substring in text:
        return text.index(substring)
    else:
        return -1

def findSubStringV3(text, substring):
    #Find substring using iterative comparison
    text_length = len(text)
    sub_length = len(substring)
    
    for i in range(text_length - sub_length + 1):
        match = True
        for j in range(sub_length):
            if text[i + j] != substring[j]:
                match = False
                break
        if match:
            return i
    return -1

def main():
    # Get input from user
    main_string = input("Enter the main string: ")
    search_string = input("Enter the substring to search for: ")
    
    # Version 1 - Using find() method
    result_v1 = findSubStringV1(main_string, search_string)
    if result_v1 == -1:
        print("Version 1: Substring not found")
    else:
        print("Version 1: Substring found at index " + str(result_v1))
    
    # Version 2 - Using index() method
    result_v2 = findSubStringV2(main_string, search_string)
    if result_v2 == -1:
        print("Version 2: Substring not found")
    else:
        print("Version 2: Substring found at index " + str(result_v2))
    
    # Version 3 - Iterative comparison
    result_v3 = findSubStringV3(main_string, search_string)
    if result_v3 == -1:
        print("Version 3: Substring not found")
    else:
        print("Version 3: Substring found at index " + str(result_v3))

if __name__ == "__main__":
    main()
