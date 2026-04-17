a=[]
n=int(input("enter the number of elements:"))
for i in range(n):
    print("enter the numbers:")
    a.append(int(input()))

for i in range(n-1):
    for j in range(n-1-i):
        if(a[j]>a[j+1]):
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp
print("the sorted order is",end="\n")
for i in range(n):
    print(a[i])

print("in list method:")
print(a)
