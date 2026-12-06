import datetime

x = datetime.datetime.now()
print(x)     # 2026-12-06 18:27:15.266176

print(x.year)       # 2026

print(x.strftime("%a"))     # Sun       Weekday, short version
print(x.strftime("%A"))     # Sunday    Weekday, full version
print(x.strftime("%w"))     # 0         Weekday as a number 0-6, 0 is Sunday
print(x.strftime("%d"))     # 06        Day of month 01-31
print(x.strftime("%b"))     # Dec       Month name, short version
print(x.strftime("%B"))     # December  Month name, full version
print(x.strftime("%m"))     # 12        Month as a number 01-12
print(x.strftime("%y"))     # 26        Year, short version
print(x.strftime("%Y"))     # 2026      Year, full version
print(x.strftime("%H"))     # 18        Hour 00-23
print(x.strftime("%I"))     # 06        Hour 00-12
print(x.strftime("%p"))     # PM        AM/PM
print(x.strftime("%C"))     # 20        Century


