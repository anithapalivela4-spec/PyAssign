class NotificationService:
    def send(self, message):
        print("Notification:", message)


class Student:
    def notify(self):
        service = NotificationService()
        service.send("Your class starts at 10 AM")


s = Student()
s.notify()