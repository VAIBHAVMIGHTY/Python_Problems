import operator

dict={}
c={}
n=int(input("enter number of students:"))
for i in range(n):
    x=input("enter the name of the student:")
    y=int(input("enter the marks of the student:"))
    dict.update({x:y})
#print(dict)
a=input("enter the name of the student whose result is to be founded:")
b=dict.get(a)
c.update({a:b})
#print(c)
dict.pop(a)
rev=sorted(dict.items(),key=operator.itemgetter(1),reverse=True)
#print(rev)
c.update(rev)
print(c)
