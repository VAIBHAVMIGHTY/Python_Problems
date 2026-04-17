n1=int(input("enter a number"))
n2=int(input("enter a number"))
gcd=0
if(n1>n2):
    gcd=n2
else:
    gcd=n1

while(gcd!=0):
    if(n1%gcd==0 and n2%gcd==0):
        print("gcd is",gcd)
        break
    gcd=gcd-1
    
