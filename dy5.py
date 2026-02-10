n = int(input("enter the value of n"))
fact = 1
if n<0:
    print("no")
elif n == 0:
    print("1")
else:
    for i in range (1,n+1):
        fact = fact*i
    print(fact)
r = int(input("enter the value of r"))
fact = 1
if r<0:
    print("no")
elif r== 0:
    print("1")
else:
    for i in range (1,r+1):
         fact = fact*i
    print(fact)
