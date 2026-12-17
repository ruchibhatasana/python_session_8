def monthly_emi(principal, annual_rate=10.5, years=3):
    r = annual_rate / 12 / 100
    n = years * 12

    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    return emi

print("EMI 1:", round(monthly_emi(200000), 2))

print("EMI 2:", round(monthly_emi(200000, years=7), 2))

print("EMI 3:", round(monthly_emi(years=2, principal=250000, annual_rate=8), 2))