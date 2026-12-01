# simple bridge class with all relevant attributes input by user in main
class Bridge:

    gravity = float(9.81)

    def __init__(self, material, support_type, length, width, height, load):
        self.material = material
        self.support_type = support_type
        self.length = length
        self.width = width
        self.height = height
        self.load = load

        # necessary values for calculations
        self.c = self.height/2
        self.I = (self.width*(self.height*self.height*self.height))/12

        # Young's Modulus
        self.E_steel = int(200)
        self.E_concrete = int(30)
        self.E_wood = int(10)

        # yield stength
        self.ys_steel = int(250)
        self.ys_concrete = int(30)
        self.ys_wood = int(40)


    def calculate_uniform_load(self):
        return (self.load*self.gravity)/self.length

    def calculate_bending_moment(self):
        if self.material == 1:
            return (self.calculate_uniform_load*(self.length*self.length))/8
        elif self.material == 2:
            return (self.calculate_uniform_load*(self.length*self.length))/12
        else:
            return (self.calculate_uniform_load*(self.length*self.length))/2

    def calculate_stress(self):
        return (self.calculate_bending_moment*self.c)/self.I

    def calculate_deflection(self):
        if self.support_type == 1:
            if self.material == 1:
                return (5*self.calculate_uniform_load*(self.length**4))/(384*self.E_steel*self.I)
            elif self.material == 2:
                return (5*self.calculate_uniform_load*(self.length**4))/(384*self.E_concrete*self.I)
            else:
                return (5*self.calculate_uniform_load*(self.length**4))/(384*self.E_wood*self.I)
        elif self.support_type == 2:
            if self.material == 1:
                return (self.calculate_uniform_load*(self.length**4))/(384*self.E_steel*self.I)
            elif self.material == 2:
                return (self.calculate_uniform_load*(self.length**4))/(384*self.E_concrete*self.I)
            else:
                return (self.calculate_uniform_load*(self.length**4))/(384*self.E_wood*self.I)
        else:
            if self.material == 1:
                return (self.calculate_uniform_load*(self.length**4))/(8*self.E_steel*self.I)
            elif self.material == 2:
                return (self.calculate_uniform_load*(self.length**4))/(8*self.E_concrete*self.I)
            else:
                return (self.calculate_uniform_load*(self.length**4))/(8*self.E_wood*self.I)

    def calculate_safety_factor(self):
        if self.material == 1:
            return self.ys_steel/self.calculate_stress
        elif self.material == 2:
            return self.ys_concrete/self.calculate_stress
        else:
            return self.ys_wood/self.calculate_stress

    
