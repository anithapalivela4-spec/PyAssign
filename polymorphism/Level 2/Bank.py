class BankAccount:
    def calculate_interest(self):
        print("Calculating interest")


class SavingsAccount(BankAccount):
    def calculate_interest(self):
        print("Savings Account Interest: 6%")


class CurrentAccount(BankAccount):
    def calculate_interest(self):
        print("Current Account Interest: 4%")


accounts = [SavingsAccount(), CurrentAccount()]

for account in accounts:
    account.calculate_interest()