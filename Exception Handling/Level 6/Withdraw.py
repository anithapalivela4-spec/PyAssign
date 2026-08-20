def withdraw(balance, amount):
    try:
        if amount <= 0:
            raise ValueError("Invalid amount.")

        if amount > balance:
            raise ValueError("Insufficient balance.")

        balance -= amount
        return balance

    except ValueError as e:
        return str(e)

print(withdraw(5000, 1000))
print(withdraw(5000, 6000))