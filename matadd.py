m=int(input("enter the number of rows"))
n=int(input("enter the number of columns"))
a=[n*[0] for i in range(m)]
b=[n*[0] for i in range(m)]
c=[n*[0] for i in range(m)]


for i in range(m):
    for j in range(n):
        a[i][j]=int(input("enter a value"))

for i in range(m):
    for j in range(n):
        b[i][j]=int(input("enter a value"))

for i in range(m):
    for j in range(n):
        c[i][j]=a[i][j]+b[i][j]

for i in range(m):
    for j in range(n):
        print(c[i][j],end="\t")
    print()
