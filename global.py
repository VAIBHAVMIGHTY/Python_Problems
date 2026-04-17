x=89
def vaibhav():
    x=24
    def mummy():
        global x
        x=33
        print("the value of x before calling:",x)
    mummy()
    print("the value of x after calling:",x)

print(x)
vaibhav()
print(x)