m=int(input("enter the number of rows:"))
n=int(input("enter the number of columns:"))
a=[n*[0] for i in range(m)]
b=[m*[0] for i in range(n)]

print("enter elements of matrix A")
for i in range(m):
    for j in range(n):
        a[i][j]=int(input("enter the number:"))


for i in range(m):
    for j in range(n):
        b[j][i]=a[i][j]

print("the transpose matrix is:")

for i in range(n):
    for j in range(m):
        print(b[i][j],end="\t")
    print()
