def fibo(i):
    if(i==0):
        return 0
    if(i==1):
        return 1
    return(fibo(i-1)+fibo(i-2))

n=int(input("enter a number"))
for i in range(n+1):
    print(fibo(i))

    
