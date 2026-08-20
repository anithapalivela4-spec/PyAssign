class Teacher:
    def __init__(self, name):
        self.name = name


class Student:
    def __init__(self, name):
        self.name = name


class NotificationService:
    def send(self, message):
        print("Notification:", message)


class School:
    def __init__(self):
        self.teachers = [Teacher("Ramesh")]
        self.students = [Student("Ravi"), Student("Sita")]

    def notify(self):
        service = NotificationService()
        service.send("Tomorrow is a holiday")


school = School()
school.notify()