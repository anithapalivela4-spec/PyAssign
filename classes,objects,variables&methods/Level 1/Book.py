class Book:

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price


# Create two objects
book1 = Book("Python Programming", "John", 500)
book2 = Book("Java Programming", "David", 600)

# Display details
print("Book 1")
print("Title:", book1.title)
print("Author:", book1.author)
print("Price:", book1.price)

print()

print("Book 2")
print("Title:", book2.title)
print("Author:", book2.author)
print("Price:", book2.price)