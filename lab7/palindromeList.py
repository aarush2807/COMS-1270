# Aarush Pathuri
# 10-28-2025
# Lab 7
def listInput():
    lst = []
    while True:
        s = input("Enter a string (* to stop): ")
        if s == "*":
            break
        lst.append(s)
    return lst

def palindromeList(lst):
    n = len(lst)
    for i in range(n):
        if lst[i] != lst[n - 1 - i]:
            return False
    return True

def main():
    palList = listInput()
    ans = palindromeList(palList)
    print(ans)

if __name__ == "__main__":
    main()
