class Book:
    def __init__(self, name):
        self.name = name


class SearchService:
    def search(self, name):
        print("Searching:", name)


class Library:
    def __init__(self):
        self.books = [
            Book("Python"),
            Book("Java")
        ]

    def search_book(self, name):
        service = SearchService()
        service.search(name)


library = Library()
library.search_book("Python")