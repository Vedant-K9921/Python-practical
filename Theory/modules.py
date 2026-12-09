import datetime
print(datetime.timedelta())
print(datetime.date.today())
print(datetime.datetime.now())
print(datetime.datetime.now().strftime("%H %M %S"))
print(datetime.timedelta(days=10,hours=5))
print(datetime.datetime.now()-datetime.timedelta(days=10,hours=5))