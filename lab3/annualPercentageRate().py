# Aarush Pathuri 9-11-2025
# Lab Week 3 - Calculate APR using a function and main()
# URL - https://www.investopedia.com/personal-finance/apr-apy-bank-hopes-cant-tell-difference/
# Author: Investopedia | Date Written: Not Listed | Date Accessed: 9-11-2025

def annualPercentageRate(periodic_rate_percent, periods_per_year):
    """
    Calculate APR using APR = periodic rate (%) * periods per year.

    Citation: Investopedia - APR vs APY
    Source: https://www.investopedia.com/personal-finance/apr-apy-bank-hopes-cant-tell-difference/
    Accessed: 9-11-2025
    """
    return periodic_rate_percent * periods_per_year


def main():
    a = int(input("Enter value of 'Periodic Interest Rate (%)': "))
    b = int(input("Enter value of 'Number of periods per year': "))
    answer = annualPercentageRate(a, b)
    print("The Annual Percentage Rate is:", answer, "%.")


if __name__ == "__main__":
    main()