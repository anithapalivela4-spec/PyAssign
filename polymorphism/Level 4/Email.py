class Email:
    def send(self):
        print("Email sent")


class SMS:
    def send(self):
        print("SMS sent")


class WhatsApp:
    def send(self):
        print("WhatsApp message sent")


def send_notification(notification):
    notification.send()


send_notification(Email())
send_notification(SMS())
send_notification(WhatsApp())