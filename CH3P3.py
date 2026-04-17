def AVERAGE(a,b,c):
    c=a+b+c
    return (c/3)

a=int(input("enter a number"))
b=int(input("enter a number"))
c=int(input("enter a number"))

d=AVERAGE(a,b,c)
print("%.4f"%d)
