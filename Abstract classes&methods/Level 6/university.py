from abc import ABC, abstractmethod

class UniversityCourse(ABC):

    @abstractmethod
    def course_details(self):
        pass


class Engineering(UniversityCourse):

    def course_details(self):
        print("Engineering Course")


class Medical(UniversityCourse):

    def course_details(self):
        print("Medical Course")


class Management(UniversityCourse):

    def course_details(self):
        print("Management Course")


engineering = Engineering()
medical = Medical()
management = Management()

engineering.course_details()
medical.course_details()
management.course_details()