# Single inheritance

# class Animal:
#     def eat(self):
#         print("Animal is eating")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
# d=Dog()
# d.eat()
# d.bark()

# # Inherit student details

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# class Student(Person):
#     def display(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
# s=Student("Rahul",20)
# s.display()

# # Calculate employee salary

# class Employee:
#     def __init__(self,salary):
#         self.salary=salary
# class Manager(Employee):
#     def display(self):
#         bonus=self.salary*10/100
#         print("Salary:",self.salary)
#         print("Bonus:",bonus)
# m=Manager(30000)
# m.display()

# # Multilevel inheritance

# class Grandfather:
#     def house(self):
#         print("Grandfather owns a house")
# class Father(Grandfather):
#     def car(self):
#         print("Father owns a car")
# class Son(Father):
#     def bike(self):
#         print("Son owns a bike")
# s=Son()
# s.house()
# s.car()
# s.bike()

# # Hierarchical inheritance

# class Vehicle:
#     def start(self):
#         print("Vehicle started")
# class Car(Vehicle):
#     def car(self):
#         print("Car is running")
# class Bike(Vehicle):
#     def bike(self):
#         print("Bike is running")
# c=Car()
# b=Bike()
# c.start()
# c.car()
# b.start()
# b.bike()

# # Use super()

# class Person:
#     def __init__(self,name):
#         self.name=name
# class Student(Person):
#     def __init__(self,name,mark):
#         super().__init__(name)
#         self.mark=mark
#     def display(self):
#         print("Name:",self.name)
#         print("Mark:",self.mark)
# s=Student("Rahul",85)
# s.display()

# # Override a method

# class Animal:
#     def sound(self):
#         print("Animal makes sound")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# class Cat(Animal):
#     def sound(self):
#         print("Cat meows")
# d=Dog()
# c=Cat()
# d.sound()
# c.sound()

# # Calculate area using inheritance

class Shape:
    def display(self):
        print("Calculating area")
class Rectangle(Shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        print("Rectangle area:",self.l*self.b)
class Square(Shape):
    def __init__(self,s):
        self.s=s
    def area(self):
        print("Square area:",self.s*self.s)
r=Rectangle(10,5)
s=Square(4)
r.display()
r.area()
s.display()
s.area()