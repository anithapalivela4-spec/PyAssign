class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def learn(self):
        print(self.name, "is learning")


class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")


class Course:
    def __init__(self, name):
        self.name = name


class NotificationService:
    def send(self, message):
        print("Notification:", message)


class CertificateService:
    def generate(self, student):
        print("Certificate generated for", student)


class OnlineLearning:
    def __init__(self):
        self.courses = [
            Course("Python"),
            Course("Java")
        ]

    def notify(self):
        service = NotificationService()
        service.send("New class available")

    def certificate(self):
        service = CertificateService()
        service.generate("Ravi")


student = Student("Ravi")
teacher = Teacher("Kumar")

student.learn()
teacher.teach()

learning = OnlineLearning()

for course in learning.courses:
    print("Course:", course.name)

learning.notify()
learning.certificate()