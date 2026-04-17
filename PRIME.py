n=int(input("enter a given number"))
while(n!=0):
    if(n%2==0):
        print("not a prime number")
        break
    n=n-1
if(n==0):
    print("a prime number")
