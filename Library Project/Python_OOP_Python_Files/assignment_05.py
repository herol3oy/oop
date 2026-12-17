class Book:
    def __init__(self, title, isbn, year):
        self.title = title
        self._isbn = isbn
        self._year = None
        self.year = year

    @property
    def isbn(self):
        return self._isbn

    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        if not isinstance(value, int) or not 1450 <= value <= 2100:
            raise ValueError("Year must be an integer from 1450 to 2100")
        self._year = value

book = Book("Python", "978-83-0000-000-0", 2024)
print("ISBN:", book.isbn)
book.year = 2025
print("Year:", book.year)
try:
    book.year = 1200
except ValueError as error:
    print("Error:", error)
