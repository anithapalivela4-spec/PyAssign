class InvalidMarksError(Exception):
    pass

class DuplicateStudentError(Exception):
    pass

class StudentNotFoundError(Exception):
    pass


class StudentManager:
    def __init__(self):
        self.students = {}

    def add_student(self, student_id, name, marks):
        if student_id in self.students:
            raise DuplicateStudentError("Student ID already exists.")

        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100.")

        self.students[student_id] = {
            "name": name,
            "marks": marks
        }

    def find_student(self, student_id):
        if student_id not in self.students:
            raise StudentNotFoundError("Student not found.")

        return self.students[student_id]


manager = StudentManager()

try:
    manager.add_student("101", "Ravi", 85)
    print(manager.find_student("101"))

except (InvalidMarksError, DuplicateStudentError, StudentNotFoundError) as e:
    print(e)