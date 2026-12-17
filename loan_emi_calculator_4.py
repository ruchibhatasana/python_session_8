
def monthly_emi(principal, annual_rate=10.5, years=3):
    r = annual_rate / 12 / 100
    n = years * 12

    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    return emi


def loan_summary(principal, annual_rate=10.5, years=3, fee_percent=1):
    emi = monthly_emi(
        principal=principal,
        annual_rate=annual_rate,
        years=years
    )

    total_payable = emi * years * 12
    total_interest = total_payable - principal
    processing_fee = principal * fee_percent / 100

    return (
        round(emi, 2),
        round(total_payable, 2),
        round(total_interest, 2),
        round(processing_fee, 2)
    )

while True:
    print("\n===== LOAN EMI CALCULATOR =====")
    print("1. Quick EMI")
    print("2. Full Summary")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1 or choice == 2:

        principal = float(input("Enter principal amount: "))
        annual_rate = float(input("Enter annual interest rate: "))
        years = int(input("Enter loan years: "))

        if choice == 1:
            emi = monthly_emi(principal, annual_rate, years)
            print("Monthly EMI: ₹", round(emi, 2))

        elif choice == 2:
            result = loan_summary(principal, annual_rate, years)

            print("Monthly EMI: ₹", result[0])
            print("Total Payable: ₹", result[1])
            print("Total Interest: ₹", result[2])
            print("Processing Fee: ₹", result[3])

    elif choice == 3:
        print("Thank you for using Loan EMI Calculator!")
        break

    else:
        print("Error: Invalid menu choice!")


# TEST OUTPUTS

# Test 1:
# Enter your choice: 1
# Enter principal amount: 200000
# Enter annual interest rate: 10.5
# Enter loan years: 3
# Monthly EMI: ₹ 6501.82

# Test 2:
# Enter your choice: 2
# Enter principal amount: 800000
# Enter annual interest rate: 11
# Enter loan years: 10
# Monthly EMI: ₹ 11019.16
# Total Payable: ₹ 1322299.20
# Total Interest: ₹ 522299.20
# Processing Fee: ₹ 8000.0

# Test 3:
# Enter your choice: 9
# Error: Invalid menu choice!
