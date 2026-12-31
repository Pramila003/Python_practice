# name = input("Enter your name: ")
# age= int(input("Enter your age:"))
# city=input("Enter your city:")
# goal= input("Enter your goal:")
# print("My name is "+name+" and my age is "+str(age) +" and i live in "+city+" and my goal is "+goal)
# print("f")
# print(f"my name {name} and my age is {age} and i live in {city} and my goal is {goal}")

# a=10
# b=2
# c=a+b
# print(c)

# d=int(input("enter num1:"))
# e=int(input("enter num2:"))
# f=d+e
# g=d-e
# h=d*e
# i=d/e
# j=d%e

# print("sum:",f)
# print("sub:",g)
# print("mul:",h)
# print("div:",i)
# print("mod:",j)

# a=int(input("enter num1:"))
# print("sq:",a*a)

# l=int(input("enter num1:"))
# w=int(input("enter num2:"))
# print("area:",l*w)

# celsius=int(input("enter celsius:"))
# Ferenheit=(celsius*1.8)+32
# print("Ferenheit:",Ferenheit)
# print("celsius:",(Ferenheit-32)/1.8)

# sub1=int(input("enter sub1 marks:"))
# sub2=int(input("enter sub2 marks:"))
# sub3=int(input("enter sub3 marks:"))
# sub4=int(input("enter sub4 marks:"))
# sub5=int(input("enter sub5 marks:"))
# sum=sub1+sub2+sub3+sub4+sub5
# print("sum:",sum)
# avg=sum/5
# print("average:",avg)

# age=int(input("enter age:"))
# print("days:",age*365)

# a=int(input("enter num1:"))
# b=int(input("enter num2:"))
# temp=a
# a=b
# b=temp
# print("a:",a)
# print("b:",b)
# print("tuple unpacking")
# a,b=b,a
# print("a:",a)
# print("b:",b)

# num1=int(input("Enter number1: "))
# if num1>0:
#     print("positive")
# elif (num1==0):
#     print("zero")
# else:
#     print("negative")

# num1=int(input("enter number: "))
# if num1%2==0:
#     print("even")
# else:
#     print("odd")

# a=int(input("Enter num:"))
# b=int(input("enter num:"))
# c=int(input("enter num:"))

# if a>b and a>c:
#     print(a," is greater")
# elif b>a and b>c:
#     print(b,"is greater")
# else:
#     print(c,"is greater")

# age=int(input("enter age:"))
# if age>18:
#     print("You are eligible to vote.")
# else:
#     print("Not eligible to vote.")

# marks=int(input("enter marks"))
# if marks>90:
#     print("A grade")
# elif marks>80:
#     print("B grade")
# elif marks>70:
#     print("C grade")
# else:
#     print("D grade")

# year=int(input("enter year:"))
# if year%4==0 and year%400==0 and year%100==0:
#     print("Leap year")
# else:
#     print("not a leap year") 

# predusername="pramila"
# predpassword="yamgar"
# username=input("enter username:")
# password=input("enter password:")
# if username ==predusername and password==predpassword:
#     print("Login successful")
# elif username!=predusername:
#     print("Invalid username")
# else:
#     print("Invalid password")

# unit=int(input("enter unit: "))
# if unit<=100:
#     bill=unit*5
# elif unit<=200:
#     bill=(100*5)+((unit-100)*7)
# else:
#     bill=(100*5)+(100*7)+((unit-200)*10)
    
# print(bill)

# a=int(input("enter number"))
# b=int(input("enter number"))
# c=int(input("enter number"))

# if (a+b>c) and(a+c>b) and(b+c>a):
#     if a==b==c:
#         print("equilateral")
#     elif (a==b) or (b==c)or (a==c):
#         print("isosceles")    

# for i in range(1,101):
#     if i%2==0:
#         print(i)

# for  i in range(1,101):
#     if i%2 !=0:
#         print(i)

# num=int(input("Enter num: "))
# for i in range(1,11):
#     print(num*i)

# num=int(input("enter number"))
# sumn=num*(num+1)//2
# print(sumn)

# sumn=0
# for i in range(1,num+1):
#     sumn=sumn+i
# print(sumn)

# num=int(input("enter number"))
# mul=1
# for i in range(1,num+1):
#     mul=mul*i
# print(mul)

# num=int(input("enter number "))
# count=0
# if num==0:
#     print(1)
# else:
#     while num>0:
#         num=num//10
#         count += 1 
        
#     print(count)


# num=int(input("enter num:"))
# rev=0
# if num==0:
#     print(0)
# else:
#     while num>0:
#         rem=num%10
#         rev=rev*10+rem
#         num=num//10
#     print(rev)

# num=int(input("enter number: "))
# sum=0
# if num==0:
#     print(0)
# else:
#     while num>0:
#         rem=num%10
#         sum=sum+rem
#         num=num//10
#     print(sum)
        
    
# num=int(input("enter number"))
# a=0
# b=1
# print(a)
# print(b)
# for i in range(num-2):
#     c=a+b
#     print(c)
#     a=b
#     b=c

n=10
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b 
    