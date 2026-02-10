a=34
b="Vikas"
print(a,b)
print(type(b))

greeting="Good Morning,"
name="harry"
# print(type(name))
c=greeting+name
print(c)
name="Harry"
print(name[4])

print(name[0:3])
print(name[:4])# is same as name [0:4]
print(name[1:])# is same as name [1:4]
c=name[-4:-1]
print(c)# is same as name [1:3]

name="harryIsGood"
d=name[1:4:2]
print(d)