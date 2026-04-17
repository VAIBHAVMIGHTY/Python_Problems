"""class Employee:
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary
        print(f"name is {self.name} and age is {self.age} and salary is {self.salary}")


n=input("enter the name:")
m=int(input("enter the age:"))
k=float(input("enter the salary:"))
vaibhav=Employee(n,m,k)
"""

class gcd:
    def accept(self):
        n1 = int(input("enter the 1st number:"))
        n2 = int(input("enter the 2nd number:"))
        self.n1=n1
        self.n2=n2
    def calculate(self,n1,n2):
        if(n2==0):
            return n1
        return(self.calculate(n2,n1%n2))
    def display(self):
        self.gcd=self.calculate(self.n1,self.n2)
        if(self.gcd==1):
            print("Gcd does not exist")
        else:
            print("gcd is:",self.gcd)

vaibhav=gcd()
vaibhav.accept()

vaibhav.display()
print(vars(vaibhav))
print(dir(vaibhav))