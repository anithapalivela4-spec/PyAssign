from datetime import datetime

filename = "transactions.txt"

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. View Transactions")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        amount = float(input("Enter deposit amount: "))

        with open(filename, "a") as file:
            file.write(
                f"{datetime.now()}, Deposit, {amount}\n"
            )

        print("Deposit successful.")

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))

        with open(filename, "a") as file:
            file.write(
                f"{datetime.now()}, Withdraw, {amount}\n"
            )

        print("Withdrawal successful.")

    elif choice == "3":
        try:
            with open(filename, "r") as file:
                print(file.read())
        except FileNotFoundError:
            print("No transactions found.")

    elif choice == "4":
        break

    else:
        print("Invalid choice.")