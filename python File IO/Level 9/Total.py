import json

with open("products.json", "r") as file:
    products = json.load(file)

total = 0

for product in products:
    total += product["price"] * product["quantity"]

print("Total Inventory Value:", total)