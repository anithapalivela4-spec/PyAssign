class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

account = BankAccount("Anitha", "1234567890", 50000)

print("Holder:", account.account_holder)
print("Account Number:", account.account_number)
print("Balance:", account.balance)n