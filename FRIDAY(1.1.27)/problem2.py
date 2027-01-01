# Calculator

class Calculator:
    def calculate(self,a,b):
        print("Addition:",a+b)
class AdvancedCalculator(Calculator):
    def calculate(self,a,b):
        print("Subtraction:",a-b)
a=Calculator()
b=AdvancedCalculator()
a.calculate(10,5)
b.calculate(10,5)