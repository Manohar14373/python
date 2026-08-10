#calendar module
'''import calendar
year=2026
month=5
print(calendar.month(year,month))'''


#year
'''import calendar
year=2024
print(calendar.calendar(year))'''


'''import calendar
year=int(input("enter the year:"))
print(calendar.calendar(year))'''


'''import calendar
a=int(input("year"))
b=int(input("month"))
print(calendar.month(a,b))'''


#date & time
'''from datetime import date
a=date.today()
print(a)'''


'''import datetime
a=datetime.datetime.now()
print(a)'''


'''import time
a=time.time()
print(a)#epoch time

b=time.localtime(a)
print(b)

print(f"today date is{b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f" hou min sec is{b.tm_hour}-{b.tm_sec}-{b.tm_sec}")
print(f"wday yday isdst is{b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''


'''import random
import time
for i in range(10):
    a=random.randint(6,8)
    print(a)
    time.sleep(2)'''


