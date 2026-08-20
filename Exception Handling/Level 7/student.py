class InvalidMarksError(Exception):
    pass

class Student:
    def __init__(self, name, marks):
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Invalid marks.")

        self.name = name
        self.marks = marks

try:
    student = Student("Ravi", 110)
    print(student.name, student.marks)
except InvalidMarksError as e:
    print(e)