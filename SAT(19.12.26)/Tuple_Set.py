# # Create and print a tuple

# a=(10,20,30,40,50)
# print("Tuple =",a)

# # Find the length of a tuple 

# a=(10,20,30,40,50)
# print("Length =",len(a))

# # Remove duplicate values using a set

# a={10,20,30,20,40,10}
# print("Set =",a)

# # Find maximum and minimum in a tuple

# a=(10,50,20,80,30)
# print("Maximum =",max(a))
# print("Minimum =",min(a))

# # Find intersection of two sets

# a={10,20,30,40}
# b={30,40,50,60}
# c=a.intersection(b)
# print("Intersection =",c)

# # Find difference between two sets

# a={10,20,30,40,50}
# b={30,40,60}
# c=a.difference(b)
# print("Difference =",c)

# # Student roll number management using sets

# a=set()
# b=set()
# n=int(input("Enter number of students in first set:"))
# for i in range(n):
#     x=int(input("Enter roll number:"))
#     a.add(x)
# n=int(input("Enter number of students in second set:"))
# for i in range(n):
#     x=int(input("Enter roll number:"))
#     b.add(x)
# print("Common Students =",a&b)
# print("Only First Set =",a-b)
# print("Only Second Set =",b-a)