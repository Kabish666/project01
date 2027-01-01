# Food Delivery System

class Food:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
    def total(self):
        return self.price*self.quantity
class Delivery(Food):
    def __init__(self,name,price,quantity,charge):
        super().__init__(name,price,quantity)
        self.charge=charge
    def bill(self):
        return self.total()+self.charge
name=input("Enter food name:")
price=int(input("Enter price:"))
quantity=int(input("Enter quantity:"))
charge=int(input("Enter delivery charge:"))
f1=Delivery(name,price,quantity,charge)
print("Food Name:",f1.name)
print("Food Total:",f1.total())
print("Delivery Charge:",f1.charge)
print("Final Amount:",f1.bill())