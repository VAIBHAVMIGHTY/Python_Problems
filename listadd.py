m=int(input("enter the number of rows:"))
n=int(input("enter the number of columns:"))
a=[n*[1] for i in range(m)]
b=[n*[1] for i in range(m)]
c=[n*[1] for i in range(m)]

print("enter elements of matrix A")
for i in range(m):
    for j in range(n):
        a[i][j]=int(input("enter the number:"))

print("enter elements of matrix B")
for i in range(m):
    for j in range(n):
        b[i][j] = int(input("enter the number:"))

for i in range(m):
    for j in range(n):
        c[i][j]=a[i][j]+b[i][j]

print("the addition of two matrixes is:")

for i in range(m):
    for j in range(n):
        print(c[i][j],end="\t")
    print()


