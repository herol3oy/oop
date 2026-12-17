class Account:
    def __init__(self):
        self._balance = 0
    @property
    def balance(self):
        return self._balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount")
        self._balance += amount
    def withdraw(self, amount):
        if not 0 < amount <= self._balance:
            raise ValueError("Invalid withdrawal")
        self._balance -= amount
a = Account()
a.deposit(100)
a.withdraw(30)
assert a.balance == 70
