class BookUnavailableError(Exception):
    pass

class Book:
    def __init__(self, title):
        self.title = title
        self._available = True

    @property
    def available(self):
        return self._available

    def borrow(self):
        if not self._available:
            raise BookUnavailableError("The book is already borrowed")
        self._available = False

    def return_book(self):
        if self._available:
            raise ValueError("The book is not borrowed")
        self._available = True

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def find(self, title):
        for book in self.books:
            if book.title == title:
                return book
        raise LookupError("Book not found")

    def borrow(self, title):
        self.find(title).borrow()

    def return_book(self, title):
        self.find(title).return_book()

library = Library()
library.add_book(Book("Python"))
library.borrow("Python")
try:
    library.borrow("Python")
except BookUnavailableError as error:
    print("Error:", error)
library.return_book("Python")
print("Available:", library.find("Python").available)
