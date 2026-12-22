# Create and print a dictionary

student={"name":"Arun","age":20,"department":"Computer Science"}
print("Student Details =",student)

# Access dictionary values

student={"name":"Arun","age":20,"mark":85}
print("Name =",student["name"])
print("Age =",student["age"])
print("Mark =",student["mark"])

# Add a new key and value

student={"name":"Arun","age":20}
student["city"]="Chennai"
print(student)

# Update student marks

student={"name":"Arun","mark":75}
student["mark"]=90
print("Updated Details =",student)

# Delete a particular key

student={"name":"Arun","age":20,"mark":85}
del student["age"]
print(student)

# Display all keys and values

student={"name":"Arun","age":20,"mark":85}
print("Keys:")
for i in student.keys():
    print(i)
print("Values:")
for i in student.values():
    print(i)

# Find the sum of dictionary values

a={"maths":80,"science":90,"english":75}
total=0
for i in a.values():
    total=total+i
print("Total Marks =",total)

# Student marks management system

a={}
n=5
for i in range(n):
    name=input("Enter student name:")
    mark=int(input("Enter student mark:"))
    a[name]=mark
big=max(a.values())
small=min(a.values())
total=sum(a.values())
avg=total/n
for i in a:
    if a[i]==big:
        print("Highest Scorer =",i)
    if a[i]==small:
        print("Lowest Scorer =",i)
print("Highest Mark =",big)
print("Lowest Mark =",small)
print("Class Average =",avg)