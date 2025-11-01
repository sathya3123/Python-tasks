unit=int(input("enter the unit"))
if (unit >=1 and unit <=100):
    print("eb is free")
elif (unit >=200 and unit <500):
    print("eb for 1 unit is Rs.5")
elif (unit >=500 and unit <1000):
    print("eb for 1 unit is Rs.7.25")
else:
    print("please contact electricity board")
