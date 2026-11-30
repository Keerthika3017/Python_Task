#pre defined function
#length
print(len("keerthi"))
#max
print(max(10,20,30))
#min
print(min(23,32,46))
#sum
a=[10,30,20,5]
print(sum(a))
#sort
#upper
a="keerthi"
print(a.upper())
#lower
a="KEERTHI"
print(a.lower())
#count
s="livewire"
count=(s.count("a"))+(s.count("e"))+(s.count("i"))+(s.count("o"))+(s.count("u"))
print(count)
#abs
print(abs(-25))
#remove
text="programming"
print(set(text))

#user defined function
#add
def add(a,b):
    print("ADD:",a+b)
add(3,8)

#area of the rectangle
def area(length,breath):
    print(length*breath)
area(15,10)

#even or odd
def check(n):
    if n%2==0:
        print("even")
    else:
        print("odd")
check(34)
check(3)

#largest of 3
def largest(a,b,c):
    print(max(a,b,c))
largest(6,78,76)

#simple intrest
def check(p,r,t):
    print(p*r*t)
check(1500,4,6)

#eligible for vote
def check(n):
    if n>=18:
        print("Eligible for vote")
    else:
        print("not eligible")
check(54)
check(17)

#factorial
def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
print(fact(5))

#prime
def prime(n):
    if n<=1:
        print("not Prime")
    else:
        for i in range(2,n):
            if n%i==0:
                print("not Prime")
                break
            else:
                print("Prime")
prime(7)
#reverse
def reverse(s):
    print(s[::-1])
reverse("python")

#palindrome used in string
def palindrome(s):
    if s==s[::-1]:
        print("Palindrome")
    else:
        print("not Palindrome")
palindrome("madam")
palindrome("moon")

#Recursion
#5 time
def name(n):
    if n==0:
        return
    print("Keerthika")
    name(n-1)
name(5)

# 1 to 10
def number(n):
    if n==11:
        return
    print(n)
    number(n+1)
number(1)

# 10 to 1
def number(n):
    if n==0:
        return
    print(n)
    number(n-1)
number(10)

#even 2 to 20
def even(n):
    if n==22:
        return
    print(n)
    even(n+2)
even(2)

#odd 1 to 19
def odd(n):
    if n>19:
        return
    print(n)
    odd(n+2)
odd(1)

#sum of 1 N natural number
def num(n):
    if n==0:
        return 0
    return n+num(n-1)
print(num(3))

#factorial
def fact(n):
    if n==0:
        return 1
    return n*fact(n-1)
print(fact(6))

#power
def power(a,b):
    if b==0:
        return 1
    return a*power(a,b-1)
print(power(2,3))

#sum of digit
def sum(n):
    if n==0:
        return 0
    return n%10+sum(n//10)
print(sum(12345))

#fibonacci series
def fib(n):
    if n<=1:
        return n
    return fib(n-1)+fib(n-2)
for i in range(7):
 print(fib(i))

#lambda function
#Addition
add=lambda a,b:a+b
print(add(10,45))

#difference
sub=lambda a,b:a-b
print(sub(23,12))

#protect
mul=lambda a,b:a*b
print(mul(3,5))

#square
s=lambda n:n*n
print(s(4))

#cube
cube=lambda n:n*n*n
print(cube(3))

#even or odd
check=lambda n:"Even" if n%2==0 else "Odd"
print(check(6))

#largest of 2
largest=lambda a,b:a if a>b else b
print(largest(12,34))

#area of rectangle
area=lambda l,b:l*b
print(area(5,2))

#simple intrest
intrest=lambda p,r,t:p*r*t
print(intrest(1200,2,6))

#Mapping
#square
a=[1,2,3,4]
print(list(map(lambda b:b*b,a)))

#cube
print(list(map(lambda b:b*b*b,a)))

#multiply by 5
print(list(map(lambda b:b*5,a)))

#Add 10
print(list(map(lambda b:b+10,a)))

#upper
name=["keerthi"]
print(list(map(str.upper,name)))

#lower
name=["KEERTHI"]
print(list(map(str.lower,name)))

#string into integer
a=["10","20","30"]
print(list(map(int,a)))

#lenth of word
a=["apple","mango","cherry"]
print(list(map(len,a)))

#add 2 list
a=[1,3,5,8]
b=[2,6,7,4]
print(list(map(lambda x,y:x+y,a,b)))

#Filtering
#even  number
a=[1,2,3,4,5,6]
print(list(filter(lambda x:x%2==0,a)))

#odd number
print(list(filter(lambda x:x%2!=0,a)))

#greater than 10
a=[12,3,45,67,5]
print(list(filter(lambda x:x>10,a)))

#less than 50
a=[90,89,76,34,5,23]
print(list(filter(lambda x:x<50,a)))

#possitive number
a=[-2,-78,45,34]
print(list(filter(lambda x:x>0,a)))

#negative number
print(list(filter(lambda x:x<0,a)))

#divisible by 5
a=[54,34,56]
print(list(filter(lambda x:x%5==0,a)))

#starting with A
a=["arjun","karan","raj","arul"]
print(list(filter(lambda x:x.startswith("a"),a)))

#more than 5
word=["banana","mango","kiwi","apple"]
print(list(filter(lambda x:len(x)>5,word)))

#mark more than 50
marks=[25,56,43,78,67]
print(list(filter(lambda x:x>50,marks)))

#combined practical challenge
def square(n):
    result=lambda x:x*x
    print(result(n))
square(5)

#filter even and  square
a=[1,2,3,4,5]
even=filter(lambda x:x%2==0,a)
print(list(map(lambda x:x*x,even)))

#filter prime number
a=[2,3,4,5,6,7,8,9,1]
def prime(n):
    if n<2:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
        return True
print(list(filter(prime,a)))

#total average mark
def mark(a,b,c,d,e):
    total=a+b+c+d+e
    average=total/5
    print("Total:",total)
    print("Average:",average)
mark(89,67,57,90,45)

#reverse using recursion
def reverse(s):
    if s=="":
        return s
    return reverse(s[1:])+s[0]
print(reverse("Python"))

#Convert marks into grades
marks = [95, 80, 65, 40]
def grade(m):
    if m>=90:
        return "A"
    elif m>75:
        return "B"
    elif m>=50:
        return "C"
    else:
        return "Fail"
print(list(map(grade, marks)))

#salary above 25000
salary=[15000,30000,25000,40000,20000]
print(list(filter(lambda x:x>25000,salary)))

#Sort students according to marks
students=[("Arun",80),("Bala",60),("Ravi",90)]
print(sorted(students,key=lambda x:x[1]))














