from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
    def perimeter(self):
        pass
class circle(shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.17*self.radius**2
    def perimeter(self):
        return 2*3.17*self.radius
class triangle(shape):
    def __init__(self,base,height):
        self.base=base
        self.height=height
    def area(self):
        return self.base*self.height*(1/2)
    def perimeter(self):
        return self.base+self.base+self.base
circle=circle(3)
triangle=triangle(3,4)
print("area of circle",circle.area())
print("perimeter of circle",circle.perimeter())
print("area of triangle",triangle.area())
print("perimeter of triangle",triangle.perimeter())
