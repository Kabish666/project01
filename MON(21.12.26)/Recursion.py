# # print numbers from 1 to N

# def printnum(n):
#     if n==0:
#         return
#     printnum(n-1)
#     print(n)
# n=int(input("Enter a number:"))
# printnum(n)

# # find sum of numbers from 1 to N

# def total(n):
#     if n==0:
#         return 0
#     return n+total(n-1)
# n=int(input("Enter a number:"))
# print("Sum =",total(n))

# # find factorial using recursion

# def fact(n):
#     if n==0 or n==1:
#         return 1
#     return n*fact(n-1)
# n=int(input("Enter a number:"))
# print("Factorial =",fact(n))

# # find power of a number

# def power(a,b):
#     if b==0:
#         return 1
#     return a*power(a,b-1)
# a=int(input("Enter base:"))
# b=int(input("Enter power:"))
# print("Answer =",power(a,b))

# # reverse a string using recursion

# def reverse(s):
#     if len(s)==0:
#         return s
#     return reverse(s[1:])+s[0]
# s=input("Enter a string:")
# print("Reverse =",reverse(s))

# # find Fibonacci number using recursion

# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1)+fib(n-2)
# n=int(input("Enter position:"))
# print("Fibonacci =",fib(n))

# # find sum of digits

# def sumdigit(n):
#     if n==0:
#         return 0
#     return n%10+sumdigit(n//10)
# n=int(input("Enter a number:"))
# print("Sum of digits =",sumdigit(n))

# # count digits using recursion

# def count(n):
#     if n==0:
#         return 0
#     return 1+count(n//10)
# n=int(input("Enter a number:"))
# if n==0:
#     print("Digits = 1")
# else:
#     print("Digits =",count(n))

# # check palindrome using recursion

# def palindrome(s):
#     if len(s)<=1:
#         return True
#     if s[0]!=s[-1]:
#         return False
#     return palindrome(s[1:-1])
# s=input("Enter a string:")
# if palindrome(s):
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# # find GCD using recursion

# def gcd(a,b):
#     if b==0:
#         return a
#     return gcd(b,a%b)
# a=int(input("Enter first number:"))
# b=int(input("Enter second number:"))
# print("GCD =",gcd(a,b))