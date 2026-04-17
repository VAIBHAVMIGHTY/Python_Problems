m=int(input("enter the number of rows of matrix A:"))
n=int(input("enter the number of columns of matrix A:"))
p=int(input("enter the number of rows of matrix B:"))
q=int(input("enter the number of columns of matrix B:"))
a=[n*[1] for i in range(m)]
b=[q*[1] for i in range(p)]
c=[q*[1] for i in range(m)]

if(m==q):
    print("enter elements of matrix A")
    for i in range(m):
        for j in range(n):
            a[i][j] = int(input("enter the numberat {0} {1}:".format(i,j)))

    print("enter elements of matrix B")
    for i in range(p):
        for j in range(q):
            b[i][j] = int(input("enter the number at {0} {1}:".format(i,j)))

    for i in range(m):
        for j in range(q):
            c[i][j] = 0
            for k in range(p):
                c[i][j] += a[i][k] * b[k][j]

    print("the multiplication of two matrixes is:")

    for i in range(m):
        for j in range(q):
            print(c[i][j], end="\t")
        print()
else:
    print("enter valid numbers:")


