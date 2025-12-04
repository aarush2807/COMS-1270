# Aarush Pathuri
# 10-28-2025
# Lab 7
def listInput():
    lst = []
    while True:
        s = input("Enter an integer (* to stop): ")
        if s == "*":
            break
        lst.append(int(s))
    return lst

def rotateList(lst, rot):
    n = len(lst)
    if n == 0:
        return lst
    rot = rot % n
    result = []
    i = n - rot
    while i < n:
        result.append(lst[i])
        i = i + 1
    i = 0
    while i < n - rot:
        result.append(lst[i])
        i = i + 1
    return result

def main():
    intList = listInput()
    rot = int(input("Enter rot: "))
    ans = rotateList(intList, rot)
    print(ans)

if __name__ == "__main__":
    main()
