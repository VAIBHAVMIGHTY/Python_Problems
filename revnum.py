from tutmain1 import *
n=int(input("enter the number of element"))

a=array('i',[])
for j in range(n):
    x=int(input('enter a number a[{}]:'.format(j)))
    a.append(x)

for i in range(n-1,-1,-1):
    print(a[i])
    
    
