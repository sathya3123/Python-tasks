import datetime
now=datetime.datetime.now()
print("current date and time:",now)
print("current year:",now.year)
print("Month of year:",now.month)
print("week num of year",now.isocalendar()[1])
if now.weekday()>5:
    print("its week end")
else:
    print("its week day")
print("day of year",now.timetuple().tm_yday)
print("day of month:",now.day)
print("day of week(0=mon):",now.weekday())
