s0=float(input("enter the value of So respectively"))
v0=float(input("enter the value of vo respectively"))
a=float(input("enter the value of a respectively"))
s=0
print("the displacement at 1 is",s0+v0+1/2*a)
for i in range(5,100,5):
    s=s0+v0+1/2*a*(i*i)
    print("the displacement at",i,"is",s)
    s=0
