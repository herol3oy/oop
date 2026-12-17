from dataclasses import dataclass
@dataclass(frozen=True)
class Book:
    isbn: str
    title: str
class Library:
    def __init__(self, books):
        self._books = {b.isbn: b for b in books}
        self._loans = set()
    def available(self, isbn):
        return isbn in self._books and isbn not in self._loans
    def borrow(self, isbn):
        if not self.available(isbn):
            raise ValueError("Unavailable")
        self._loans.add(isbn)
    def return_book(self, isbn):
        self._loans.remove(isbn)
l = Library([Book("1", "Python")])
l.borrow("1")
assert not l.available("1")
l.return_book("1")
assert l.available("1")
