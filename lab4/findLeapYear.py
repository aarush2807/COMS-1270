# Aarush Pathuri 10-02-2025
# Lab Week 4 - Determine if a year is a leap year
# This script calculates whether a specified year is a leap year using the standard algorithm

def findLeapYear(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False


def main():
    year = int(input("Enter a year: "))
    answer = findLeapYear(year)
    
    if answer:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
