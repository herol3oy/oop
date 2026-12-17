class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
    def describe(self):
        return f"{self.name}: {self.student_id}"
a = Student("Ada", 101)
b = Student("Ben", 102)
assert a.describe() == "Ada: 101"
assert b.describe() == "Ben: 102"
