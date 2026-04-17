def ncr(n):
    f=1
    for i in range(1,n+1):
        f=f*i;
    return f
        
    

n=int(input("enter a number"))
r=int(input("enter a number"))
print("the ncr of given number is",(ncr(n))/(ncr(r)*ncr(n-r)))
print("the pcr of given number is",(ncr(n))/ncr(n-r))

