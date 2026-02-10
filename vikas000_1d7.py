'''val = [6,9,32,56,3]
def cube (x):
    cube =x**3
    return cube
p = sorted(list(map(cube,val)))
print(p)'''
from functools import reduce
list = [1,2,3,4,5,6,]
p = reduce( lambda a,b:a+b,list)
print(p)