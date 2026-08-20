from abc import ABC, abstractmethod

class Person(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def role(self):
        pass


class Student(Person):

    def role(self):
        print("I am a Student")


class Teacher(Person):

    def role(self):
        print("I am a Teacher")


class Doctor(Person):

    def role(self):
        print("I am a Doctor")


student = Student("Anitha", 20)
teacher = Teacher("Ravi", 35)
doctor = Doctor("Suresh", 40)

print(student.name, student.age)
student.role()

print(teacher.name, teacher.age)
teacher.role()

print(doctor.name, doctor.age)
doctor.role()