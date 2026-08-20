from abc import ABC, abstractmethod

class Course(ABC):

    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    @abstractmethod
    def start(self):
        pass


class OnlineCourse(Course):

    def start(self):
        print("Online course started")


class OfflineCourse(Course):

    def start(self):
        print("Offline course started")


online = OnlineCourse("Python", "3 Months")
offline = OfflineCourse("Java", "6 Months")

print("Course:", online.name)
print("Duration:", online.duration)
online.start()

print("Course:", offline.name)
print("Duration:", offline.duration)
offline.start()