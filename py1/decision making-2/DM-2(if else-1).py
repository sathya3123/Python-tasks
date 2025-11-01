temperature=int(input("enter the temperature"))
if (temperature <0):
    print("freezing weather")
elif (temperature >=0 and temperature <10):
    print("very cold weather")
elif (temperature >=10 and temperature <20):
    print("cold weather")
elif (temperature >=20 and temperature <30):
    print("normal weather")
elif (temperature >=30 and temperature <40):
    print("hot weather")
else:
    print("very hot weather")
