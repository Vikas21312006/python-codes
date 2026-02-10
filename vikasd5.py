''' i in range(1,6):
    for j in range(i):
        print()
    print'''
#wap to find the factorial of a given no.
n = int(input("Enter the number"))
fact=1
if n==0:
    print("1")
elif n<0:
    print('not define')
elif n >0:
    for i in range(1,n+1):
        fact = fact*i
    print(fact)


    