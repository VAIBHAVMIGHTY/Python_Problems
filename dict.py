import operator

"""d={"pizza":100,"burger":45,"wadapav":15}
print(d.get("pizza"))
print(d.items())
d1=sorted(d.items(),key=operator.itemgetter(1),reverse=True)
print(d1)
"""
"""d={}
x={}
n=int(input("enter the number of items:"))
for i in range(n):
    x=input("enter the name of item:")
    y=int(input("enter the price of item:"))
    x=d.update({x:y})
print(x)"""

x={"vaibhav":34}
y={"raj":56}
z={"ameya":22}
d=int(input("enter the roll number:"))
for i in [x,y,z]:
    if(d in i.values()):
        print(i.items())
    
