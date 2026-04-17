str="1234567890!@#$%^&*()-_+=[]{}|"
q=""
str1=input("enter the string:")
str1=str1.casefold()
for i in range(len(str1)):
    if(str1[i] not in str):
        q=q+str1[i]
print(q)

# str="1234567890@!#$%^&*()_+={}|[]"
# str1=input("enter the string")
# for i in range(len(str1)):
#     str1=str1.replace(str[i],"")
# print(str1)

# str="1234567890"
# str1=input("enter the string")
# for i in range(len(str1)):
#     str1=str1.replace(str(str[i]),"")
# print(str1)

# list=["v","a","i","b","h","a","v"]
# list[0],list[4]=list[4],list[0]
# print(list)