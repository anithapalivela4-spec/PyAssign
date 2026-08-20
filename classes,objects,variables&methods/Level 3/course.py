class Course:
    institute_name = "ABC Institute"

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

course1 = Course("Python", "3 Months")
course2 = Course("Java", "4 Months")

print(course1.institute_name, course1.course_name, course1.duration)
print(course2.institute_name, course2.course_name, course2.duration)