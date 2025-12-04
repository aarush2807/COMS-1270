# Aarush Pathuri 9-11-2025
# Lab Week 2 - This code compount amount
#URL - https://www.investopedia.com/personal-finance/apr-apy-bank-hopes-cant-tell-difference/
#Author: Investopedia
#Date Written: Not Listed
#Date Accessed: 9-11-2025

a = float(input("Enter value of 'Periodic Interest Rate (%)': "))
b = int(input("Enter value of 'Number of periods per year': "))
d = float(input("Enter value of 'Principal Amount': "))
e = int(input("Enter value of 'Number of years': "))

f = str(round(d * ((1 + (a/100)) ** (b*e)), 2))

print("The final Compound Amount is: $" + f)