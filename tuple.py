m=[]
n=eval(input("enter the total numbers:"))
en=int(input("enter the position where to insert:"))
em=int(input("enter the number to be inserted:"))

m.append(em)
w=m[0:en+1:1]
w=w+tuple(em)
w=d[en:]
print(w)




