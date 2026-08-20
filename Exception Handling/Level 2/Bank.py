balance = 5000

try:
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Invalid withdrawal amount")

    if amount > balance:
        raise ValueError("Insufficient balance")

    balance -= amount
    print("Withdrawal successful.")
    print("Remaining balance:", balance)

except ValueError as e:
    print("Error:", e)

finally:
    print("Transaction completed.")