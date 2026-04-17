def transpose(a,m):
    for i in range(m):
        for j in range(m):
            temp=a[i][j]
            a[i][j]=a[j][i]
            a[j][i]=temp

m=int(input("enter the number of rows n colums"))
a=[m*[0] for i in range(m)]
for i in range(m):
    for j in range(m):
        a[i][j]=int(input("enter the number"))
transpose(a,m)
for i in range(m):
    for j in range(m):
        print(a[j][i],end="\t")
    print()