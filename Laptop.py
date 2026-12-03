from equipment import Equipment


class Laptop(Equipment):
    def __init__(self, name, quantity, brand):
        super().__init__(name, quantity)
        self.brand = brand

    def show_equipment(self):
        print(f"{self.name} ({self.brand}) - {self.available}/{self.quantity} available")