class EmailService:
    def send_email(self):
        print("Order confirmation email sent")


class Order:
    def confirm_order(self):
        email = EmailService()
        email.send_email()


o = Order()
o.confirm_order()