class Teacher:
    def __init__(self, name):
        self.name = name


class Student:
    def __init__(self, name):
        self.name = name


class School:
    def __init__(self):
        self.teacher = Teacher("Ramesh")
        self.students = [
            Student("Ravi"),
            Student("Sita")
        ]

    def display(self):
        print("Teacher:", self.teacher.name)

        for student in self.students:
            print("Student:", student.name)


s = School()
s.display()