class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        return f"{self.title} - {self.author}"

class PrintedBook(Book):
    def __init__(self, title, author, pages):
        super().__init__(title, author)
        self.pages = pages

class EBook(Book):
    def __init__(self, title, author, size_mb):
        super().__init__(title, author)
        self.size_mb = size_mb

paper = PrintedBook("Python", "A. Nowak", 320)
digital = EBook("Algorithms", "J. Kowalski", 5.5)
print(paper.describe(), "pages:", paper.pages)
print(digital.describe(), "MB:", digital.size_mb)
print(isinstance(paper, Book))
