from abc import ABC, abstractmethod

class Shape(ABC):

    def __init__(self, color):
        self.color = color

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):

    def area(self):
        print("Circle Area")


class Rectangle(Shape):

    def area(self):
        print("Rectangle Area")


circle = Circle("Red")
rectangle = Rectangle("Blue")

print("Circle Color:", circle.color)
circle.area()

print("Rectangle Color:", rectangle.color)
rectangle.area()