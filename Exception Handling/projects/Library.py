class BookNotAvailableError(Exception):
    pass

class InvalidBookIDError(Exception):
    pass

class DuplicateBookError(Exception):
    pass


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book_id, name):
        if book_id in self.books:
            raise DuplicateBookError("Book already exists.")

        self.books[book_id] = name

    def issue_book(self, book_id):
        if book_id not in self.books:
            raise InvalidBookIDError("Invalid book ID.")

        print("Book issued:", self.books[book_id])
        del self.books[book_id]


library = Library()

try:
    library.add_book("B101", "Python")
    library.issue_book("B101")

except (DuplicateBookError, InvalidBookIDError, BookNotAvailableError) as e:
    print(e)