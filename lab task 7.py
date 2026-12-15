'''
#line plot
import matplotlib.pyplot as plt
student=["Keerthi,Keeki,Nila,Gojo,Keerthika"]
marks=[50,45,67,87,56]
plt.title("student,marks")
plt.xlabel("student")
plt.ylabel("marks")
plt.show()

moths=["January,February,March,April,May,June"]
tem=[28,43,12,34,21,23]
plt.title("months,tem")
plt.xlabel("months")
plt.ylabel("tem")
plt.show()

subject=["Tamil,English,Math,Science,Social"]
marks=["89,78,80,76,78"]
plt.title("subject,marks")
plt.xlabel("subject")
plt.ylabel("marks")
plt.show()
'''
from asyncio import constants

#bar plot
import matplotlib.pyplot as plt
import stats

student=["s1,s2,s3,s4,s5"]
marks=[56,76,45,68,87]
plt.bar(student,marks)
plt.title("student marks")
plt.xlabel("student")
plt.ylabel("marks")
plt.show()

protect=["tv,f,w,fan,light"]
sales=[50,43,67,12,10]
plt.bar(protect,sales)
plt.title("Sales of protect")
plt.xlabel("protect")
plt.ylabel("sales")
plt.show()

dept=["BCA","BSc","BCom","BBA","MCA"]
count=[70,55,85,45,60]
plt.bar(dept,count)
plt.title("Students in Departments")
plt.xlabel("Department")
plt.ylabel("Students")
plt.show()

#Scatter plot
x=[2,4,6,8,10]
y=[10,20,30,40,50]
plt.scatter(x,y)
plt.title("Scatter Plot")
plt.show()

hours=[3,4,5,6,7,8]
exam=[52,61,70,78,84,91]
plt.scatter(hours,exam)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

x1=[1,2,3,4,5,6]
y1=[15,25,20,35,30,45]
plt.scatter(x1,y1,color="green")
plt.title("Colored Scatter Plot")
plt.show()

#Histogram
h_marks=[48,55,62,65,70,74,78,82,88,91]
plt.hist(h_marks)
plt.title("Student Marks Histogram")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()

age=[15,18,20,22,25,27,30,33,36,39,41,45,48,52,58]
plt.hist(age)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

rand_marks=[52,68,74,81,95,60,77,88,63,71]
plt.hist(rand_marks,bins=5)
plt.title("Marks with 5 Bins")
plt.show()

#SciPy
#Scientific Constants
print("Speed of light:",constants.c)
print("Gravitational constant:",constants.G)
print("Pi:",constants.pi)
print("Standard gravity:",constants.g)

#Statistical Operations
marks=[50,60,70,80,90]
print("Mean:",stats.tmean(marks))
numbers=[10,20,20,30,40,20,50]
print("Mode:",stats.mode(numbers).mode)
stud_marks=[58,64,72,64,80,85,64,90,76,70]
print("Mean:",stats.tmean(stud_marks))
print("Mode:",stats.mode(stud_marks).mode)

#Optimization
def f1(x):
    return x**2+5*x+6


def minimize(f1, param):
    pass


r1=minimize(f1,0)
print("Minimum value:",r1.fun)
def f2(x):
    return x**2-4*x+4
r2=minimize(f2,0)
print("Minimum value:",r2.fun)
def f3(x):
    return x**2+6*x+8
r3=minimize(f3,0)
print("Minimum point:",r3.x[0])

#Turtle Graphics
t=turtle.Turtle()
t.forward(150)
t.reset()
for i in range(3):
    t.forward(100)
    t.left(120)
t.reset()

for i in range(4):
    t.forward(100)
    t.left(90)
t.reset()

for i in range(2):
    t.forward(150)
    t.left(90)
    t.forward(80)
    t.left(90)
t.reset()
t.circle(100)
t.reset()
t.shape("turtle")
t.forward(50)
t.shape("arrow")
t.forward(50)
t.shape("circle")
t.forward(50)
#Creative Drawings
t.reset()
colors=["red","blue","green","orange"]
for i in range(40):
    t.color(colors[i%4])
    t.forward(i*4)
    t.right(91)
t.reset()
for i in range(6):
    t.forward(100)
    t.right(60)
t.reset()
for i in range(5):
    t.forward(100)
    t.right(72)
t.reset()
for i in range(5):
    t.forward(150)
    t.right(144)
t.reset()
t.speed(0)
fcolors=["red","yellow","pink","purple"]
for i in range(12):
    t.color(fcolors[i%4])
    t.circle(80)
    t.right(30)
#Mini Projects
#Student Marks Visualization
s_names=[]
s_marks=[]
for i in range(5):
    name=input("Enter student name: ")
    mark=int(input("Enter marks: "))
    s_names.append(name)
    s_marks.append(mark)
plt.bar(s_names,s_marks)
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()
#Monthly Sales Analysis
m=["Jan","Feb","Mar","Apr","May","Jun"]
s=[11000,14500,8500,13000,17500,15000]
plt.plot(m,s)
plt.title("Monthly Sales Line Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
plt.bar(m,s)
plt.title("Monthly Sales Bar Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
#House Drawing
t.reset()
t.color("blue")
for i in range(4):
    t.forward(100)
    t.left(90)
t.penup()
t.goto(0,100)
t.pendown()
t.color("red")
for i in range(3):
    t.forward(100)
    t.left(120)
t.penup()
t.goto(35,0)
t.pendown()
t.color("brown")
for i in range(2):
    t.forward(30)
    t.left(90)
    t.forward(45)
    t.left(90)
t.penup()
t.goto(10,55)
t.pendown()
t.color("green")
for i in range(4):
    t.forward(20)
    t.left(90)
t.penup()
t.goto(70,55)
t.pendown()
for i in range(4):
    t.forward(20)
    t.left(90)
turtle.done()
#Student Performance Analysis
p_marks=[62,74,80,85,74,90,68,74,82,79]
print("Mean:",stats.tmean(p_marks))
print("Mode:",stats.mode(p_marks).mode)
plt.hist(p_marks)
plt.title("Student Performance")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()
