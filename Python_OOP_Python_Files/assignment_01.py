class Book:
    pass

book1 = Book()
book1.title = "Python Fundamentals"
book1.author = "Anna Nowak"

book2 = Book()
book2.title = "Algorithms"
book2.author = "Jan Kowalski"

print(book1.title, "-", book1.author)
print(book2.title, "-", book2.author)
book1.title = "Python Step by Step"
print("After update:", book1.title)
print("Second book:", book2.title)
