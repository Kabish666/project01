# Hotel Room Booking

class Hotel:
    def price(self):
        pass
class SingleRoom(Hotel):
    def price(self):
        return 1000
class DoubleRoom(Hotel):
    def price(self):
        return 2000
def display(room):
    print("Room Price:",room.price())
s1=SingleRoom()
d1=DoubleRoom()
print("Single Room")
display(s1)
print("Double Room")
display(d1)