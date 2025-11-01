t=int(input("enter the tamil mark"))
e=int(input("enter the english mark"))
m=int(input("enter the maths mark"))
sc=int(input("enter the science mark"))
so=int(input("enter the social mark"))
total= (t+e+m+sc+so)
print("total mark is",total)
if (total >=400 and total <=450):
    print("A grade")
elif (total >=350 and total <=400):
    print("B grade")
elif (total >=300 and total <=350):
    print("C grade")
elif (total >250 and total <=300):
    print("D grade")
else:
    print("fail")
    
