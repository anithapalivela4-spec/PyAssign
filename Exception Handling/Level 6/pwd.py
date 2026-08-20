class InvalidPasswordError(Exception):
    pass

def validate_password(password):
    if len(password) < 8:
        raise InvalidPasswordError("Password must contain 8 characters.")

    return "Password is valid."

try:
    password = input("Enter password: ")
    print(validate_password(password))

except InvalidPasswordError as e:
    print(e)