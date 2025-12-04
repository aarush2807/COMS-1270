# Aarush Pathuri 10-02-2025
# Lab Week 5 - Create number diamond pattern

def numberDiamond(num):
    # Top half
    for i in range(1, num + 1):
        spaces = num - i
        for j in range(spaces):
            print(" ", end="")
        for k in range(1, i + 1):
            print(k, end=" ")
        print()
    
    # Bottom half
    for i in range(num - 1, 0, -1):
        spaces = num - i
        for j in range(spaces):
            print(" ", end="")
        for k in range(1, i + 1):
            print(k, end=" ")
        print()         


def main():
    num = int(input("Enter number: "))
    
    numberDiamond(num)


if __name__ == "__main__":
    main()
