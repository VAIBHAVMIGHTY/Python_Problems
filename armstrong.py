
for i in range(10,10000):
    n=n0=i
    rem=0
    if(n>10 and n<1000):
       while(n!=0):
           d=n%10
           rem=rem+d*d*d
           n=n//10
       if(rem==n0):
            print(rem,"is a armstrong number")
    else:
         while(n!=0):
           d=n%10
           rem=rem+d*d*d*d
           n=n//10
         if(rem==n0):
             print(rem,"is a armstrong number")

