class polygon:
    def accept(self):
        width=float(input("enter the width"))
        height=float(input("enter the height"))
        self._width=width
        self._height=height

class rectangle(polygon):
    def area1(self):
        self._arear=self._width*self._height
        return self._arear

class triangle(polygon):
    def area2(self):
        self._areat=self._width*self._height*0.5

class output(rectangle,triangle):
    def display(self):
        print("area of rectangle is",self.area1(),"\n area of triangle is",self._areat)

p=output()
p.accept()
p.area1()
p.area2()
p.display()



