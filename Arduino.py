from equipment import Equipment


class ArduinoKit(Equipment):
    def __init__(self, name, quantity, kit_type):
        super().__init__(name, quantity)
        self.kit_type = kit_type

    def show_equipment(self):
        print(f"{self.name} [{self.kit_type} Kit] - {self.available}/{self.quantity} available")