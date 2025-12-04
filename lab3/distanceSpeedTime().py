# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate Distance using a function and main()
# URL - https://www.bbc.co.uk/bitesize/articles/zhbtng8#z27hfdm
# Author: BBC | Date Written: Not Listed | Date Accessed: 9-11-2025

def distanceSpeedTime(speed_mph, time_hours):
    """
    Calculate distance using D = speed * time.

    Citation: BBC Bitesize - Speed, distance and time
    Source: https://www.bbc.co.uk/bitesize/articles/zhbtng8#z27hfdm
    Accessed: 9-11-2025
    """
    return speed_mph * time_hours


def main():
    a = int(input("Enter value of  'Speed in mph': "))
    b = int(input("Enter value of 'Time hours': "))
    answer = distanceSpeedTime(a, b)
    print("The Distance traveled is:", answer, "miles.")


if __name__ == "__main__":
    main()