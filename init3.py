from array import *
a=array("i",[])
n=int(input("enter the number of elements in array:"))
for i in range(n):
    print("enter a number:")
    a.append(int(input()))

for j in range(1,n-1):
    if(a[j-1]<a[j] and a[j]>a[j+1]):
        print("False")
        break
    elif(a[j-1]>a[j] and a[j]<a[j+1]):
        print("False:")
        break
    else:
        print("True")
        break

