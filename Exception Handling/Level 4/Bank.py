balance = 5000
amount = float(input("Enter withdrawal amount: "))

if amount > balance:
    raise ValueError("Insufficient balance.")

balance -= amount
print("Remaining balance:", balance)