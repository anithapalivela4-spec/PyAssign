products = {
    "Pen": 25,
    "Book": 7,
    "Pencil": 5,
    "Bag": 15,
    "Eraser": 8
}

for product, quantity in products.items():
    if quantity < 10:
        print(product, quantity)