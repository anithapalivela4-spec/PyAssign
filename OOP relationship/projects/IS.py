# IS-A Relationship
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def study(self):
        print(self.name, "is studying")


class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")


# HAS-A Relationship
class Course:
    def __init__(self, name, fee):
        self.name = name
        self.fee = fee


class School:
    def __init__(self):
        self.students = []
        self.teachers = []
        self.courses = []

    def add_student(self, student):
        self.students.append(student)

    def add_teacher(self, teacher):
        self.teachers.append(teacher)

    def add_course(self, course):
        self.courses.append(course)

    def show_students(self):
        print("Students:")

        for student in self.students:
            print(student.name)

    def show_teachers(self):
        print("Teachers:")

        for teacher in self.teachers:
            print(teacher.name)

    def show_courses(self):
        print("Courses:")

        for course in self.courses:
            print(course.name, course.fee)


# USES-A Services
class NotificationService:
    def send(self, message):
        print("Notification:", message)


class PaymentService:
    def pay(self, amount):
        print("Payment successful:", amount)


class CertificateService:
    def generate(self, student):
        print("Certificate generated for:", student.name)


class ExamService:
    def conduct_exam(self):
        print("Exam conducted successfully")


# Create objects
school = School()

student1 = Student("Ravi", 20)
student2 = Student("Sita", 21)

teacher1 = Teacher("Kumar", 35)

python_course = Course("Python", 5000)
java_course = Course("Java", 6000)


# HAS-A
school.add_student(student1)
school.add_student(student2)

school.add_teacher(teacher1)

school.add_course(python_course)
school.add_course(java_course)


# Display school information
school.show_students()
school.show_teachers()
school.show_courses()


# IS-A
student1.study()
teacher1.teach()


# USES-A
notification = NotificationService()
notification.send("Tomorrow is a holiday")


payment = PaymentService()
payment.pay(python_course.fee)


certificate = CertificateService()
certificate.generate(student1)


exam = ExamService()
exam.conduct_exam()