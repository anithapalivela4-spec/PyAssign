class BankAccount:
    bank_name = "ABC Bank"

    def __init__(self, account_number, holder, balance):
        self.account_number = account_number
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited successfully")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Balance:", self.balance)

    def display(self):
        print("Account Number:", self.account_number)
        print("Account Holder:", self.holder)
        print("Balance:", self.balance)


accounts = []


def create_account():
    number = input("Enter Account Number: ")
    holder = input("Enter Account Holder Name: ")
    balance = float(input("Enter Initial Balance: "))

    account = BankAccount(number, holder, balance)
    accounts.append(account)

    print("Account created successfully")


def find_account():
    number = input("Enter Account Number: ")

    for account in accounts:
        if account.account_number == number:
            return account

    print("Account not found")
    return None


while True:
    print("\n--- Bank Management System ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Account Details")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        create_account()

    elif choice == 2:
        account = find_account()
        if account:
            amount = float(input("Enter Amount: "))
            account.deposit(amount)

    elif choice == 3:
        account = find_account()
        if account:
            amount = float(input("Enter Amount: "))
            account.withdraw(amount)

    elif choice == 4:
        account = find_account()
        if account:
            account.check_balance()

    elif choice == 5:
        account = find_account()
        if account:
            account.display()

    elif choice == 6:
        break

    else:
        print("Invalid choice")