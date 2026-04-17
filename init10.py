list1=[[1,2],[4,7],[5,3],[9,9]]
list2=[[5,3],[2,2],[1,2],[6,9]]
list3=[2*[0] for i in range(2)]
list4=[2*[0] for i in range(4)]
k=0
for i in range(len(list1)):
    for j in range(len(list2)):
        if(list1[j]==list2[i]):
            list3[k]=list2[j]
            k=k+1

print("the common elements")
print(list3)
m=0
for j in range(len(list1)):
    if(list1[j]!=list3[0] and list1[j]!=list3[1]):
        list4[m]=list1[j]
        m=m+1
for j in range(len(list2)):
    if(list2[j]!=list3[0] and list2[j]!=list3[1]):
        list4[m]=list2[j]
        m=m+1
print("the uncommon elements:")
print(list4)
sum=0
for i in range(len(list4)):
    for j in range(2):
        sum=sum+list4[i][j]
print("the sum of uncommon elements is:",sum)
