class EnrollmentError(Exception):
    pass

class Course:
    def __init__(self, capacity):
        self.capacity = capacity
        self.students = 0

    def enroll(self):
        if self.students >= self.capacity:
            raise EnrollmentError("Course is full.")

        self.students += 1
        print("Enrollment successful.")

course = Course(2)

try:
    course.enroll()
    course.enroll()
    course.enroll()
except EnrollmentError as e:
    print(e)