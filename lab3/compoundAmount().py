# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate Compound Amount using a function and main()
# URL - https://www.investopedia.com/personal-finance/apr-apy-bank-hopes-cant-tell-difference/
# Author: Investopedia | Date Written: Not Listed | Date Accessed: 9-11-2025

def compoundAmount(periodic_rate_percent, periods_per_year, principal, years):
    """
    Calculate compound amount using A = P * (1 + r)^n where r = rate per period, n = periods.

    Citation: Investopedia - APR vs APY
    Source: https://www.investopedia.com/personal-finance/apr-apy-bank-hopes-cant-tell-difference/
    Accessed: 9-11-2025
    """
    r = periodic_rate_percent / 100
    n = periods_per_year * years
    return round(principal * ((1 + r) ** n), 2)


def main():
    a = float(input("Enter value of 'Periodic Interest Rate (%)': "))
    b = int(input("Enter value of 'Number of periods per year': "))
    d = float(input("Enter value of 'Principal Amount': "))
    e = int(input("Enter value of 'Number of years': "))
    answer = compoundAmount(a, b, d, e)
    print("The final Compound Amount is:", "$" + str(answer))


if __name__ == "__main__":
    main()