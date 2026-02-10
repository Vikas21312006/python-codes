'''a =  ("Enter the first number:")
b = ("Enter the second number:")
choice = (input("Enter choice(+,-,*,/)"))
if choice == '+':
    add = a+b
    print("add")
elif choice == '-':
    subtracte = a-b
    print("subtracte")
elif choice == '*':
    multiple = a*b
    print("multiple")
elif choice == '/':
    division = a/b
    print("division")
else:
    print("invalid choice")
#loop 
#1. while loop
# while boolean expression (statement)
#Initialize
#while condition
#statement
#increment/decrement
i = 1
while(i < 10):
    print(i)
    i = i+1
    print(i)
    i = 2+i
    print(i)
    i = 3+i
    print(i)
    i = 9+i
    print(i)
count = 0
while(count <3):
    count = count + 1
    print("Hello")
i = 10 
while(i>=1):
    print(i)
    i -=1
n = int(input("Enter the value of n:"))
i = 1
sum = 0
while(i<=n):
    sum = sum+i
    i = i+1
print(sum)'''
#wap to print sum of squ of 1st n N no.

n = int(input("Enter the value of n:"))
i = 1
sum = 0
while(i<=n):
    sum = sum+(i**i)
    i = i+1
print(sum)
#wap to print only even no upto 100.
n = int(input("Enter the value of n:"))
i = 2
while(i<=100):
    print(i)
    i = i+2
    
    


