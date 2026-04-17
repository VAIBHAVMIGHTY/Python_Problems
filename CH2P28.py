n =int(input("enter a number"))
for i in range(1,n+1):
    for j in range(1,n-i+2):
        print(" ",end=" ")
        k=1
    for j in range(1,i+1):
        print(chr(k+64),end=" ")
        k=k+1
    for j in range(2,i+1):
        i=i-1
        print(chr(i+64),end=" ")
    print(" ")
