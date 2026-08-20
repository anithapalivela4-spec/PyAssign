class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("City:", self.city)
        print()


person1 = Person("Anitha", 22, "Vijayawada")
person2 = Person("Rahul", 25, "Hyderabad")

person1.display()
person2.display()