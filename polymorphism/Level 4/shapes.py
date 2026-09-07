class Circle:
    def area(self):
        return 3.14 * 5 * 5


class Rectangle:
    def area(self):
        return 10 * 5


class Square:
    def area(self):
        return 5 * 5


def calculate_area(shape):
    print("Area:", shape.area())


calculate_area(Circle())
calculate_area(Rectangle())
calculate_area(Square())