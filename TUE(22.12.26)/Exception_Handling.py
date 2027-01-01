# Handle division by zero

# a=int(input("Enter first number:"))
# b=int(input("Enter second number:"))
# try:
#     c=a/b
#     print("Result:",c)
# except ZeroDivisionError:
#     print("Cannot divide by zero")

# # Handle invalid input

# try:
#     n=int(input("Enter a number:"))
#     print("Number:",n)
# except ValueError:
#     print("Please enter a valid number")

# # Use finally block

# try:
#     a=int(input("Enter first number:"))
#     b=int(input("Enter second number:"))
#     print("Result:",a/b)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# finally:
#     print("Program completed")

# # Handle multiple exceptions

# try:
#     a=int(input("Enter first number:"))
#     b=int(input("Enter second number:"))
#     print("Result:",a/b)
# except ValueError:
#     print("Invalid input")
# except ZeroDivisionError:
#     print("Cannot divide by zero")

# # Use try, except and else

# try:
#     a=int(input("Enter first number:"))
#     b=int(input("Enter second number:"))
#     c=a/b
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except ValueError:
#     print("Enter numbers only")
# else:
#     print("Result:",c)

# # Handle list index error

# numbers=[10,20,30,40,50]
# try:
#     index=int(input("Enter index:"))
#     print("Value:",numbers[index])
# except IndexError:
#     print("Index is out of range")
# except ValueError:
#     print("Enter a valid number")