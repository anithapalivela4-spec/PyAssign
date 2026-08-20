from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def display_shape(self):
        print("This is a shape")


class Circle(Shape):

    def area(self):
        print("Circle Area")


class Rectangle(Shape):

    def area(self):
        print("Rectangle Area")


circle = Circle()
rectangle = Rectangle()

circle.area()
circle.display_shape()

rectangle.area()
rectangle.display_shape()