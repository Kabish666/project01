# Check positive or negative

n=int(input("Enter a number:"))
if n>0:
    print("Positive Number")
elif n<0:
    print("Negative Number")
else:
    print("Zero")

# Check even or odd

n=int(input("Enter a number:"))
if n%2==0:
    print("Even Number")
else:
    print("Odd Number")

# Voting eligibility

age=int(input("Enter your age:"))
if age>=18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")

# Largest among three numbers

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
if a>b and a>c:
    print("A is Largest")
elif b>c:
    print("B is Largest")
else:
    print("C is Largest")

# Check leap year

year=int(input("Enter a year:"))
if year%400==0:
    print("Leap Year")
elif year%100==0:
    print("Not a Leap Year")
elif year%4==0:
    print("Leap Year")
else:
    print("Not a Leap Year")

# Student grade calculation

mark=int(input("Enter your mark:"))
if mark>=90:
    print("Grade A")
elif mark>=80:
    print("Grade B")
elif mark>=70:
    print("Grade C")
elif mark>=60:
    print("Grade D")
elif mark>=50:
    print("Grade E")
else:
    print("Fail")

# Simple calculator

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
op=input("Enter operator:")
if op=="+":
    print("Result =",a+b)
elif op=="-":
    print("Result =",a-b)
elif op=="*":
    print("Result =",a*b)
elif op=="/":
    if b!=0:
        print("Result =",a/b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Operator")

# Student result management system

m1=int(input("Enter Tamil mark:"))
m2=int(input("Enter English mark:"))
m3=int(input("Enter Maths mark:"))
m4=int(input("Enter Science mark:"))
m5=int(input("Enter Social mark:"))
total=m1+m2+m3+m4+m5
per=total/5
print("Total =",total)
print("Percentage =",per)
if m1<35 or m2<35 or m3<35 or m4<35 or m5<35:
    print("Result = Fail")
else:
    print("Result = Pass")
    if per>=90:
        print("Grade A")
    elif per>=80:
        print("Grade B")
    elif per>=70:
        print("Grade C")
    elif per>=60:
        print("Grade D")
    else:
        print("Grade E")