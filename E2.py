try:
    n1=int(input("enter the 1st number:"))
    n2=int(input("enter the 2nd number"))
    ans=n1/n2
    print(ans)
except ZeroDivisionError:
    print("number cannot be divided by zero")
except ValueError:
    print("enter integers")
finally:
    print("this was the program to find exception")

