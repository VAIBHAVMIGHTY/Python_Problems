n=int(input("enter number of lines"))
k=1
for i in range(1,n+1):
    for j in  range(k,k+i):
       print(j,end="")
    k=j+1
    print("")
