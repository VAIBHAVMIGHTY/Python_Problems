import random
s=set()
s1=set()
n=int(input("enter the number of elements"))
for i in range(n):
    x=random.randint(10,100)
    s.add(x)

n1=int(input("enter the number of element in set 2"))
for i in range(n1):
    x=random.randint(10,50)
    s1.add(x)

print("union is",(s|s1))
print("intersection is"(s&s1))
print("difference is",(s-s1))
print("symmetric difference",(s^s1))
