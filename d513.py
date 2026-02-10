#wap to print sum of squ of 1st n N no.

'''n = int(input("Enter the value of n:"))
i = 1
sum = 0
while(i<=n):
    sum = sum+(i**i)
    i = i+1
print(sum)
#wap to print only even no upto 100. for odd i=1 
n = int(input("Enter the value of n:"))
i = 2
while(i<=100):
    print(i)
    i = i+2
#wap to print table 0f 1
n = (input("Enter the value of n:"))
i =1
while(i<=10):
    d = n*i
    print( n ,"*", i ,"=", n*i)
    #i = i+1
    i+=1
#
n = int(input("Enter the value of n"))
sum = 0
while (n>0):
    d = n%10
    sum = sum+d
    n = n//10
print(sum)
#wap to find areverse of given no.
n = int(input("Enter the value of n"))
rev = 0
while n>0:
    d = n%10
    rev= (rev*10)+d
    n = n//10
    print(rev)
#wap to find the factorial of a given no.
n = int(input("Enter the value of n:"))
fact = 1
while (n>0):
    fact = fact*n
    n = n-1
print(fact)
#wap to print fabonacci series upto nth term
n = int(input("series"))
a = 0
b = 1
z = 0
while(z<=n):
    print(z)
    a = b
    b = z
    z = a+b
#wap to check the no is palindrome or not
n = int(input("enter a number n"))
rev = 0
a = n
while n>0:
    d = n%10
    rev = rev*10+d
    n = n//10
print(rev)
if rev == a:
    print('is a palindrome')
else:
    print('not a palindrome')
# wap to check the number is armstrong
n = int(input ("enter the number:"))
m = n
count = 0
sum1 = 0
while (n>0):
    n = n//10
    count = count+1
k = m
while(m>0):
    d = m%10
    m = m//10
    sum1 = sum1+d**count
if sum1 == k:
    print("Armstrong")
else:
    print("not Armstrong")
#For loop
#i =1 
#i<10
#print(i)
#i+= 1
for i in range (1,10):
    print(i)
for i in range (7):
    print(i)

    #wap to print sum of squ of 1st n N no.

n = int(input("Enter the value of n:"))
i = 1
for i in range(1,10):
    print(i)
#wap to print only even no upto 100. for odd i=1 
n = int(input("Enter the value of n:"))
i = 2
for i in range(1,n):
    print(i)
#wap to print table 0f 1
n = int(input("Enter the value of n:"))
for i in range (1,11):
    print( n ,"*",i,"=", n*i)
#wap to print odd no upto 100
for i in range(1,100,20):
    print(i)
x = [1,2,42.42,"RAM", 3+3j,"SHIV"]
for i in x :
    print(i)
for i in range(6):
    print(i)
else:
    print("HELLO")'''
#neasted loop outer loop represent no of rows inner represent no of column
'''for i in range(3):
    for j in range(4):
        print(f"i = {i}, j = {j}"
for i in range(1,10):
    for j in range(i):
        print(i, end = "")
    print()
for i in range (1,10):
    for j in range(i):
         print('*', end ='')
    print()
for i in range (0,5):
     print('*'*4)'''
for i in range(1,6):
    for j in range (i):
        print(chr(64+i),end= "")
    print()
for i in range(10):
    if i == 3:
        break
    print(i)
for i in range(10):
    if i == 3:
        continue
    print(i)







