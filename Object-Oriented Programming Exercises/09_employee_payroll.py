from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def pay(self): ...
class Salaried(Employee):
    def __init__(self, salary):
        self.salary = salary
    def pay(self):
        return self.salary
class Hourly(Employee):
    def __init__(self, hours, rate):
        self.hours, self.rate = hours, rate
    def pay(self):
        return self.hours * self.rate
staff = [Salaried(1000), Hourly(20, 15)]
assert sum(e.pay() for e in staff) == 1300
