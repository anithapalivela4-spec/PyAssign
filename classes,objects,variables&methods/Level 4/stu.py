class Student:
    def __init__(self, marks):
        self.marks = marks

    def total(self):
        return sum(self.marks)

    def average(self):
        return sum(self.marks) / len(self.marks)

student = Student([80, 90, 85])

print("Total:", student.total())
print("Average:", student.average())