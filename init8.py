def add(a,b):
    print("addition:",a+b)
def div(a,b):
    print("division is",a/b)
def sub(a,b):
    print("subtraction is",a-b)
def mul(a,b):
    print("multiplication is",a*b)
def gcd(a,b):
    if (n2 == 0):
        return n1
    return (gcd(n2, n1 % n2))
def lcm(a,b):
    if x > y:
        greater = x
    else:
        greater = y
    while (True):
        if ((greater % x == 0) and (greater % y == 0)):
            lcm = greater
            break
        greater += 1
        return lcm

print("1. Addition 2. Subtraction 3. Multiplication 4. Division. 5. LCM 6. GCD 0.exit")
a=int(input("enter 1st number:"))
b=int(input("enter 2nd number:"))
choice=int(input("enter the choice"))
while(choice!=0):
    if(choice==1):
        add(a,b)
        break
    elif(choice==2):
        sub(a,b)
        break
    elif(choice==3):
        mul(a,b)
        break
    elif(choice==4):
        div(a,b)
        break
    elif(choice==5):
        lcm(a,b)
        break
    elif(choice==6):
        gcd(a,b)
        break
    else:
        break