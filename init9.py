a=[[10,11],[12,13],[14,15]]
c=[3*[0] for i in range(2)]
for i in range(3):
    for j in range(2):
        c[j][i]=a[i][j]


print(c)