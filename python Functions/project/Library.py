books = {}


def add_book():
    book_id = input("Enter book ID: ")
    name = input("Enter book name: ")

    books[book_id] = {
        "name": name,
        "issued": False
    }

    print("Book added")


def search_book():
    book_id = input("Enter book ID: ")

    if book_id in books:
        print(books[book_id])
    else:
        print("Book not found")


def issue_book():
    book_id = input("Enter book ID: ")

    if book_id in books:
        if books[book_id]["issued"]:
            print("Book already issued")
        else:
            books[book_id]["issued"] = True
            print("Book issued")
    else:
        print("Book not found")


def return_book():
    book_id = input("Enter book ID: ")

    if book_id in books:
        books[book_id]["issued"] = False
        print("Book returned")
    else:
        print("Book not found")


def display_books():
    print("\nAvailable Books")

    for book_id, book in books.items():
        if not book["issued"]:
            print(book_id, ":", book["name"])


while True:
    print("\n1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Available Books")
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