
# Import parent class
from equipment import Equipment


# Arduino child class
class ArduinoKit(Equipment):

    def __init__(self, name, quantity, kit_type):
        super().__init__(name, quantity)
        self.kit_type = kit_type
