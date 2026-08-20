class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_info(self):
        return self.name + " - " + str(self.age)

class School:
    def get_student_info(self, student):
        return student.get_info()

student = Student("Anitha", 22)
school = School()

print(school.get_student_info(student))