class Teacher:
    def __init__(self, name, subject, experience):
        self.name = name
        self.subject = subject
        self.experience = experience

    def display(self):
        print("Name:", self.name)
        print("Subject:", self.subject)
        print("Experience:", self.experience, "years")
        print()


teacher1 = Teacher("Anitha", "Python", 5)
teacher2 = Teacher("Rahul", "Mathematics", 8)
teacher3 = Teacher("Priya", "English", 4)

teacher1.display()
teacher2.display()
teacher3.display()