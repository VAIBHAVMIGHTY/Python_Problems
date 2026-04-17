import random

n=int(input("please enter the number between 0 to 30:"))
r=random.randint(0,30)
count=0

if(n!=r):
    while(n!=r):
        n=int(input("enter another choice:"))
        count=count+1
        if(n>r):
            print("enter the lower number than {}".format(n))
        elif(n<r):
            print("enter the larger number than {}".format(n))
        else:
            print("your entered number is correct!!!")
else:
    print("number entered is correct!!!")
print("number of tries you required:",count)
