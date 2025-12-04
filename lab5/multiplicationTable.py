# Aarush Pathuri 10-02-2025
# Lab Week 5 - Create multiplication table

def multiplicationTable(lowNum, highNum):
    for i in range(lowNum, highNum + 1):
        for j in range(lowNum, highNum + 1):
            result = i * j
            print(str(result).rjust(4), end="")
        print()


def main():
    lowNum = int(input("Enter low number: "))
    highNum = int(input("Enter high number: "))
    
    multiplicationTable(lowNum, highNum)


if __name__ == "__main__":
    main()
