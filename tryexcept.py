num1=int(input("enter 1st number:"))
num2=int(input("enter 2nd number"))
try:
    div=num1/num2
    print("sum is:",div)
except ZeroDivisionError as e:
    print("the number entered in the denominator is 0")