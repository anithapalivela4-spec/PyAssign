class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student:", self.name, "Age:", self.age)


class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def display(self):
        print("Teacher:", self.name, "Subject:", self.subject)


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display(self):
        print("Course:", self.course_name)

        for student in self.students:
            print("Student:", student.name)


student1 = Student("Anitha", 22)
student2 = Student("Rahul", 23)

teacher1 = Teacher("Kumar", "Python")
teacher2 = Teacher("Priya", "Mathematics")

course = Course("Computer Science")

course.add_student(student1)
course.add_student(student2)

student1.display()
student2.display()

teacher1.display()
teacher2.display()

course.display()