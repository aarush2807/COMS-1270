# Aarush Pathuri 10-02-2025
# Lab Week 5 - Calculate loan amortization schedule

def studentLoanAmortization(principal, yearlyInterestRate, numberOfYears):
    monthlyRate = yearlyInterestRate / 12
    numberOfMonths = numberOfYears * 12
    
    monthlyPayment = principal * (monthlyRate * (1 + monthlyRate) ** numberOfMonths) / ((1 + monthlyRate) ** numberOfMonths - 1)
    
    balance = principal
    
    print("Period Total Payment Due Computed Interest Principal Due Principal Balance")
    
    for period in range(1, numberOfMonths + 1):
        interestDue = balance * monthlyRate
        principalDue = monthlyPayment - interestDue
        balance = balance - principalDue
        
        print(f"{period} {monthlyPayment:.2f} {interestDue:.2f} {principalDue:.2f} {balance:.2f}")


def main():
    principal = float(input("Please Input the Principal: "))
    yearlyInterest = float(input("Please Input the Yearly Interest: "))
    numberOfYears = int(input("Please Input the Number of Years: "))
    
    studentLoanAmortization(principal, yearlyInterest, numberOfYears)


if __name__ == "__main__":
    main()
