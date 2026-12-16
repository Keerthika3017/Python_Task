'''
#Part 1
#File handling
f=open("Welcome.txt","w")
f.write("Welcome to Python programming \n")
print("created")
f.close

f=open("student.txt","w")
f.write("Student Name:Keerthi \n")
f.write("Department:B.sc \n")
f.write("Age:20 \n")
f.write("Mark:95")
print("Created")
f.close()

#Read
f=open("student.txt","r")
data=f.read()
print(data)
f.close()

#Append Phone no.
f=open("student.txt","a")
f.write("\nPhone number:1234567890")
f.close()
f=open("student.txt","r")
data=f.read()
print(data)
f.close()

#os module
import os
print(os.path.exists("student.txt"))
'''
#Delete
import os
from operator import index

file="student.txt"
if os.path.exists(file):
    os.remove(file)
    print("file removed successfully")
else:
    print("file does not exists")
'''
#For loop
f=open("student.txt","r")
for line in f:
    print(line.strip())
f.close()

#with open
with open("student.txt","w")as f:
    f.write("hello \n")
    f.write("world \n")
    f.write("python")
with open("student.txt","r")as f:
    print(f.read())

#file Handling
#count
with open("student.txt","r")as f:
    a=f.read()
    b=a.strip()
    print("Total:",len(a))

#no. word
with open("student.txt","r")as f:
    a=f.read()
    b=a.split()
    print("Total:",len(b))

#No. lines
f=open("student.txt","r")
lines=f.readline()
print("Total number of lines:",len(lines))
f.close()

#a appears
with open("student.txt","r")as f:
    data=f.read()
    count=data.count('a')
    print("A appears:",count,"times")

#Create 5 student name
f=open("student.txt","w")
f.write("student name:Keerthi \n")
f.write("student name:Raj \n")
f.write("student name:Nila \n")
f.write("student name:Gojo \n")
f.write("student name:Revathi \n")
f.close()
f=open("student.txt","r")
for name in f:
    print(name.strip())
f.close()

#read python
f=open("student.txt","r")
for line in f:
    if "python" in line:
        print(line)
f.close()

#Exception Handling
#value Error
a=int(input("enter a number:"))
print(a)

#Zero divisible error
a=int(input("enter a num:"))
b=int(input("enter b num:"))
print(a/b)

#type error
a=10
b="python"
print(a+b)

#index error
a=[1,2,3,4,5]
print(a[10])
'''


