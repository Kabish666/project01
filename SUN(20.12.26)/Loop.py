# Print numbers from 1 to 10

for i in range(1,11):
    print(i)

# Print even numbers from 1 to 50

for i in range(1,51):
    if i%2==0:
        print(i)

# Find the sum of numbers from 1 to 100

total=0
for i in range(1,101):
    total=total+i
print("Total =",total)

# Multiplication table

n=int(input("Enter a number:"))
for i in range(1,11):
    print(n,"x",i,"=",n*i)

# Find factorial of a number

n=int(input("Enter a number:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print("Factorial =",fact)

# Reverse a number

n=int(input("Enter a number:"))
rev=0
while n>0:
    r=n%10
    rev=rev*10+r
    n=n//10
print("Reverse =",rev)

# Check palindrome number

n=int(input("Enter a number:"))
temp=n
rev=0
while n>0:
    r=n%10
    rev=rev*10+r
    n=n//10
if temp==rev:
    print("Palindrome")
else:
    print("Not Palindrome")

# Armstrong numbers from 1 to 1000

for n in range(1,1001):
    temp=n
    total=0
    digits=len(str(n))
    while temp>0:
        r=temp%10
        total=total+r**digits
        temp=temp//10
    if total==n:
        print(n)