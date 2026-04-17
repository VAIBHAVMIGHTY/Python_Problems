str=input("enter a string")
x=len(str)
y=len(str)//2
str1=str[0,y+1,1]
    
str2=str[x,y,-1]

if(str1==str2):
    print("pallindrome")
else:
    print("not a pallindrome")
