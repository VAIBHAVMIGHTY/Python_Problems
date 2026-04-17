a=int(input("enter the coefficient of x^2:"))
b=int(input("enter the coefficient of x:"))
c=int(input("enter the coefficient of x^0:"))
d=b*b-4*a*c
r1=-b+(d**0.5)
r2=-b-(d**0.5)
if(d>0):
    print("the equation has two real and distinct roots")
    print("the roots are {0} and {1}".format(round(r1/(2*a),4),round(r2/(2*a),4)))
elif(d==0):
    print("the equation has equal and real roots")
    print("the roots are",r1/(2*a))
else:
    print("the equation has imaginary roots:")
    x=-b/2*a
    y=((-d)**0.5)/2*a
    print("the roots are","(",round(x,4),")","+i","(",round(y,4),")","and","(",round(x,4),")","-i","(",round(y,4),")")
