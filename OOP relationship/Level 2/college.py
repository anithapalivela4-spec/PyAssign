class Student:
    def __init__(self, name):
        self.name = name


class College:
    def __init__(self):
        self.students = [
            Student("Ravi"),
            Student("Sita"),
            Student("Kiran")
        ]

    def show_students(self):
        for student in self.students:
            print(student.name)


c = College()
c.show_students()