# Function
 #type of function
#1. bilt - in function
#2.use defie function

'''def add(y):
    x=10
    y=20
    c=x+y
    print(c)
add(20)

def add():
    x=10
    y=20
    c=x+y
    print(c)
add()
def add (x,y):
    c = x+y
    print(c)
add(10,20)
#type of actual argument
#1. positional arggument
def add (x,y):
    c = x+y
    print(c)
add(20,10)#jitane no. of agrument define karnage uthane he value run karna hoga.
#2. keyword argument
def xyz (name,age):
    #name = "Vikas"
    #age = 18
    print("Name",name)
    print('age',age)
#xyz (name = "kumar", age=18)
xyz(age =30, name = "vikas")
#3. default argument.
def xyz(name, age = 18):
    print(name)
    print(age)
#xyz(name= "Vikas",age=19)
xyz(name="Vikas", )
#4. variable lenght argument.
def xyz( * num):
    z = num[0]+num[1]+num[2]+num[3]+num[4]
    print(z)
xyz(2,3,4,6,7)
def xyz (x,* num):
    c = x+num[0]+num[1]
    print(c)
xyz(20,10,15)
#5.keyword variable argument
def PQR(**num):
    z=num['a']+num['b']+num['c']
    print(z)
PQR(a=3,b=5,c=2)
# local variable
def add (y):
    x = 10
    c = x+y
    print(c)
add(20)
print(x)# if we take fuction ki bahar ke varialbe it shows error
# global variable
a = 50#global variable
def show():
    x = 10#local variable
    print(a)#using global variable
    print(x) # using local variable inside function

show()
#print("x",x) name error x is not define# using loca variable outside function 
print("a:",a)# using global variable
a = 50
def show():
    a=10
    print(a)
show()

print("a  :",a)

#global keyword
a = 50
def show():
    global a
    print(a)
    a = 20
    print(a)
show()

print("a  :",a)# ana 50 chaiye but ayaga 20 due to over right
#`write a function to find factioral of a no.
n = int(input("ether the number:"))
def fun():
    i=1
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    print(fact)
fun()
#write a functio to print the absolute value of given number
n = int(input("enter the value:"))
def fun():
    if n>0:
        print(n)
       # print("positive number")
    #elif n==0:
       # print("zero")
    else:
        print(0-n)
        #print("positive number:")

fun()
def sum(a,b):
    c= a+b
   # return c
    return# gives none value
print(sum(10,20))'''
#Docstring
def square(n):'''Takes in anumber n, returns the square return n**2
print(square.__doc__)
print(square(10))
#global vs local
total = 0; # this is global variable
#function definition is here
def sum (arg1,arg2):
#add both parameters and return them
    total = arg1+arg2;#here total is local variable 
    print("inside the fnction local total: ",total)
    return
#now you can call sum function
sum(10,20)
print("Outsisde the function global ttotal:", total)
# write a function for volume of cone cylinder sphere 
pi = 3.14
r= int(input("enter the radius r:"))
h=int(input("enter the height h:"))
def sphere():
    global pi
    volume = 4/3*pi*r**2
    print('volume of sphere:',volume)
sphere()
def cone():
    volume=1/3*pi*r**2*h 
    print('volume of cone:',volume) 
cone()  
def cylinder():
    volume=pi*r**2*h
    print('volume of cylinder:',volume)
cylinder()'''
#nested function function with another function
def outer (n):
    def inner(num):
        return num+1
    result = inner(n)
    return result
print(outer(4))


