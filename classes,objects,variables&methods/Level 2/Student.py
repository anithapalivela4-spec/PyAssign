class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course


# Create three student objects
student1 = Student("Anitha", 20, "BCA")
student2 = Student("Ravi", 21, "B.Tech")
student3 = Student("Priya", 19, "B.Sc")


# Display details
print("Student 1:", student1.name, student1.age, student1.course)
print("Student 2:", student2.name, student2.age, student2.course)
print("Student 3:", student3.name, student3.age, student3.course)