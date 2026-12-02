# simple bridge class with all relevant attributes input by user in main
class Bridge:

    gravity = 9.81

    def __init__(self, material, support_type, length, width, height, load):
        self.material = material
        self.support_type = support_type
        self.length = length
        self.width = width
        self.height = height
        self.load = load

        # necessary values for calculations
        self.c = self.height/2
        self.I = (self.width*(self.height**3))/12

        # Young's Modulus
        self.E_steel = 200e9
        self.E_concrete = 30e9
        self.E_wood = 10e9

        # yield stength
        self.ys_steel = 250e6
        self.ys_concrete = 30e6
        self.ys_wood = 40e6

    # convert uniform load from kg to N/m
    def calculate_uniform_load(self):
        return (self.load*self.gravity)/self.length

    # calculate maximum bending moment using formula that corresponds to bridge support type
    def calculate_bending_moment(self):
        if self.support_type == 1:
            return (self.calculate_uniform_load()*(self.length**2))/8
        elif self.support_type == 2:
            return (self.calculate_uniform_load()*(self.length**2))/12
        else:
            return (self.calculate_uniform_load()*(self.length**2))/2

    # using calculated bending moment, calculate bridge stress
    def calculate_stress(self):
        return (self.calculate_bending_moment()*self.c)/self.I

    # calculate deflection based on support type and material
    def calculate_deflection(self):
        if self.support_type == 1:
            if self.material == 1:
                return (5*self.calculate_uniform_load()*(self.length**4))/(384*self.E_steel*self.I)
            elif self.material == 2:
                return (5*self.calculate_uniform_load()*(self.length**4))/(384*self.E_concrete*self.I)
            else:
                return (5*self.calculate_uniform_load()*(self.length**4))/(384*self.E_wood*self.I)
        elif self.support_type == 2:
            if self.material == 1:
                return (self.calculate_uniform_load()*(self.length**4))/(384*self.E_steel*self.I)
            elif self.material == 2:
                return (self.calculate_uniform_load()*(self.length**4))/(384*self.E_concrete*self.I)
            else:
                return (self.calculate_uniform_load()*(self.length**4))/(384*self.E_wood*self.I)
        else:
            if self.material == 1:
                return (self.calculate_uniform_load()*(self.length**4))/(8*self.E_steel*self.I)
            elif self.material == 2:
                return (self.calculate_uniform_load()*(self.length**4))/(8*self.E_concrete*self.I)
            else:
                return (self.calculate_uniform_load()*(self.length**4))/(8*self.E_wood*self.I)

    # calculate safety factor by dividing Young's Modulus (decided by material) by stress
    def calculate_safety_factor(self):
        if self.material == 1:
            return self.ys_steel/self.calculate_stress()
        elif self.material == 2:
            return self.ys_concrete/self.calculate_stress()
        else:
            return self.ys_wood/self.calculate_stress()

    
