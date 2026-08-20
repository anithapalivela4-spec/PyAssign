def product_price(price, quantity):
    try:
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        return price * quantity

    except ValueError as e:
        return str(e)

print(product_price(100, 5))
print(product_price(100, -2))