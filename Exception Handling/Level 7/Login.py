class InvalidUsernameError(Exception):
    pass

class InvalidPasswordError(Exception):
    pass

class LoginSystem:
    def __init__(self):
        self.username = "admin"
        self.password = "12345678"

    def login(self, username, password):
        if username != self.username:
            raise InvalidUsernameError("Invalid username.")

        if password != self.password:
            raise InvalidPasswordError("Invalid password.")

        print("Login successful.")

system = LoginSystem()

try:
    system.login("admin", "wrong")
except InvalidUsernameError as e:
    print(e)
except InvalidPasswordError as e:
    print(e)