"""import numpy as np
a=np.zeros(20)
print(a)
a=np.random.randint(1,100,20).copy()
print(a)
a[a>72]=-1
print(a)
sum=0
for i in range(a.size):
    sum=sum+a[i]
sum=sum/a.size
print("the mean is",int(sum))
a[a==-1]=sum
print(a)"""
import numpy as np
from tutmain1 import *

s = array('i', [])
a = np.zeros(20)
print(a)
a = np.random.randint(1, 100, 20).copy()
print(a)
sum = 0
for i in range(a.size):
    sum = sum + a[i]
sum = sum / a.size
print("the mean is", float(sum))
a = a.astype("float")
a[a > 72] = np.nan
y = np.nan
print(a)
b = np.where(np.isnan(a),sum, a)
print(b)



