class Book:
    def __init__(self, title):
        self.title = title


class Library:
    def __init__(self):
        self.books = [
            Book("Python"),
            Book("Java"),
            Book("SQL")
        ]

    def show_books(self):
        for book in self.books:
            print(book.title)


l = Library()
l.show_books()