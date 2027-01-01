# Movie Ticket Booking

class Movie:
    def __init__(self,name,price,tickets):
        self.name=name
        self.price=price
        self.__tickets=tickets
    def total(self):
        return self.price*self.__tickets
def display(m):
    print("Movie Name:",m.name)
    print("Ticket Price:",m.price)
    print("Total Amount:",m.total())
name=input("Enter movie name:")
price=int(input("Enter ticket price:"))
tickets=int(input("Enter number of tickets:"))
m1=Movie(name,price,tickets)
display(m1)