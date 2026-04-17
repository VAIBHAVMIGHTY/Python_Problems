from array import *
a=array('i',[])
x=0
n=int(input("enter a number:"))
while(n!=0):
    x=n%2
    a.append(x)
    n=n//2
#print(a)
print("binary number is:")
for i in range(len(a)-1,-1,-1):
    print(a[i],end="")
