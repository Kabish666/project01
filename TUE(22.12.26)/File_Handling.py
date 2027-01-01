# Create a file and write text

# file=open("student.txt","w")
# file.write("My name is Rahul")
# file.close()
# print("File created successfully")

# # Read a file

# file=open("student.txt","r")
# data=file.read()
# print(data)
# file.close()

# # Write user details into a file

# name=input("Enter your name:")
# age=input("Enter your age:")
# file=open("details.txt","w")
# file.write("Name: "+name+"\n")
# file.write("Age: "+age)
# file.close()
# print("Details saved")

# # Append content to a file

# file=open("student.txt","a")
# file.write("\nI am learning Python")
# file.close()
# print("Content added successfully")

# # Count the number of words

# file=open("student.txt","r")
# data=file.read()
# words=data.split()
# count=len(words)
# print("Total words:",count)
# file.close()

# # Count the number of lines

# file=open("student.txt","r")
# lines=file.readlines()
# count=len(lines)
# print("Total lines:",count)
# file.close()

# # Count the number of characters

# file=open("student.txt","r")
# data=file.read()
# count=len(data)
# print("Total characters:",count)
# file.close()

# # Student marks management using files

# file=open("marks.txt","w")
# for i in range(3):
#     name=input("Enter student name:")
#     mark=input("Enter student mark:")
#     file.write(name+","+mark+"\n")
# file.close()
# file=open("marks.txt","r")
# data=file.readlines()
# print("Student Details:")
# for line in data:
#     details=line.strip().split(",")
#     print("Name:",details[0])
#     print("Mark:",details[1])
# file.close()