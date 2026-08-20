class BankAccount:
    bank_name = "SBI"

    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

account1 = BankAccount("Anitha", 50000)
account2 = BankAccount("Rahul", 70000)

print(account1.holder, account1.bank_name)
print(account2.holder, account2.bank_name)