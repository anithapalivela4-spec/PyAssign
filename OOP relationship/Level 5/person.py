class Person:
    def __init__(self, name):
        self.name = name


class Course:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def display(self):
        print("Student:", self.name)
        print("Course:", self.course.name)


course = Course("Python")
student = Student("Ravi", course)
student.display()