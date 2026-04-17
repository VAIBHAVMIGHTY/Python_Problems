words=[]
n=int(input("enter the number of elements in the list:"))
for i in range(n):
    print("enter the numbers:")
    words.append(input())

smallest=words[0]
largest=words[0]

for i in range(n):
    if(words[i]<smallest):
        smallest=words[i]
    if(words[i]>largest):
        largest=words[i]

print("the smallest number is",smallest)
print("the largest number is",largest)