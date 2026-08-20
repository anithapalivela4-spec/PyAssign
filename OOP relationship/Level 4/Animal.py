class Animal:
    def eat(self):
        print("Animal eats")


class Dog(Animal):
    pass


d = Dog()
d.eat()