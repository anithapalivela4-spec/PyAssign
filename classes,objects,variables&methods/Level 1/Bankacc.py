class BankAccount:

    def __init__(self, holder_name, account_number):
        self.holder_name = holder_name
        self.account_number = account_number


# Create object
account = BankAccount("Anitha", "1234567890")

# Display details
print("Account Holder Name:", account.holder_name)
print("Account Number:", account.account_number)