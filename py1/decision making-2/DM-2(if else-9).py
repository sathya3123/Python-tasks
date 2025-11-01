service=int(input("enter the service"))
if (service>5):
    print("eligible for 5 percent bonus")
    salary=int(input("enter the salary"))
    bonus=salary*0.5
    total=salary+bonus
    print("Net Salary",total)
else:
    print("not eligible")

