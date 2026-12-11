def calc_commission(sales):
    if sales > 100000:
        commission = sales * 0.10
    else:
        commission = sales * 0.05
    target = sales * 0.05
    return commission, target

name = input("Enter the salesperson last name: ")
sales = float(input("Enter the sales: "))

commission, target = calc_commission(sales)

print(f"Salesperson: {name}")
print(f"Commission: ${commission:,.2f}")
print(f"Next year's target: ${target:,.2f}")
