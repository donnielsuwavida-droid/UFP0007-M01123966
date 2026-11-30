
# Parent class
class Equipment:

    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
        self.available = quantity

    # Show equipment
    def show_equipment(self):
        print(self.name, "-", self.available, "available")

    # Borrow equipment
    def borrow(self):
        if self.available > 0:
            self.available = self.available - 1
            return True
        else:
            return False

    # Return equipment
    def return_item(self):
        self.available = self.available + 1
