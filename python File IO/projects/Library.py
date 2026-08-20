import json

filename = "library.json"

try:
    with open(filename, "r") as file:
        books = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    books = []

while True:
    print("\n1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book = {
            "id": input("Book ID: "),
            "title": input("Title: "),
            "author": input("Author: ")
        }

        books.append(book)

        with open(filename, "w") as file:
            json.dump(books, file, indent=4)

        print("Book added.")

    elif choice == "2":
        for book in books:
            print(book)

    elif choice == "3":
        book_id = input("Enter Book ID: ")

        for book in books:
            if book["id"] == book_id:
                print(book)
                break
        else:
            print("Book not found.")

    elif choice == "4":
        break

    else:
        print("Invalid choice.")