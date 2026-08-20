class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def borrow_book(self):
        print(self.name, "borrowed a book")


class Book:
    def __init__(self, title):
        self.title = title


class SearchService:
    def search(self, title):
        print("Searching for:", title)


class Library:
    def __init__(self):
        self.books = [
            Book("Python"),
            Book("Java"),
            Book("SQL")
        ]

    def search_book(self, title):
        service = SearchService()
        service.search(title)

    def show_books(self):
        for book in self.books:
            print(book.title)


student = Student("Ravi")

library = Library()

library.show_books()
library.search_book("Python")
student.borrow_book()