import math

class Shape:
    def area(self):
        print("Calculating area")


class Rectangle(Shape):
    def area(self):
        print("Rectangle Area:", 10 * 5)


class Circle(Shape):
    def area(self):
        print("Circle Area:", math.pi * 7 * 7)


class Triangle(Shape):
    def area(self):
        print("Triangle Area:", 0.5 * 10 * 6)


shapes = [Rectangle(), Circle(), Triangle()]

for shape in shapes:
    shape.area()