words = {
    "python": "A programming language",
    "computer": "An electronic machine",
    "book": "A collection of written pages",
    "school": "A place for education"
}

word = input("Enter a word: ")

if word in words:
    print("Meaning:", words[word])
else:
    print("Word not found")