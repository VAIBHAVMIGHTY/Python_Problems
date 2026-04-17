def sub(s, k):
    newS = ""
    for i in range(len(s)):
        val = ord(s[i])
        dup = k
        if val + k > 122:
            k -= (122 - val)
            k = k % 26
            newS += chr(96 + k)
        else:
            newS += chr(val + k)
        k = dup
    print(newS)
str = input("enter the string:")
k = int(input("enter the rotation:"))
sub(str, k)
