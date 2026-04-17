from tutmain1 import *
n=int(input("enter the number of element"))
sum=0
a=array('i',[])
for j in range(n):
    x=int(input('enter a number a[{}]:'.format(j)))
    a.append(x)

for i in range(n):
    sum=sum+a[i]
sum=sum/n
for j in range(n):
    s=(a[i]-sum)**2

s=(s/n)**0.5
print('standard deviation is:',s)
