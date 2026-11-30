
# Import parent class
from equipment import Equipment


# Laptop child class
class Laptop(Equipment):

    def __init__(self, name, quantity, brand):
        super().__init__(name, quantity)
        self.brand = brand
