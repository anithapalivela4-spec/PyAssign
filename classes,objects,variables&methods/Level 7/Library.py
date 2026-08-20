class LibraryBook:
    def __init__(self, title):
        self.title = title
        self.issued = False

    def issue(self):
        if not self.issued:
            self.issued = True
            print("Book issued")
        else:
            print("Book already issued")

    def return_book(self):
        self.issued = False
        print("Book returned")

book = LibraryBook("Python Programming")

book.issue()
book.return_book()