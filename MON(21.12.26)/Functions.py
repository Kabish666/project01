# # Print Hello World using a function

# def hello():
#     print("Hello World")
# hello()

# # Add two numbers using a function

# def add(a,b):
#     c=a+b
#     return c
# x=int(input("Enter first number:"))
# y=int(input("Enter second number:"))
# print("Sum =",add(x,y))

# # Find square of a number

# def square(n):
#     return n*n
# a=int(input("Enter a number:"))
# print("Square =",square(a))

# # Check even or odd using a function

# def check(n):
#     if n%2==0:
#         print("Even Number")
#     else:
#         print("Odd Number")
# a=int(input("Enter a number:"))
# check(a)

# # Find the largest among three numbers

# def largest(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>c:
#         return b
#     else:
#         return c
# x=int(input("Enter first number:"))
# y=int(input("Enter second number:"))
# z=int(input("Enter third number:"))
# print("Largest =",largest(x,y,z))

# # Find factorial using a function

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#     return fact
# a=int(input("Enter a number:"))
# print("Factorial =",factorial(a))

# # Check prime number using a function

# def prime(n):
#     count=0
#     for i in range(1,n+1):
#         if n%i==0:
#             count=count+1
#     if count==2:
#         print("Prime Number")
#     else:
#         print("Not Prime Number")
# a=int(input("Enter a number:"))
# prime(a)

# # Calculator using functions

# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# def div(a,b):
#     return a/b
# a=int(input("Enter first number:"))
# b=int(input("Enter second number:"))
# print("1.Addition")
# print("2.Subtraction")
# print("3.Multiplication")
# print("4.Division")
# ch=int(input("Enter your choice:"))
# if ch==1:
#     print("Result =",add(a,b))
# elif ch==2:
#     print("Result =",sub(a,b))
# elif ch==3:
#     print("Result =",mul(a,b))
# elif ch==4:
#     if b!=0:
#         print("Result =",div(a,b))
#     else:
#         print("Cannot divide by zero")
# else:
#     print("Invalid Choice")
