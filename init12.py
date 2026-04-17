list1=[]
n=int(input("enter the number of elements in the list:"))
for i in range(n):
    x=input("enter the character:")
    list1.append(x)
print(list1)

ch = input("enter a single character which is to be replaced:")
for i in range(len(list1)):
     list1[i] = list1[i].replace(ch,"")
print(list1)



