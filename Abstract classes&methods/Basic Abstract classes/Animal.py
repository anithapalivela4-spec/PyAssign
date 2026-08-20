from abc import ABC, abstractmethod
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog says: Woof Woof")


class Cat(Animal):

    def sound(self):
        print("Cat says: Meow Meow")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()