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

def endNum(lst, num):
    result = []
    c = 0
    for x in lst:
        if x == num:
            c = c + 1
        else:
            result.append(x)
    for i in range(c):
        result.append(num)
    return result

def main():
    intList = listInput()
    num = int(input("Enter num: "))
    ans = endNum(intList, num)
    print(ans)

if __name__ == "__main__":
    main()
