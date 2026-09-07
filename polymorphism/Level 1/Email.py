class Student:
    def display(self):
        print("Student: Anitha")
        print("Course: Python")


class Teacher:
    def display(self):
        print("Teacher: Ravi")
        print("Subject: Python")


people = [Student(), Teacher()]

for person in people:
    person.display()