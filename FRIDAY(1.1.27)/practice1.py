# Product Billing System

class Product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
    def bill(self):
        total=self.price*self.quantity
        if total>1000:
            discount=total*10/100
        else:
            discount=0
        final=total-discount
        print("Product:",self.name)
        print("Total:",total)
        print("Discount:",discount)
        print("Final Amount:",final)
name=input("Enter product: ")
price=int(input("Enter price: "))
quantity=int(input("Enter quantity: "))
p=Product(name,price,quantity)
p.bill()