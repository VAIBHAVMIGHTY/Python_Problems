a=[]
n=int(input("enter the number of students:"))
for i in range(n):
    print("enter the rollno ,name and pointer of the students")
    rollno=int(input())
    name=input()
    pointer=float(input())

print("enter the name of student whose pointer is to be found:")
naam=input()

for i in range(n):
    if(naam==a[i].name):
        print(a[i].rollno,a[i].name,a[i].pointer)
