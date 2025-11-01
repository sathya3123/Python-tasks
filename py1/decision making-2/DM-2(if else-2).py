a=int(input("enter the value"))
b=int(input("enter the value"))
c=int(input("enter the value"))
if (a==b==c):
    print("it is equilateral triangle")
elif (a==b) or (b==c) or (c==a):
    print("it is isosceles triangle")
else:
    print("it is scalene triangle")
