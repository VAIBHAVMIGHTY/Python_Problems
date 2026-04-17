str=input("enter the string")
count=0
while(str!=0):
    count+=1
for i in range(1,(count-1)/2):
    temp=x[i]
    x[i]=x[count-1-i]
    x[count-1-i]=temp
print(x)
    
     
