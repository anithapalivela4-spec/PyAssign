class Printer:
    def print_data(self):
        print("Printing student details")


class Student:
    def print_details(self):
        printer = Printer()
        printer.print_data()


Student().print_details()