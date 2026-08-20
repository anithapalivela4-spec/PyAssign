class Person:
    def show_person(self):
        print("I am a person")


class Student(Person):
    def study(self):
        print("Student is studying")


s = Student()
s.show_person()
s.study()