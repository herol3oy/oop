class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} ({self.year}), author: {self.author}"

book1 = Book("Python Fundamentals", "Anna Nowak", 2024)
book2 = Book("Algorithms", "Jan Kowalski", 2022)
print(book1)
print(book2)
