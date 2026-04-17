
punctuation = '''''!()-[]{};:'"\,<>./0123456789?@#$%^&*_~'''
my_str = input("Enter a string: ")
my_str=my_str.casefold()
x = ""
for char in my_str:
   if char not in punctuation:
       x = x + char
print(x)

str=""