class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1

student1 = Student("Anitha")
student2 = Student("Rahul")
student3 = Student("Priya")

print("Total Students:", Student.count)