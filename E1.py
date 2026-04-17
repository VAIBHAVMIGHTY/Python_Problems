n1=int(input("enter the 1st number:"))
n2=int(input("enter the 2nd number:"))
try:
    ans=n1/n2
    print(ans)
except ZeroDivisionError:
    print("you have divided by zero")