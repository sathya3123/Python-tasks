import datetime
year=int(input("enter the year"))
try:
    leap=datetime.date(year,2,29)
    print(year,"it is leap year")
except:
    print(year,"it is not leap year")
