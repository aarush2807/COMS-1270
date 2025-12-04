# Aarush Pathuri 10-02-2025
# Lab Week 5 - Create star right triangle pattern

def starRightTriangle(num):
    for i in range(1, num + 1):
        for j in range(i):
            print("*", end="")
        print()


def main():
    num = int(input("Enter number: "))
    
    starRightTriangle(num)


if __name__ == "__main__":
    main()
