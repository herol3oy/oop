from abc import ABC, abstractmethod

class LibraryItem(ABC):
    def __init__(self, title):
        self.title = title

    @abstractmethod
    def describe(self):
        pass

    @abstractmethod
    def loan_days(self):
        pass

class PrintedBook(LibraryItem):
    def describe(self):
        return f"Printed: {self.title}"

    def loan_days(self):
        return 28

class EBook(LibraryItem):
    def describe(self):
        return f"Electronic: {self.title}"

    def loan_days(self):
        return 7

items = [PrintedBook("Python"), EBook("Algorithms")]
for item in items:
    print(item.describe(), "-", item.loan_days(), "days")
try:
    LibraryItem("Forbidden Instance")
except TypeError:
    print("Cannot instantiate an abstract class")
