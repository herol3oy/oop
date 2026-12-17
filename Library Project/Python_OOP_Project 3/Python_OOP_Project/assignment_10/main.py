import json
from pathlib import Path

class Book:
    def __init__(self, title, available=True):
        self.title = title
        self.available = available

    def loan_days(self):
        return 14

    def to_dict(self):
        return {"type": "book", "title": self.title,
                "available": self.available}

class PrintedBook(Book):
    def loan_days(self):
        return 28

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "printed"
        return data

class EBook(Book):
    def loan_days(self):
        return 7

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "ebook"
        return data

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def save(self, path):
        data = [book.to_dict() for book in self.books]
        Path(path).write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8")

    def load(self, path):
        records = json.loads(Path(path).read_text(encoding="utf-8"))
        types = {"book": Book, "printed": PrintedBook, "ebook": EBook}
        self.books = []
        for record in records:
            kind = record["type"]
            if kind not in types:
                raise ValueError(f"Unknown type: {kind}")
            book = types[kind](record["title"], record["available"])
            self.add_book(book)

    def show(self):
        for book in self.books:
            print(book.title, "-", book.loan_days(), "days",
                  "- available:", book.available)

library = Library()
library.add_book(PrintedBook("Python"))
library.add_book(EBook("Algorithms", False))
file_path = "biblioteka_oop.json"
library.save(file_path)
reloaded = Library()
reloaded.load(file_path)
reloaded.show()
