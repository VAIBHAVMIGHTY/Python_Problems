class Employee:
    def get(self,empid,empname,designation,salary):
        self.empid=empid
        self.empname=empname
        self.designation=designation
        self.salary=salary
    def display(self):
         print("empid=",self.empid,"empname=",self.empname,"designation=",self.designation,"salary=",self.designation)

n=int(input("enter the number of employee:"))
temp=Employee()
c[]=Employee[n]
for i in range():
    c[i].Employee()
    c[i].accept()

for i in range(n-1):
    for j in range(n-1):
        if(c[j].salary<c[j+1].salary):
            temp=c[j]
            c[j]=c[j+1]
            c[j+1]=temp

for i in range(n):
    c[i].display()


