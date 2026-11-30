# simple bridge class with all relevant attributes input by user in main
class Bridge:
    def __init__(self, material, support_type, length, load):
        self.material = material
        self.support_type = support_type
        self.length = length
        self.load = load
        