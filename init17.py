a=[]
n=int(input("enter a number greater than 2:"))
for i in range(2,n-1):
    for j in range(2,i):
        if(i%j==0):
            break
    else:
        a.append(i)
print(a)

for i in range(len(a)):
    k=a[i]
    for j in range(1,len(a)):
        if(k+a[j]==n):
            print("{0}+{1}={2} and it is a goldbach's number".format(k,a[j],n))
            break



