from abc import ABC, abstractmethod

class Authentication(ABC):

    @abstractmethod
    def login(self):
        pass


class PasswordLogin(Authentication):

    def login(self):
        print("Login using Password")


class OTPLogin(Authentication):

    def login(self):
        print("Login using OTP")


class GoogleLogin(Authentication):

    def login(self):
        print("Login using Google")


# Polymorphism
logins = [PasswordLogin(), OTPLogin(), GoogleLogin()]

for login in logins:
    login.login()