# Electricity Bill Calculator

class Electricity:
    def __init__(self,name,units):
        self.name=name
        self.units=units
    def bill(self):
        amount=self.units*5
        return amount
def display(e):
    print("Customer Name:",e.name)
    print("Units:",e.units)
    print("Bill Amount:",e.bill())
name=input("Enter name:")
units=int(input("Enter units:"))
e1=Electricity(name,units)
display(e1)