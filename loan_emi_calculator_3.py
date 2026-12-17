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

result = loan_summary(300000, fee_percent=0.5)

print("Monthly EMI: ₹", result[0])
print("Total Payable: ₹", result[1])
print("Total Interest: ₹", result[2])
print("Processing Fee: ₹", result[3])