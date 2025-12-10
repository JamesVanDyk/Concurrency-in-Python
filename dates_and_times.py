#James Van Dyk
#concurrency.py
#13.1 - 13.3


import time

d = time.ctime()
#13.1
with open("today.txt", "w") as f:
    f.write(d + "\n")

#13.2
with open("today.txt", "r") as f:
    today_string = f.read()
print(today_string)

#13.3
fmt = "%a %b %d %H:%M:%S %Y"
print(time.strptime(today_string.strip(), fmt))