#System module

'''import sys
print(sys.path)'''

'''for i in sys.path:
    print(i)'''

'''print(sys.version)'''

#OS module

'''import os'''
'''print(os.path)'''

'''print(os.getcwd())'''

'''print(os.listdir())'''

'''print(os.chdir("C:\\Users\\mahes\\Downloads\\codegnan 029 DSA"))
print(os.listdir())'''

'''print(os.mkdir("april"))
print(os.listdir())'''

#random module
'''To generate random number in python, Randint function is used. This function is defined in random module
Python defines a set of functions that are used to generate or manuplicate random numbers through the random module'''

'''import random
a = random.sample(range(10,30),5)
print(a)'''

#randint()
'''import random
a = random.randint(40,60)
print(a)'''

#choice()
'''import random
a = [10,20,30,40,50]
b = random.choice(a)
print(b)'''

#task
'''import random
while True:
    n = int(input("Enter the roll of dice: "))
    a = random.randint(1,6)
    print(a)
    option = int(input("enter option 1.yes/2.no:"))
    if option==1:
        continue
    elif option==2:
        print("No")
        print("stop")
        break'''

#calendar module
'''import calendar
year = 2026
month = 4
print(calendar.month(year,month))'''

'''import calendar
year = 2027
print(calendar.calendar(year))'''

'''import calendar
year = int(input("Enter the year: "))
month = int(input("Enter the month: "))
print(calendar.month(year, month))'''

'''import calendar
year = int(input("Enter the year: "))
print(calendar.calendar(year))'''

#date and time
'''from datetime import date
a = date.today( )
print(a)'''

'''import datetime
a = datetime.datetime.now( )
print(a)'''

'''import time
a = time.time( )
print(a)

b = time.localtime(a)
print(b)
print(f"today date: {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"time now: {b.tm_hour}:{b.tm_min}:{b.tm_sec}")
print(f"Wday and Yearday: {b.tm_wday}-{b.tm_yday}")'''

