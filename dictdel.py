import operator
z={}
a={}
n=int(input("enter the number of fruits:"))
for i in range(n):
    x=input("enter the name of the fruits:")
    y=int(input("enter the price of the fruits:"))
    z.update({x:y})

print(z)
for i in range(n):
    print((z.popitem()))
print(z)


