#wap to find prime no 
n= int(input("enter the number n"))
for i in range(2,n):
    if (n%i==0):
         print("Prime")
    else:
         print("No Prime")