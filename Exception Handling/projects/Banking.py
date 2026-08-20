class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class InvalidAccountError(Exception):
    pass


class Bank:
    def __init__(self):
        self.accounts = {
            "1001": 5000,
            "1002": 10000
        }

    def withdraw(self, account, amount):
        if account not in self.accounts:
            raise InvalidAccountError("Invalid account number.")

        if amount <= 0:
            raise InvalidAmountError("Invalid amount.")

        if amount > self.accounts[account]:
            raise InsufficientBalanceError("Insufficient balance.")

        self.accounts[account] -= amount
        print("Withdrawal successful.")
        print("Balance:", self.accounts[account])


bank = Bank()

try:
    account = input("Enter account number: ")
    amount = float(input("Enter amount: "))

    bank.withdraw(account, amount)

except ValueError:
    print("Enter a valid amount.")

except InvalidAccountError as e:
    print(e)

except InvalidAmountError as e:
    print(e)

except InsufficientBalanceError as e:
    print(e)