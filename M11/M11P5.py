total = 0
tax = 0

def calc_total_tax(quantity, price):
    global total
    global tax
    total = quantity * price
    tax = total * 0.07

quantity = int(input("Enter the quantity: "))
price = float(input("Enter the unit price: "))

calc_total_tax(quantity, price)

print(f"Total: ${total:,.2f}")
print(f"Tax: ${tax:,.2f}")
