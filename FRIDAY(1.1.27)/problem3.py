# Employee Salary

class Employee:
    def salary(self):
        print("Employee salary")
class Manager(Employee):
    def salary(self):
        print("Manager salary: 50000")
class Developer(Employee):
    def salary(self):
        print("Developer salary: 35000")
a=Manager()
b=Developer()
a.salary()
b.salary()