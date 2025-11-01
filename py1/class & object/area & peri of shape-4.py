class circle:
    def area(r):
        area=3.17*(r**2)
        print("area of circle is",area)
    def perimeter(r):
        peri=2*3.17*r
        print("perimeter of circle is",peri)
class triangle:
    def area(h,b):
        area=(b*h)/2
        print("area of triangle",area)
    def perimeter(a,b,c):
        peri=a+b+c
        print("perimeter of triangle",peri)
class square:
    def area(a):
        area=a**2
        print("area of square",area)
    def perimeter(a):
        peri=4*a
        print("perimeter of square",peri)
obj1=circle
obj2=triangle
obj3=square
obj1.area(2)
obj1.perimeter(3)
obj2.area(2,3)
obj2.perimeter(1,2,3)
obj3.area(4)
obj3.perimeter(3)

        
