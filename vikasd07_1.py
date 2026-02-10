#name +space(Namespace)
#1. built in 
#2. local
#3. global
#4.enclose
#1.Built in
#print(dir(__builtins__))
'''a = 10
y = 25
def xyz ():
    a = '10 a'
    def pqr():
        a = '10 b'
    print(a)
print(y)
a = 'global'
y= 'global'
def test_namespace():
    a ='enclosing a'
    def  inner_namespace():
        a = 'local'
        print(a)
        print(y)
    inner_namespace()
    print(a)
test_namespace()
print(a)
print(y)
#recursion
def hello():
    print("Hello Python")
    hello()
hello()
#print(hello())
# Demonstration of Recursion
#q wap to find factrioal of a number by using recursion
#base case : n!==n.(n-1)
a = int(input("Enter the value of a :"))
def fact(n):
    if n == 0:
        return 1
    elif n==1:
        return 1
    else:
        return n*fact(n-1)
print(fact(a))
# wap to print a fabonoccia series
#base case:
n = int(input("Enter the nth term :"))
def fibbo(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibbo(n-1)+fibbo(n-2)
for i in range (0,n+1):
    print(fibbo(n))
 #wap to find a sum of first n natural number by using recursion
v= int(input("Enter the number:"))
def sum(n):
    if n==1:
        return 1
    else:
        return n +(n-1) 
print(sum(v)) 
# Anonymous funcction -- inline fuction
#LAMBDA function
v= int(input("Enter the number:"))
lambda arg1, arg2, arg3:#expression
a = lambda x : x+ 10
print(a(v))
b = lambda x,y,z,: x+y+z
print(b(v,v,v))
#wap to find the greater no. by using lambda function
v = int(input("enter the number :"))
s= int(input("Enter the number : "))
a = lambda x,y: x if x >y else y
print(a(v,s))
v= int(input("Enter the number:"))
factorial = lambda n :1 if n==0 else n*factorial(n-1) 
print(factorial(v)) 
v= int(input("Enter the number :"))
a = lambda n : ("even") if n%2==0 else ("odd")
print(a(v))
# some special; function
# filter(), map(), reduce()
def even(x):
    if x%2==0:  
        return True
    else:
        return False 
a = [ 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
v= filter(even,a)
for i in v :
    print(i)

a = [ 2,3,4,5,667,7,8,9,10]
y = filter(lambda a : a%2==0, a)
for i in y:
    print(i)
a = [ 33,45,67,56,37,56,98,29]
y = sorted(filter(lambda a : a%2==0, a),reverse = True)
for i in y:
    print(i)
age =[ 15,18,16,5,78,7]
def vote(x):
    if x<18:
        return False
    else:
        return True
xyz=list(map(vote,age) )
for i in age:
    print(i) 
    #wap to find square of a number:
a = int(input("Enter the number :"))
def square (x):
    sq= x**2
    return sq
#p = sorted(list(map(square,a)))
print(square(a))
#print(p(a))'''
a = int(input("enter the number" ))
#b = [6,9,32,56,14,2,7]
def cube (x):
    cube = a**3
    return cube
p = sorted(list(map(cube,a)))
print(a)

    