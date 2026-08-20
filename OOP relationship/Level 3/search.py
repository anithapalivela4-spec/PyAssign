class SearchService:
    def search(self, book):
        print("Searching for:", book)


class Library:
    def find_book(self, book):
        service = SearchService()
        service.search(book)


l = Library()
l.find_book("Python")