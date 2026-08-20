from abc import ABC, abstractmethod

class Notification(ABC):

    @abstractmethod
    def send(self):
        pass


class EmailNotification(Notification):

    def send(self):
        print("Sending Email")


class SMSNotification(Notification):

    def send(self):
        print("Sending SMS")


email = EmailNotification()
sms = SMSNotification()

email.send()
sms.send()