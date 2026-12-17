
# 1. VARIABLES AND DATA TYPES

# Problem 1: Display student details
name = input("Enter name: ")
age = int(input("Enter age: "))
print("Name:", name)
print("Age:", age)

#Problem 2
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", a+b)

# Problem 3:
length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))
print("Area:", length*breadth)

# Problem 4
c = float(input("Enter Celsius: "))
f = (c*9/5)+32
print("Fahrenheit:", f)

# 2 OPERATORS

# Problem 1
a = 20
b = 10
print(a+b)
print(a-b)
print(a*b)
print(a/b)

# Problem 2
n = int(input("Enter number: "))
print("Even" if n%2==0 else "Odd")

# Problem 3
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Largest:", max(a,b))

# Problem 4
p = 10000
r = 5
t = 2
si = (p*r*t)/100
print("Simple Interest:", si)

# 3 STRINGS

# Problem 1
s = input("Enter string: ")
print(s[::-1])

# Problem 2
s = input("Enter string: ")
count = 0
for ch in s:
    if ch.lower() in "aeiou":
        count += 1
print("Vowels:", count)

# Problem 3
s = input("Enter string: ")
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# Problem 4
s = input("Enter string: ")
print("Length:", len(s))

# 4. LISTS

# Problem 1
numbers = [10,50,30,80,20]
print("Largest:", max(numbers))

# Problem 2
numbers = [10,50,30,80,20]
print("Smallest:", min(numbers))

# Problem 3
numbers = [5,2,8,1,9]
numbers.sort()
print(numbers)

# Problem 4
numbers = [1,2,2,3,4,4,5]
result = list(set(numbers))
print(result)

# 5. TUPLES AND SETS

# Problem 1
t = (10,20,30,40)
print(t)

# Problem 2
t = (10,20,30,40,50)
print(len(t))

# Problem 3
numbers = [1,2,2,3,3,4,5]
s = set(numbers)
print(s)

# Problem 4
a = {1,2,3,4}
b = {3,4,5,6}
print(a.intersection(b))

# 6. DICTIONARIES

# Problem 1
student = {"name":"Kabish","age":21,"department":"CSE"}
print(student)

# Problem 2
student = {"name":"Kabish","age":21}
print(student["name"])
print(student["age"])

# Problem 3
student = {"name":"Kabish","age":21}
student["mark"] = 90
print(student)

# Problem 4
student = {"name":"Kabish","age":21,"mark":90}
for key,value in student.items():
    print(key,value)

# 7. CONDITIONAL STATEMENTS

# Problem 1
n = int(input("Enter number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

# Problem 2
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")

# Problem 3
a = 10
b = 20
c = 30
if a > b and a > c:
    print(a)
elif b > c:
    print(b)
else:
    print(c)

# Problem 4
mark = int(input("Enter mark: "))
if mark >= 90:
    print("A Grade")
elif mark >= 75:
    print("B Grade")
elif mark >= 50:
    print("C Grade")
else:
    print("Fail")

# 8. LOOPS

# Problem 1
for i in range(1,11):
    print(i)

# Problem 2
n = int(input("Enter number: "))
for i in range(1,11):
    print(n,"x",i,"=",n*i)

# Problem 3
total = 0
for i in range(1,11):
    total += i
print("Sum:",total)

# Problem 4
n = int(input("Enter number: "))
fact = 1
for i in range(1,n+1):
    fact *= i
print("Factorial:",fact)

# 9. FUNCTIONS

# Problem 1
def add(a,b):
    return a+b
print(add(10,20))

# Problem 2
def check(n):
    if n%2 == 0:
        return "Even"
    return "Odd"
print(check(10))

# Problem 3
def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact
print(factorial(5))

# Problem 4
def square(n):
    return n*n
print(square(5))

# 10. COMPREHENSIONS

# Problem 1
numbers = [1,2,3,4,5]
squares = [x*x for x in numbers]
print(squares)

# Problem 2
numbers = [1,2,3,4,5,6,7,8]
even = [x for x in numbers if x%2==0]
print(even)

# Problem 3
numbers = [1,2,3,4,5,6,7,8]
odd = [x for x in numbers if x%2!=0]
print(odd)

# Problem 4
names = ["kabish","kishore","janarthan"]
result = [name.upper() for name in names]
print(result)

# 11. FILE HANDLING

# Problem 1
file = open("test.txt","w")
file.write("Hello Python")
file.close()

# Problem 2
file = open("test.txt","r")
print(file.read())
file.close()

# Problem 3
file = open("test.txt","a")
file.write("\nWelcome")
file.close()

# Problem 4
file = open("test.txt","r")
data = file.read()
words = data.split()
print("Word count:",len(words))
file.close()

# 12. EXCEPTION HANDLING

# Problem 1
try:
    a = 10
    b = 0
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")

# Problem 2
try:
    n = int(input("Enter number: "))
    print(n)
except ValueError:
    print("Invalid input")

# Problem 3
try:
    numbers = [10,20,30]
    print(numbers[5])
except IndexError:
    print("Index not found")

# Problem 4
try:
    print("Program running")
except Exception:
    print("Error")
finally:
    print("Program completed")

# 24. ITERATORS

# Problem 1
numbers = [10,20,30]
it = iter(numbers)
print(next(it))
print(next(it))
print(next(it))

# Problem 2
text = "Python"
it = iter(text)
for ch in it:
    print(ch)

# Problem 3
t = (1,2,3,4,5)
it = iter(t)
for x in it:
    print(x)

# Problem 4
class MyNumbers:
    def __iter__(self):
        self.n = 1
        return self
    def __next__(self):
        if self.n <= 5:
            x = self.n
            self.n += 1
            return x
        raise StopIteration
obj = MyNumbers()
for x in obj:
    print(x)

# 25. GENERATORS

# Problem 1
def numbers():
    yield 1
    yield 2
    yield 3
for x in numbers():
    print(x)

# Problem 2
def squares():
    for i in range(1,6):
        yield i*i
for x in squares():
    print(x)

# Problem 3
def even():
    for i in range(2,11,2):
        yield i
for x in even():
    print(x)

# Problem 4
def fibonacci(n):
    a,b = 0,1
    for i in range(n):
        yield a
        a,b = b,a+b
for x in fibonacci(7):
    print(x)

# 26. CLOSURES

# Problem 1
def outer():
    message = "Hello Python"
    def inner():
        print(message)
    return inner
result = outer()
result()

# Problem 2
def outer(a):
    def inner(b):
        return a+b
    return inner
add5 = outer(5)
print(add5(10))

# Problem 3
def outer(a):
    def inner(b):
        return a*b
    return inner
multiply = outer(5)
print(multiply(4))

# Problem 4
def counter():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner
c = counter()
print(c())
print(c())
print(c())
