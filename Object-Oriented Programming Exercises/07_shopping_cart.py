from dataclasses import dataclass
@dataclass(frozen=True)
class Product:
    name: str
    price: int
    def __post_init__(self):
        if self.price < 0:
            raise ValueError("Negative price")
class Cart:
    def __init__(self):
        self._lines = []
    def add(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Invalid quantity")
        self._lines.append((product, quantity))
    def total(self):
        return sum(p.price * q for p, q in self._lines)
c = Cart()
c.add(Product("Book", 20), 2)
assert c.total() == 40
