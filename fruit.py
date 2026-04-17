class fruit:
    def __init__(self,name,colour,cost,size):
        self.name=name
        self.colour=colour
        self.cost=cost
        self.size=size
    def display(self):
        print(self.name ,self.colour ,self.cost ,self.size)


name=input("enter ")
colour=input("enter ")
cost=input("enter ")
size=input("enter ")
f=fruit(name,colour,cost,size)
f.display()
print(dir(f))
print(vars(f))
