from abc import ABC, abstractmethod


# Abstract class
class Course(ABC):

    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    @abstractmethod
    def start_course(self):
        pass

    def display_details(self):
        print("Course:", self.name)
        print("Duration:", self.duration)


# Programming Course
class ProgrammingCourse(Course):

    def start_course(self):
        print("Programming course started")


# Design Course
class DesignCourse(Course):

    def start_course(self):
        print("Design course started")


# Business Course
class BusinessCourse(Course):

    def start_course(self):
        print("Business course started")


# Create objects
programming = ProgrammingCourse("Python", "3 Months")
design = DesignCourse("Graphic Design", "2 Months")
business = BusinessCourse("Marketing", "4 Months")


# Display course details
programming.display_details()
programming.start_course()

print()

design.display_details()
design.start_course()

print()

business.display_details()
business.start_course()