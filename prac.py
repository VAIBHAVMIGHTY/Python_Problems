# list=[]
# a=[]
# b=[]
# n=int(input("enter the total numbers:"))
# for i in range(n):
#     x=int(input("enter the numbers"))
#     list.append(x)
# for i in range(n):
#     if(list[i]!=0):
#         a.append(list[i])
#     else:
#         b.append(list[i])
# x=a+b
# print(x)

str=""
str=input("enter a string")
a=[]
b=[]
a=list(str)
for i in range(len(a)):
    while(a[i]!=0):
        b.append(a[i])
print(b)

