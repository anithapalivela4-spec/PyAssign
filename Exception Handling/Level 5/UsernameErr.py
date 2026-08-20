class InvalidUsernameError(Exception):
    pass

try:
    username = input("Enter username: ")

    if username.strip() == "":
        raise InvalidUsernameError("Username cannot be empty.")

    print("Valid username.")

except InvalidUsernameError as e:
    print(e)