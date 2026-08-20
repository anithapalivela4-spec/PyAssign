username = input("Enter username: ")

if username.strip() == "":
    raise ValueError("Username cannot be empty.")

print("Valid username.")