class EducationalInstitution:
    def conduct_classes(self):
        print("Classes are conducted")


class Department:
    def __init__(self, name):
        self.name = name


class ExaminationService:
    def conduct_exam(self):
        print("Examination conducted")


class University(EducationalInstitution):
    def __init__(self):
        self.departments = [
            Department("Computer Science"),
            Department("Mechanical")
        ]

    def conduct_examination(self):
        exam = ExaminationService()
        exam.conduct_exam()


university = University()

university.conduct_classes()

for department in university.departments:
    print(department.name)

university.conduct_examination()