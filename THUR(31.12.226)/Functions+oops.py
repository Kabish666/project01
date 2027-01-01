# Student Marksheet System
class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
        self.marks=[]
    def get_marks(self):
        for i in range(5):
            a=int(input("Enter mark: "))
            self.marks.append(a)
    def display(self):
        total=sum(self.marks)
        avg=total/5
        if avg>=90:
            grade="A"
        elif avg>=80:
            grade="B"
        elif avg>=70:
            grade="C"
        elif avg>=50:
            grade="D"
        else:
            grade="Fail"
        print("Name:",self.name)
        print("Roll:",self.roll)
        print("Total:",total)
        print("Average:",avg)
        print("Grade:",grade)
name=input("Enter name: ")
roll=int(input("Enter roll: "))
s=Student(name,roll)
s.get_marks()
s.display()