from abc import ABC, abstractmethod


# Abstract class
class LibraryItem(ABC):

    def __init__(self, title):
        self.title = title

    @abstractmethod
    def display_info(self):
        pass

    def borrow(self):
        print(self.title, "is borrowed")


# Book
class Book(LibraryItem):

    def display_info(self):
        print("Book:", self.title)


# Magazine
class Magazine(LibraryItem):

    def display_info(self):
        print("Magazine:", self.title)


# DVD
class DVD(LibraryItem):

    def display_info(self):
        print("DVD:", self.title)


# Create objects
book = Book("Python Programming")
magazine = Magazine("Tech Today")
dvd = DVD("Inception")


# Display information
book.display_info()
book.borrow()

print()

magazine.display_info()
magazine.borrow()

print()

dvd.display_info()
dvd.borrow()