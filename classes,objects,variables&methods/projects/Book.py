class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = False

    def display(self):
        status = "Issued" if self.issued else "Available"

        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Status:", status)
        print()


books = []


def add_book():
    book_id = int(input("Enter Book ID: "))
    title = input("Enter Title: ")
    author = input("Enter Author: ")

    book = Book(book_id, title, author)
    books.append(book)

    print("Book added successfully")


def search_book():
    title = input("Enter Book Title: ")

    for book in books:
        if book.title.lower() == title.lower():
            book.display()
            return

    print("Book not found")


def issue_book():
    book_id = int(input("Enter Book ID: "))

    for book in books:
        if book.book_id == book_id:
            if not book.issued:
                book.issued = True
                print("Book issued successfully")
            else:
                print("Book is already issued")
            return

    print("Book not found")


def return_book():
    book_id = int(input("Enter Book ID: "))

    for book in books:
        if book.book_id == book_id:
            book.issued = False
            print("Book returned successfully")
            return

    print("Book not found")


def display_books():
    for book in books:
        book.display()


while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_book()
    elif choice == 2:
        search_book()
    elif choice == 3:
        issue_book()
    elif choice == 4:
        return_book()
    elif choice == 5:
        display_books()
    elif choice == 6:
        break
    else:
        print("Invalid choice")