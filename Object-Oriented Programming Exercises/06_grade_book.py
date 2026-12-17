class GradeBook:
    def __init__(self):
        self._grades = []
    def add(self, grade):
        if not 0 <= grade <= 100:
            raise ValueError("Invalid grade")
        self._grades.append(grade)
    @property
    def grades(self):
        return tuple(self._grades)
    def average(self):
        return sum(self._grades) / len(self._grades) if self._grades else 0
g = GradeBook()
g.add(80)
g.add(90)
assert g.grades == (80, 90) and g.average() == 85
