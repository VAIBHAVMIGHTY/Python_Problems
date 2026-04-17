def gcd(n1,n2):
    if(n2==0):
        return n1
    return(gcd(n2,n1%n2))

n1,n2=(int(i) for i in input("enter 2 numbers").split())
if (n1>n2):
  d=gcd(n1,n2)
  print(d)
else:
    d=gcd(n2,n1)
    print(d)
