class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass


balance = 5000


def deposit():
    global balance

    try:
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            raise InvalidAmountError("Amount must be positive.")

    except ValueError:
        print("Invalid amount.")

    except InvalidAmountError as e:
        print(e)

    else:
        balance += amount
        print("Deposit successful.")
        print("Balance:", balance)

    finally:
        print("Deposit operation completed.")


def withdraw():
    global balance

    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            raise InvalidAmountError("Amount must be positive.")

        if amount > balance:
            raise InsufficientBalanceError("Insufficient balance.")

    except ValueError:
        print("Invalid amount.")

    except InvalidAmountError as e:
        print(e)

    except InsufficientBalanceError as e:
        print(e)

    else:
        balance -= amount
        print("Withdrawal successful.")
        print("Balance:", balance)

    finally:
        print("Withdrawal operation completed.")


def show_balance():
    print("Current balance:", balance)


while True:

    print("\n===== BANKING SYSTEM =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            deposit()

        elif choice == 2:
            withdraw()

        elif choice == 3:
            show_balance()

        elif choice == 4:
            print("Thank you!")
            break

        else:
            raise ValueError("Invalid menu choice.")

    except ValueError as e:
        print("Error:", e)

    finally:
        print("Operation completed.")