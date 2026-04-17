str=input("enter a string")
str=[]
for i in (str):
     if(i>='a' and i<='z'):
          str[i]=chr((str[i])+32)
     else:
          str[i]=chr((str[i])-32)

print(str)