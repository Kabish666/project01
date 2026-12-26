# Create a Student class

#class Student:
#   def display(self):
#      print("My name is Rahul")

#s=Student()
#s.display()

# Store student details

# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
# s=Student("Rahul",20)
# s.display()

# Add two numbers using a class

# class Addition:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def add(self):
#         print("Sum:",self.a+self.b)
# obj=Addition(10,20)
# obj.add()

# Calculate rectangle area 

# class Rectangle:
#     def __init__(self,length,breadth):
#         self.length=length
#         self.breadth=breadth
#     def area(self):
#         print("Area:",self.length*self.breadth)
# length=int(input("Enter length:"))
# breadth=int(input("Enter breadth:"))
# r=Rectangle(length,breadth)
# r.area()

# Create a calculator

# class Calculator:
#     def add(self,a,b):
#         print("Addition:",a+b)
#     def sub(self,a,b):
#         print("Subtraction:",a-b)
#     def mul(self,a,b):
#         print("Multiplication:",a*b)
#     def div(self,a,b):
#         if b!=0:
#             print("Division:",a/b)
#         else:
#             print("Cannot divide by zero")
# c=Calculator()
# a=int(input("Enter first number:"))
# b=int(input("Enter second number:"))
# c.add(a,b)
# c.sub(a,b)
# c.mul(a,b)
# c.div(a,b)

# # Employee salary

# class Employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def display(self):
#         print("Employee name:",self.name)
#         print("Salary:",self.salary)
# name=input("Enter employee name:")
# salary=int(input("Enter salary:"))
# e=Employee(name,salary)
# e.display()

# # Student marks and average

# class Student:
#     def __init__(self,m1,m2,m3):
#         self.m1=m1
#         self.m2=m2
#         self.m3=m3
#     def average(self):
#         avg=(self.m1+self.m2+self.m3)/3
#         print("Average:",avg)
# a=int(input("Enter mark 1:"))
# b=int(input("Enter mark 2:"))
# c=int(input("Enter mark 3:"))
# s=Student(a,b,c)
# s.average()

# # Create a bank account

# class Bank:
#     def __init__(self,balance):
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance=self.balance+amount
#         print("Balance:",self.balance)
#     def withdraw(self,amount):
#         if amount>0 and amount<=self.balance:
#             self.balance=self.balance-amount
#             print("Balance:",self.balance)
#         else:
#             print("Invalid withdrawal")
# b=Bank(5000)
# b.deposit(1000)
# b.withdraw(2000)

# # Use inheritance

# class Animal:
#     def eat(self):
#         print("Animal is eating")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
# d=Dog()
# d.eat()
# d.bark()

# # Student management system

class Student:
    def __init__(self,name,roll,m1,m2,m3):
        self.name=name
        self.roll=roll
        self.m1=m1
        self.m2=m2
        self.m3=m3
    def display(self):
        print("Name:",self.name)
        print("Roll number:",self.roll)
        print("Mark 1:",self.m1)
        print("Mark 2:",self.m2)
        print("Mark 3:",self.m3)
    def average(self):
        avg=(self.m1+self.m2+self.m3)/3
        print("Average:",avg)
name=input("Enter student name:")
roll=int(input("Enter roll number:"))
m1=int(input("Enter mark 1:"))
m2=int(input("Enter mark 2:"))
m3=int(input("Enter mark 3:"))
s=Student(name,roll,m1,m2,m3)
s.display()
s.average()