class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def find_by_title(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def list_titles(self):
        for book in self.books:
            print(book.title)

library = Library("School Library")
library.add_book(Book("Python", "A. Nowak"))
library.add_book(Book("Algorithms", "J. Kowalski"))
library.list_titles()
found = library.find_by_title("python")
print("Found:", found.author if found else "not found")
