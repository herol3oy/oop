class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
    @property
    def celsius(self):
        return self._celsius
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value
    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32
t = Temperature(0)
assert t.fahrenheit == 32
t.celsius = 100
assert t.fahrenheit == 212
