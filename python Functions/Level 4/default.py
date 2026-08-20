def total_price(price, tax=18):
    total = price + (price * tax / 100)
    return total

price = float(input("Enter product price: "))

print("Total price =", total_price(price))