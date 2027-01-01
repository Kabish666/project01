# Shape Area

class Shape:
    def area(self):
        print("Calculating area")
class Circle(Shape):
    def area(self):
        r=5
        print("Circle area:",3.14*r*r)
class Rectangle(Shape):
    def area(self):
        l=10
        b=5
        print("Rectangle area:",l*b)
a=Circle()
b=Rectangle()
a.area()
b.area()