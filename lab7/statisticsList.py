# Aarush Pathuri
# 10-28-2025
# Lab 7
# This program generates a list of random integers, then calculates and
# prints the statistical mean and median of that list.
# sources
#https://www.khanacademy.org/math/statistics-probability/summarizing-quantitative-data/mean-median-basics/a/mean-median-and-mode-review
import random

def generateInput():
    n = random.randint(200, 500)
    lst = []
    for i in range(n):
        lst.append(random.randint(1, 2000))
    return lst

def findMean(lst):
    s = 0
    for x in lst:
        s = s + x
    return s / len(lst)

# A statistical mean is the average of a set of numbers.
    # It is calculated by summing all the numbers in the set and
    # then dividing by the count of how many numbers are in the set.

def findMedian(lst):
    a = lst[:]
    a.sort()
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    else:
        i1 = n // 2 - 1
        i2 = n // 2
        return (a[i1] + a[i2]) / 2
    #A statistical median is the middle value in a dataset
    # that has been sorted in order.
    # If the dataset has an odd number of values, the median is
    # the single middle value.
    # If the dataset has an even number of values, the median is
    # the average of the two middle values.



def main():
    data = generateInput()
    mean = findMean(data)
    median = findMedian(data)
    print("Mean: " + str(mean) + " Median: " + str(median))

if __name__ == "__main__":
    main()
