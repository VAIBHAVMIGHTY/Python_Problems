class Circle:
    def __init__(self):
        self.r=int(input("enter the radius of circle:"))

    def calculate(self):
        self.area=3.14*(self.r)*(self.r)
    def display(self):
        print("area of circle is",self.area)

c=Circle()
c.calculate()
c.display()