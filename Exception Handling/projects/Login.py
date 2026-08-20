class InvalidUsernameError(Exception):
    pass

class WeakPasswordError(Exception):
    pass

class DuplicateUsernameError(Exception):
    pass

class InvalidLoginError(Exception):
    pass


class LoginSystem:
    def __init__(self):
        self.users = {}

    def register(self, username, password):
        if username == "":
            raise InvalidUsernameError("Username cannot be empty.")

        if username in self.users:
            raise DuplicateUsernameError("Username already exists.")

        if len(password) < 8:
            raise WeakPasswordError("Password must contain 8 characters.")

        self.users[username] = password
        print("Registration successful.")

    def login(self, username, password):
        if username not in self.users:
            raise InvalidLoginError("Invalid username.")

        if self.users[username] != password:
            raise InvalidLoginError("Invalid password.")

        print("Login successful.")


system = LoginSystem()

try:
    system.register("admin", "password123")
    system.login("admin", "password123")

except (InvalidUsernameError,
        WeakPasswordError,
        DuplicateUsernameError,
        InvalidLoginError) as e:
    print(e)