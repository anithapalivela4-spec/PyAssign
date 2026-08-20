class Department:
    def __init__(self, name):
        self.name = name


class Company:
    def __init__(self):
        self.departments = [
            Department("IT"),
            Department("HR"),
            Department("Finance")
        ]

    def show_departments(self):
        for d in self.departments:
            print(d.name)


c = Company()
c.show_departments()