'''
#math module
import math
print(math.pi)

#factorial
print(math.factorial(6))

#square root
print(math.sqrt(225))

#power
print(math.pow(3,4))

#largest of 2 number
a=23
b=3
print("Largest:",max(a,b))
print("Smallest:",min(a,b))

#floor and ceiling
n=8.7
print("Floor:",math.floor(n))
print("Ceiling:",math.ceil(n))

#LCM of 12 & 18
print(math.lcm(12,18))

#remainder
print(math.remainder(25,4))

#Random module
import random  as r
print(r.random())

#integer 1 to 100
print(r.randint(1,100))

#10 to 50 step 5
print(r.randrange(10,50,5))

#list
student=["Keeki","Nila","Gojo","Keerthi","Kamatchi"]
print(r.choice(student))

#dice
import random
dice=random.randint(1,6)
print("Dice:",dice)

#OTP 6 digit
import random
OTP=random.randint(100000,999999)
print("Your OTP is:",OTP)

#Time module
import time as t
print(t.ctime())

#current year
print(t.strftime("%y"))

#hours,minutes,sec
print(t.strftime("%H-%M-%S"))

#DD-MM-YYYY format
print(t.strftime("%d-%m-%y"))

#wait 5 sec
print("welcome")
t.sleep(5)
print("Python")

#Pywhatkit module
import pywhatkit as pk
print(pk.search("python"))
print(pk.playonyt("python"))
print(pk.info("python"))
print(pk.sendwhatmsg("+919043673017","hii",1,12))
print(pk.show_history())

#date time module
import datetime as dt
now=dt.datetime.now()
print(now)
print(now.date())
print(now.strftime("%d-%m-%y"))
print(now.strftime("%H-%M-%S"))
print(now.weekday())
print(now.microsecond())

#calender module
import calender as c
print(c.calender(2027))
print(c.calender(2026,12))
print(c.isleap(2028))
print(c.mothname[5])
print(c.mothcalender(2028,2))
print(c.leapdays(2020,2030))

#Web browser module
import webbrowser as wb
print(wb.open("http://google.com"))
print(wb.open_new("http://Hackerrank.com"))
print(wb.open_new_tap("http://github.com"))

#Pillow module
import image as img
img=image.open(r"C:/Users/ELCOT/OneDrive/Pictures/Camera Roll/WhatsApp Image 2026-08-30 at 1.39.06 PM.jpeg")
img.show()
img.rotate(90)
img.rotate(180)
img.save(r"C:/Users/ELCOT/OneDrive/Pictures/Camera Roll/WhatsApp Image 2026-08-30 at 1.39.06 PM.jpeg")
'''
#Mini project challenge
#generate OTP
import random
OTP=random.randint(100000,999999)
print("Your OTP is:",OTP)

#Digital clock
import datetime as dt
now=dt.datetime.now()
print(now)

#student birthday calender
import calender as c
bday=int(input("enter a bday date:"))
print(c.month(2026,bday))






