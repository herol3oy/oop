class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        if not self.available:
            return False
        self.available = False
        return True

    def return_book(self):
        if self.available:
            return False
        self.available = True
        return True

book = Book("Python Fundamentals", "Anna Nowak")
print("First borrowing attempt:", book.borrow())
print("Second borrowing attempt:", book.borrow())
print("Return:", book.return_book())
print("Available:", book.available)
