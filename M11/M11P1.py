def calc_discount(quantity, price, rate):
    amount = quantity * price * rate
    discounted_price = quantity * price - amount
    return amount, discounted_price

quantity = int(input("Enter the quantity: "))
price = float(input("Enter the price: "))
rate = float(input("Enter the discount rate (example 0.10): "))

discount_amount, discounted_price = calc_discount(quantity, price, rate)

print(f"Quantity: {quantity}")
print(f"Price: ${price:,.2f}")
print(f"Discount amount: ${discount_amount:,.2f}")
print(f"Discounted price: ${discounted_price:,.2f}")
