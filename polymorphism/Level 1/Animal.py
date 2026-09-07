class Dog:
    def sound(self):
        print("Dog says: Woof Woof")


class Cat:
    def sound(self):
        print("Cat says: Meow Meow")


animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()