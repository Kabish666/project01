# Employee Salary Calculator

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def calculate(self):
        hra=self.salary*20/100
        da=self.salary*10/100
        total=self.salary+hra+da
        print("Employee:",self.name)
        print("Basic Salary:",self.salary)
        print("HRA:",hra)
        print("DA:",da)
        print("Total Salary:",total)
name=input("Enter name: ")
salary=int(input("Enter salary: "))
e=Employee(name,salary)
e.calculate()