from datetime import datetime as d,timedelta
x=d.now()
z=x-timedelta(5)
z=x-timedelta(days=5)
print("5 days  before",z)
print("5 days before",z.date())
