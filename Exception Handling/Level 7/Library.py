class BookNotAvailableError(Exception):
    pass

class Library:
    def __init__(self):
        self.books = ["Python", "Java", "HTML"]

    def issue_book(self, book):
        if book not in self.books:
            raise BookNotAvailableError("Book is not available.")

        self.books.remove(book)
        print("Book issued:", book)

library = Library()

try:
    library.issue_book("C++")
except BookNotAvailableError as e:
    print(e)