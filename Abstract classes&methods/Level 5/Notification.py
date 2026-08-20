from abc import ABC, abstractmethod

class Notification(ABC):

    def __init__(self, message):
        self.message = message

    @abstractmethod
    def send(self):
        pass

    def display_message(self):
        print("Message:", self.message)


class Email(Notification):

    def send(self):
        print("Email sent")


class SMS(Notification):

    def send(self):
        print("SMS sent")


email = Email("Hello, this is an email")
sms = SMS("Hello, this is an SMS")

email.send()
email.display_message()

sms.send()
sms.display_message()