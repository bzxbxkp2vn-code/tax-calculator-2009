# Program to compute the United States federal personal income tax for year 2009

bracket_limits = [
    [8350, 16700, 8350, 11950],
    [33950, 67900, 33950, 45500],
    [82250, 137050, 68525, 117450],
    [171550, 208850, 104425, 190200],
    [372950, 372950, 186475, 372950],
]

rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

def compute_tax(status, income):
    if income <= 0:
        return 0.0

    tax = 0.0
    prev_limit = 0

    for i in range(len(rates)):
        rate = rates[i]

        if i < len(bracket_limits):
            current_limit = bracket_limits[i][status]
        else:
            current_limit = income

        amount = min(income, current_limit) - prev_limit

        if amount > 0:
            tax += amount * rate

        prev_limit = current_limit

        if income <= current_limit:
            break

    return tax

print("2009 United States Federal Personal Income Tax Calculator")
print("0: Single")
print("1: Married Filing Jointly")
print("2: Married Filing Separately")
print("3: Head of Household")

status = int(input("Filing status (0-3): "))
income = float(input("Taxable income: $"))

tax = compute_tax(status, income)
print(f"Tax: ${tax:.2f}")