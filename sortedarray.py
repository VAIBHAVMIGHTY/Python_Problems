from tutmain1 import *
n=int(input("enter the number of element"))

a=array('i',[])
for j in range(n):
    x=int(input('enter a number a[{}]:'.format(j)))
    a.append(x)

for i in range(n-1):
    for j in range(n-1):
        if(a[j]>a[j+1]):
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp

for i in range(n):
    print(a[i])
