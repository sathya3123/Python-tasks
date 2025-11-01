x=int(input("enter the number"))
y=int(input("enter the number"))
if (x>0) and (y>0):
    print("x and y lies in quadrant-1")
elif (x<0) and (y>0):
    print("x and y lies in quadrant-2")
elif (x>0) and (y<0):
    print("x and y lies in quadrant-4")
else:
    print("x and y lies in quadrant-3")
