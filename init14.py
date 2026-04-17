class member:
    def __init__(self,name,age,phoneno,addr,sal):
        self.name=name
        self.age=age
        self.phoneno=phoneno
        self.addr=addr
        self.sal=sal
class employee(member):
    def display(self):
        print("enter the specialization and department:")
        self.specialization=input("enter specialization")
        self.department=input("enter department")
        print(self.name,self.age,self.phoneno,self.addr,self.sal,self.specialization,self.department)
class manager(member):
    def display(self):
        print("enter the specialization and department:")
        self.specialization=input("enter specialization")
        self.department=input("enter department")
        print(self.name,self.age,self.phoneno,self.addr,self.sal,self.specialization,self.department)


vaibhav=employee("vaibhav",23,456789,"vile parle",23000)
vaibhav.display()
ram=employee("ram",45,239845,"bandra",65000)
ram.display()