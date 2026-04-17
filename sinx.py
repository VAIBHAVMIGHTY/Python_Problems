a=float(input("enter value to be calculated in degrees"))
n=int(input("enter the value of n"))
x=(a*3.142)/180
sign=-1
term=x
fact=1
sin=0
for i in range(3,2*n+1,2):
    fact=fact*(i)*(i-1)
    term=term*x*x
    sin+=(sign)*(term/fact)
    sign=sign*-1
print(x+sin)
    
    
  
