class InvalidPINError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class InvalidWithdrawalError(Exception):
    pass

class InvalidAccountError(Exception):
    pass


class ATM:
    def __init__(self):
        self.accounts = {
            "1001": {
                "pin": "1234",
                "balance": 10000
            }
        }

    def withdraw(self, account, pin, amount):
        if account not in self.accounts:
            raise InvalidAccountError("Invalid account.")

        if pin != self.accounts[account]["pin"]:
            raise InvalidPINError("Invalid PIN.")

        if amount <= 0:
            raise InvalidWithdrawalError("Invalid withdrawal amount.")

        if amount > self.accounts[account]["balance"]:
            raise InsufficientBalanceError("Insufficient balance.")

        self.accounts[account]["balance"] -= amount

        print("Withdrawal successful.")
        print("Balance:", self.accounts[account]["balance"])


atm = ATM()

try:
    account = input("Account number: ")
    pin = input("PIN: ")
    amount = float(input("Amount: "))

    atm.withdraw(account, pin, amount)

except ValueError:
    print("Enter a valid amount.")

except (InvalidAccountError,
        InvalidPINError,
        InvalidWithdrawalError,
        InsufficientBalanceError) as e:
    print(e)