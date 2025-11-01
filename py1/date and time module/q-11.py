import datetime as d
today=d.date.today()
week_num=today.isocalendar()[1]
print("week number is",week_num)
