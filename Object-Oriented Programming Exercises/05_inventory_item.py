class InventoryItem:
    def __init__(self, name):
        self.name = name
        self._quantity = 0
    @property
    def quantity(self):
        return self._quantity
    def receive(self, count):
        if count <= 0:
            raise ValueError("Invalid count")
        self._quantity += count
    def sell(self, count):
        if not 0 < count <= self._quantity:
            raise ValueError("Insufficient stock")
        self._quantity -= count
item = InventoryItem("Pen")
item.receive(10)
item.sell(3)
assert item.quantity == 7
