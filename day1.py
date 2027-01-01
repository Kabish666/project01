
# 1. Variables and Data Types
name ="Kabish"
age =21
mark =80
is_pass =True
print(name)
print(age)
print(mark)
print(is_pass)

# 2. Operators
a = 10
b = 5
print("Addition:", a+b)
print("Subtraction:", a-b)
print("Multiplication:", a*b)
print("Division:", a/b)
print("Modulus:", a%b)

# 3. Strings
text = "Python Programming"
print(text.upper())
print(text.lower())
print(len(text))
print(text[::-1])

# 4. Lists
numbers = [10,20,30,40,50]
numbers.append(60)
print(numbers)
print(numbers[0])
print(numbers[-1])
print(len(numbers))

# 5. Tuples and Sets
fruits = ("Apple","Banana","Mango")
print(fruits)
numbers = {10,20,30,20,40}
print(numbers)
numbers.add(50)
print(numbers)

# 6. Dictionaries
student = {"name":"Kabish","age":21,"department":"CSE"}
print(student["name"])
print(student["age"])
student["mark"] =90
print(student)

# 7. Conditional Statements
mark=85
if mark>=90:
    print("Grade A")
elif mark>=75:
    print("Grade B")
elif mark>=50:
    print("Grade C")
else:
    print("Fail")

# 8. Loops
for i in range(1,6):
    print(i)
count = 1
while count<=5:
    print("Python")
    count +=1

# 9. Functions
def add(a,b):
    return a+b
result = add(10,20)
print("Sum:",result)

# 10. Comprehensions
numbers = [1,2,3,4,5]
squares = [x*x for x in numbers]
print(squares)

# 11. File Handling
file = open("demo.txt","w")
file.write("Welcome to Python")
file.close()
file = open("demo.txt","r")
print(file.read())
file.close()

# 12. Exception Handling
try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Program completed")

# 24. Iterators
numbers = [10,20,30,40]
it = iter(numbers)
print(next(it))
print(next(it))
print(next(it))
print(next(it))

# 25. Generators
def numbers():
    yield 10
    yield 20
    yield 30
for num in numbers():
    print(num)

# 26. Closures
def outer():
    message="Hello Python"
    def inner():
        print(message)
    return inner
result=outer()
result()

# 27. Decorators
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper
@my_decorator
def hello():
    print("Hello Python")
hello()



