class Equipment:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
        self.available = quantity

    def show_equipment(self):
        print(f"{self.name} - {self.available}/{self.quantity} available")

    def borrow(self):
        if self.available > 0:
            self.available -= 1
            return True
        return False

    def return_item(self):
        if self.available < self.quantity:
            self.available += 1
            return True
        return False