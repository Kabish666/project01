# Inheritance–Vehicle

class Vehicle:
    def __init__(self,brand):
        self.brand=brand
    def display(self):
        print("Brand:",self.brand)
class Car(Vehicle):
    def __init__(self,brand,model):
        super().__init__(brand)
        self.model=model
    def show(self):
        self.display()
        print("Model:",self.model)
brand=input("Enter brand: ")
model=input("Enter model: ")
c=Car(brand,model)
c.show()