str=input("enter a string:")
r=len(str)//2
s=len(str)
if(len(str)%2==0):
    x=r
else:
    x=r+1
str1=str[0:x:1]
str2=str[s:r-1:-1]
print(str1)
print(str2)
if(str1==str2):
    print("palindrome")
else:
    print("not a palindrome")