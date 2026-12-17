class Book:
    def __init__(self, title):
        self.title = title

    def loan_days(self):
        return 14

class PrintedBook(Book):
    def loan_days(self):
        return 28

class EBook(Book):
    def loan_days(self):
        return 7

books = [
    Book("General Book"),
    PrintedBook("Printed Textbook"),
    EBook("Python E-book"),
]
for book in books:
    print(book.title, "-", book.loan_days(), "days")
