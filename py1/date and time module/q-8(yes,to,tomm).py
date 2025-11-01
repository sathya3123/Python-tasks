from datetime import datetime as d,timedelta
today=d.now()
yesterday=today-timedelta(days=1)
tomorrow=today+timedelta(days=1)
print(today)
print(yesterday)
print(tomorrow)
