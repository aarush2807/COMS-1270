# Aarush Pathuri
# 10-28-2025
# Lab 7
def listInput():
    lst = []
    while True:
        s = input("Enter a number (* to stop): ")
        if s == "*":
            break
        lst.append(s)
    return lst

def findMin(lst):
    m = lst[0]
    for x in lst:
        if x < m:
            m = x
    return m

def findMax(lst):
    m = lst[0]
    for x in lst:
        if x > m:
            m = x
    return m

def main():
    numbers = listInput()
    ints = []
    for x in numbers:
        ints.append(int(x))
    mn = findMin(ints)
    mx = findMax(ints)
    print("Smallest Num is : " + str(mn))
    print("Biggest Num is : " + str(mx))

if __name__ == "__main__":
    main()
