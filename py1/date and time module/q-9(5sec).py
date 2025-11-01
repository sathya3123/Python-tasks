from datetime import datetime as d,timedelta
now=d.now()
print("current time",now.strftime("%H:%M:%S"))
#add 5 sec
new_time=now+timedelta(seconds=5)
print("time after 5 sec:",new_time.strftime("%H:%M:%S"))
