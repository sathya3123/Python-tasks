from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def volume(self):
        pass
class cylinder(shape):
    def __init__(self,radius,height):
        self.radius=radius
        self.height=height
    def volume(self):
        return 3.17*self.radius**2*self.height
class cone(shape):
    def __init__(self,radius,height):
        self.radius=radius
        self.height=height
    def volume(self):
        return 3.17*self.radius**2*self.height*(1/3)
class sphere(shape):
    def __init__(self,radius):
        self.radius=radius
    def volume(self):
        return 3.17*self.radius**3*(4/3)    
    
cylinder=cylinder(2,3)
cone=cone(3,5)
sphere=sphere(2)
print("volume of cylinder",cylinder.volume())
print("volume of cone",cone.volume())
print("volume of sphere",sphere.volume())
